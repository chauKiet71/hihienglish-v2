import { createHash, createHmac, randomBytes, randomInt, randomUUID, scrypt as scryptCallback, timingSafeEqual } from "node:crypto";
import { promisify } from "node:util";
import nodemailer from "nodemailer";
import { OAuth2Client } from "google-auth-library";
import { createPayment, readPayment } from "./sepay-payments.mjs";
import { readContentAccess } from "./content-access.mjs";

const scrypt = promisify(scryptCallback);
const google = new OAuth2Client();
const throttle = new Map();
const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
const sessionHash = token => createHash("sha256").update(token).digest("hex");
const publicUser = row => ({ id: row.id, email: row.email, name: row.display_name, hasPassword: Boolean(row.password_hash), study: row.study_state, avatarUrl: row.avatar_url ?? null });

function mailer() {
  const { SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASSWORD, MAIL_FROM, AUTH_CODE_SECRET } = process.env;
  if (!SMTP_HOST || !MAIL_FROM || !AUTH_CODE_SECRET || AUTH_CODE_SECRET.length < 32) return null;
  return nodemailer.createTransport({ host: SMTP_HOST, port: Number(SMTP_PORT || 587), secure: Number(SMTP_PORT || 587) === 465,
    auth: SMTP_USER ? { user: SMTP_USER, pass: SMTP_PASSWORD } : undefined });
}
function codeHash(userId, purpose, code) {
  return createHmac("sha256", process.env.AUTH_CODE_SECRET).update(`${userId}:${purpose}:${code}`).digest("hex");
}
async function hashPassword(password) {
  const salt = randomBytes(16).toString("hex");
  return `${salt}:${(await scrypt(password, salt, 64)).toString("hex")}`;
}
async function passwordMatches(password, stored) {
  if (!stored) return false;
  const [salt, value] = stored.split(":");
  if (!salt || !value) return false;
  const actual = await scrypt(password, salt, 64);
  const expected = Buffer.from(value, "hex");
  return actual.length === expected.length && timingSafeEqual(actual, expected);
}
function limited(key, count, windowMs) {
  const now = Date.now();
  for (const [entry, state] of throttle) if (state.until < now) throttle.delete(entry);
  const state = throttle.get(key);
  if (state && state.count >= count && state.until > now) return true;
  if (!state && throttle.size >= 5000) return true;
  throttle.set(key, { count: (state?.until > now ? state.count : 0) + 1, until: state?.until > now ? state.until : now + windowMs });
  return false;
}
async function sendCode(pool, user, purpose) {
  const transport = mailer();
  if (!transport) throw new Error("Email service is not configured");
  const code = String(randomInt(0, 1_000_000)).padStart(6, "0");
  await pool.query(`INSERT INTO app_email_codes(user_id,purpose,code_hash,expires_at,attempts,sent_at)
    VALUES($1,$2,$3,now()+interval '10 minutes',0,now())
    ON CONFLICT(user_id,purpose) DO UPDATE SET code_hash=EXCLUDED.code_hash,expires_at=EXCLUDED.expires_at,attempts=0,sent_at=now()`,
    [user.id, purpose, codeHash(user.id, purpose, code)]);
  const subject = purpose === "verify" ? "Xác minh tài khoản Hihi English" : "Đặt lại mật khẩu Hihi English";
  await transport.sendMail({ from: process.env.MAIL_FROM, to: user.email, subject,
    text: `Mã ${purpose === "verify" ? "xác minh tài khoản" : "đặt lại mật khẩu"} của bạn là ${code}. Mã có hiệu lực trong 10 phút. Nếu bạn không yêu cầu, hãy bỏ qua email này.` });
}
async function issueSession(pool, res, user) {
  const token = randomBytes(32).toString("base64url");
  await pool.query("INSERT INTO app_sessions(token_hash,user_id,expires_at) VALUES($1,$2,now()+interval '30 days')", [sessionHash(token), user.id]);
  const secure = process.env.NODE_ENV === "production" ? "; Secure" : "";
  res.setHeader("Set-Cookie", `app_session=${token}; HttpOnly; SameSite=Lax; Path=/api/app; Max-Age=2592000${secure}`);
}
async function currentUser(pool, req, cookie) {
  const token = cookie(req).app_session;
  if (!token) return null;
  const result = await pool.query(`SELECT u.id,u.email,u.display_name,u.password_hash,u.study_state,u.google_sub,u.avatar_url
    FROM app_sessions s JOIN app_users u ON u.id=s.user_id
    WHERE s.token_hash=$1 AND s.expires_at>now() AND u.disabled_at IS NULL`, [sessionHash(token)]);
  return result.rows[0] || null;
}
async function consumeCode(pool, userId, purpose, code, passwordHash = null) {
  const client = await pool.connect();
  try {
    await client.query("BEGIN");
    const result = await client.query("SELECT code_hash,attempts,expires_at FROM app_email_codes WHERE user_id=$1 AND purpose=$2 FOR UPDATE", [userId, purpose]);
    const entry = result.rows[0];
    if (!entry || entry.attempts >= 5 || new Date(entry.expires_at).getTime() < Date.now()) { await client.query("ROLLBACK"); return false; }
    const candidate = codeHash(userId, purpose, code);
    if (!timingSafeEqual(Buffer.from(candidate, "hex"), Buffer.from(entry.code_hash, "hex"))) {
      await client.query("UPDATE app_email_codes SET attempts=attempts+1 WHERE user_id=$1 AND purpose=$2", [userId, purpose]);
      await client.query("COMMIT");
      return false;
    }
    if (purpose === "verify") await client.query("UPDATE app_users SET email_verified_at=now() WHERE id=$1", [userId]);
    else {
      await client.query("UPDATE app_users SET password_hash=$2 WHERE id=$1", [userId, passwordHash]);
      await client.query("DELETE FROM app_sessions WHERE user_id=$1", [userId]);
    }
    await client.query("DELETE FROM app_email_codes WHERE user_id=$1 AND purpose=$2", [userId, purpose]);
    await client.query("COMMIT");
    return true;
  } catch (cause) { await client.query("ROLLBACK"); throw cause; }
  finally { client.release(); }
}

export async function appAuth(req, res, path, { pool, send, error, body, cookie }) {
  if (!path.startsWith("/api/app/")) return false;
  const input = req.method === "POST" ? await body(req) : {};
  const email = typeof input.email === "string" ? input.email.trim().toLowerCase() : "";
  if (email.length > 254) return error(res, 400, "Email không hợp lệ.");
  const password = typeof input.password === "string" ? input.password : "";
  const address = req.socket.remoteAddress || "unknown";
  const validPassword = value => typeof value === "string" && value.length >= 10 && value.length <= 128;
  if (req.method === "GET" && path === "/api/app/content-access") {
    return send(res, 200, await readContentAccess(pool, await currentUser(pool, req, cookie)));
  }
  if (req.method === "POST" && path === "/api/app/register") {
    const name = typeof input.name === "string" ? input.name.trim() : "";
    if (!emailPattern.test(email) || email.length > 254 || name.length < 2 || name.length > 80 || !validPassword(password)) return error(res, 400, "Vui lòng kiểm tra tên, email và mật khẩu (ít nhất 10 ký tự).");
    if ((address === "unknown" && limited("register-aggregate", 300, 60 * 60_000)) ||
        limited(address === "unknown" ? `register-email:${email}` : `register:${address}`, 10, 60 * 60_000)) return error(res, 429, "Bạn đã thử quá nhiều lần. Vui lòng thử lại sau.");
    if (!mailer()) return error(res, 503, "Dịch vụ email chưa sẵn sàng. Vui lòng thử lại sau.");
    const existing = await pool.query("SELECT id,email,email_verified_at,password_hash FROM app_users WHERE email=$1", [email]);
    if (existing.rows.length) return error(res, 409, "Email này đã được sử dụng. Hãy đăng nhập hoặc đặt lại mật khẩu.");
    const user = { id: randomUUID(), email };
    await pool.query("INSERT INTO app_users(id,email,display_name,password_hash) VALUES($1,$2,$3,$4)", [user.id, email, name, await hashPassword(password)]);
    await sendCode(pool, user, "verify");
    send(res, 200, { ok: true }); return true;
  }
  if (req.method === "POST" && path === "/api/app/verify") {
    if (!emailPattern.test(email) || !/^\d{6}$/.test(input.code || "")) return error(res, 400, "Email hoặc mã xác minh không hợp lệ.");
    const found = await pool.query("SELECT id FROM app_users WHERE email=$1 AND email_verified_at IS NULL", [email]);
    if (!found.rows[0] || !await consumeCode(pool, found.rows[0].id, "verify", input.code)) return error(res, 400, "Mã không đúng hoặc đã hết hạn.");
    const user = (await pool.query("SELECT id,email,display_name,password_hash,study_state,avatar_url FROM app_users WHERE id=$1", [found.rows[0].id])).rows[0];
    await issueSession(pool, res, user);
    send(res, 200, { user: publicUser(user) }); return true;
  }
  if (req.method === "POST" && path === "/api/app/resend-verification") {
    if (!emailPattern.test(email)) return error(res, 400, "Email không hợp lệ.");
    if (!mailer()) return error(res, 503, "Dịch vụ email chưa sẵn sàng. Vui lòng thử lại sau.");
    const found = await pool.query("SELECT id,email FROM app_users WHERE email=$1 AND email_verified_at IS NULL", [email]);
    if (found.rows[0] && !limited(`verify:${address}:${email}`, 3, 15 * 60_000)) await sendCode(pool, found.rows[0], "verify");
    send(res, 200, { ok: true }); return true;
  }
  if (req.method === "POST" && path === "/api/app/login") {
    if (!emailPattern.test(email) || !password) return error(res, 400, "Nhập email và mật khẩu để tiếp tục.");
    const attemptKey = `login:${address}:${email}`;
    if (throttle.get(attemptKey)?.count >= 10 && throttle.get(attemptKey).until > Date.now()) return error(res, 429, "Bạn đã thử quá nhiều lần. Vui lòng thử lại sau.");
    const found = await pool.query("SELECT id,email,display_name,password_hash,study_state,email_verified_at,avatar_url FROM app_users WHERE email=$1 AND disabled_at IS NULL", [email]);
    const user = found.rows[0];
    if (!user || !await passwordMatches(password, user.password_hash)) { limited(attemptKey, 10, 15 * 60_000); return error(res, 401, "Email hoặc mật khẩu không đúng."); }
    if (!user.email_verified_at) return error(res, 403, "Tài khoản chưa xác minh email. Vui lòng kiểm tra hộp thư.");
    throttle.delete(attemptKey);
    await issueSession(pool, res, user);
    send(res, 200, { user: publicUser(user) }); return true;
  }
  if (req.method === "POST" && path === "/api/app/google") {
    if (!process.env.GOOGLE_CLIENT_ID) return error(res, 503, "Đăng nhập Google chưa được cấu hình.");
    if (typeof input.credential !== "string" || input.credential.length > 10000) return error(res, 400, "Thông tin Google không hợp lệ.");
    let payload;
    try { payload = (await google.verifyIdToken({ idToken: input.credential, audience: process.env.GOOGLE_CLIENT_ID })).getPayload(); }
    catch { return error(res, 401, "Không thể xác minh tài khoản Google. Vui lòng thử lại."); }
    if (!payload?.sub || !payload.email_verified || !payload.email) return error(res, 401, "Tài khoản Google chưa có email được xác minh.");
    const googleEmail = payload.email.toLowerCase();
    let user = (await pool.query("SELECT id,email,display_name,password_hash,study_state,google_sub,avatar_url FROM app_users WHERE google_sub=$1 AND disabled_at IS NULL", [payload.sub])).rows[0];
    if (!user) {
      user = (await pool.query("SELECT id,email,display_name,password_hash,study_state,google_sub,email_verified_at,avatar_url FROM app_users WHERE email=$1 AND disabled_at IS NULL", [googleEmail])).rows[0];
      if (user) {
        if (user.google_sub || !user.email_verified_at || !googleEmail.endsWith("@gmail.com")) return error(res, 409, "Email đã có tài khoản. Hãy đăng nhập bằng mật khẩu để liên kết Google.");
        user = (await pool.query("UPDATE app_users SET google_sub=$2 WHERE id=$1 RETURNING id,email,display_name,password_hash,study_state,avatar_url", [user.id, payload.sub])).rows[0];
      } else {
        user = (await pool.query(`INSERT INTO app_users(id,email,display_name,google_sub,email_verified_at)
          VALUES($1,$2,$3,$4,now()) RETURNING id,email,display_name,password_hash,study_state,avatar_url`,
          [randomUUID(), googleEmail, (payload.name || googleEmail.split("@")[0]).slice(0, 80), payload.sub])).rows[0];
      }
    }
    await issueSession(pool, res, user);
    send(res, 200, { user: publicUser(user) }); return true;
  }
  if (req.method === "POST" && path === "/api/app/reset-request") {
    if (!emailPattern.test(email)) return error(res, 400, "Email không hợp lệ.");
    if (!mailer()) return error(res, 503, "Dịch vụ email chưa sẵn sàng. Vui lòng thử lại sau.");
    if (!limited(`reset:${address}:${email}`, 3, 15 * 60_000)) {
      const user = (await pool.query("SELECT id,email,password_hash FROM app_users WHERE email=$1 AND disabled_at IS NULL", [email])).rows[0];
      if (user?.password_hash) await sendCode(pool, user, "reset");
    }
    send(res, 200, { ok: true }); return true;
  }
  if (req.method === "POST" && path === "/api/app/reset-confirm") {
    if (!emailPattern.test(email) || !/^\d{6}$/.test(input.code || "") || !validPassword(password)) return error(res, 400, "Kiểm tra mã và mật khẩu mới (ít nhất 10 ký tự).");
    if ((address === "unknown" && limited("reset-confirm-aggregate", 1000, 15 * 60_000)) ||
        limited(address === "unknown" ? `reset-confirm-email:${email}` : `reset-confirm:${address}`, 30, 15 * 60_000)) return error(res, 429, "Bạn đã thử quá nhiều lần. Vui lòng thử lại sau.");
    const user = (await pool.query("SELECT id FROM app_users WHERE email=$1 AND password_hash IS NOT NULL AND disabled_at IS NULL", [email])).rows[0];
    if (!user || !await consumeCode(pool, user.id, "reset", input.code, await hashPassword(password))) return error(res, 400, "Mã không đúng hoặc đã hết hạn.");
    send(res, 200, { ok: true }); return true;
  }
  const user = await currentUser(pool, req, cookie);
  if (req.method === "GET" && path === "/api/app/me") { send(res, 200, { user: user ? publicUser(user) : null }); return true; }
  if (!user) return error(res, 401, "Vui lòng đăng nhập để tiếp tục.");
  if (req.method === "POST" && path === "/api/app/profile") {
    const name = typeof input.name === "string" ? input.name.trim().replace(/\s+/g, " ") : "";
    if (name.length < 2 || name.length > 80) return error(res, 400, "Tên hiển thị cần từ 2 đến 80 ký tự.");
    const result = await pool.query("UPDATE app_users SET display_name=$2 WHERE id=$1 RETURNING id,email,display_name,password_hash,study_state,avatar_url", [user.id, name]);
    send(res, 200, { user: publicUser(result.rows[0]) }); return true;
  }
  if (req.method === "POST" && path === "/api/app/change-password") {
    const currentPassword = typeof input.currentPassword === "string" ? input.currentPassword : "";
    const newPassword = typeof input.newPassword === "string" ? input.newPassword : "";
    if (!user.password_hash) return error(res, 400, "Tài khoản này chưa có mật khẩu.");
    if (!validPassword(newPassword)) return error(res, 400, "Mật khẩu mới cần từ 10 đến 128 ký tự.");
    if (limited(`change-password:${user.id}`, 10, 15 * 60_000)) return error(res, 429, "Bạn đã thử quá nhiều lần. Vui lòng thử lại sau.");
    if (!await passwordMatches(currentPassword, user.password_hash)) return error(res, 401, "Mật khẩu hiện tại không đúng.");
    await pool.query("UPDATE app_users SET password_hash=$2 WHERE id=$1", [user.id, await hashPassword(newPassword)]);
    await pool.query("DELETE FROM app_sessions WHERE user_id=$1 AND token_hash<>$2", [user.id, sessionHash(cookie(req).app_session)]);
    send(res, 200, { ok: true }); return true;
  }
  if (req.method === "GET" && path === "/api/app/pro") {
    const result = await pool.query(`SELECT s.starts_at,s.ends_at,p.name AS plan_name
      FROM pro_subscriptions s JOIN pro_plans p ON p.id=s.plan_id
      WHERE s.user_id=$1 AND s.starts_at<=now() AND s.ends_at>now()
      ORDER BY s.ends_at DESC LIMIT 1`, [user.id]);
    const subscription = result.rows[0];
    send(res, 200, { subscription: subscription ? {
      planName: subscription.plan_name,
      startsAt: subscription.starts_at,
      endsAt: subscription.ends_at,
    } : null });
    return true;
  }
  if (req.method === "POST" && path === "/api/app/payments") {
    const result = await createPayment(pool, user.id, input.planId);
    send(res, result.status, result.payment ? { payment: result.payment } : { error: result.error });
    return true;
  }
  if (req.method === "GET" && /^\/api\/app\/payments\/[^/]+$/.test(path)) {
    const result = await readPayment(pool, user.id, path.slice("/api/app/payments/".length));
    send(res, result.status, result.payment ? { payment: result.payment } : { error: result.error });
    return true;
  }
  if (req.method === "POST" && path === "/api/app/logout") {
    await pool.query("DELETE FROM app_sessions WHERE token_hash=$1", [sessionHash(cookie(req).app_session)]);
    res.setHeader("Set-Cookie", "app_session=; HttpOnly; SameSite=Lax; Path=/api/app; Max-Age=0");
    send(res, 200, { ok: true }); return true;
  }
  if (req.method === "POST" && path === "/api/app/progress") {
    const serialized = JSON.stringify(input.study);
    if (input.userId !== user.id || !input.study || typeof input.study !== "object" || Array.isArray(input.study) || serialized.length > 250_000) return error(res, 400, "Dữ liệu học không hợp lệ.");
    await pool.query("UPDATE app_users SET study_state=$2::jsonb WHERE id=$1", [user.id, serialized]);
    send(res, 200, { ok: true }); return true;
  }
  return error(res, 404, "Not found");
}
