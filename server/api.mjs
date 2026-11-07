import { randomBytes, createHash, scrypt as scryptCallback, timingSafeEqual } from "node:crypto";
import { promisify } from "node:util";
import { pool, migrateDatabase } from "./db.mjs";
import { appAuth } from "./app-auth.mjs";

const scrypt = promisify(scryptCallback);
const tokenHash = token => createHash("sha256").update(token).digest("hex");
const cookie = req => Object.fromEntries((req.headers.cookie || "").split("; ").filter(Boolean).map(part => { const at = part.indexOf("="); return [part.slice(0, at), part.slice(at + 1)]; }));
const send = (res, status, value) => { res.writeHead(status, { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" }); res.end(JSON.stringify(value)); };
const error = (res, status, message) => send(res, status, { error: message });
const uuid = value => typeof value === "string" && /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i.test(value);
const loginAttempts = new Map();

async function body(req) {
  let data = "";
  for await (const part of req) { data += part; if (data.length > 256_000) throw new Error("Request too large"); }
  return JSON.parse(data || "{}");
}
async function admin(req) {
  const token = cookie(req).admin_session;
  if (!token) return null;
  const result = await pool.query(`SELECT a.id,a.email FROM admin_sessions s JOIN admin_users a ON a.id=s.admin_id WHERE s.token_hash=$1 AND s.expires_at>now()`, [tokenHash(token)]);
  return result.rows[0] || null;
}
function sameOrigin(req) {
  const origin = req.headers.origin;
  if (!origin) return false;
  try { return new URL(origin).host === req.headers.host; } catch { return false; }
}

export async function api(req, res, path) {
  if (req.method === "GET" && path === "/api/health") { await pool.query("SELECT 1"); return send(res, 200, { ok: true }); }
  if (req.method === "GET" && path === "/api/plans") {
    const result = await pool.query(`SELECT id,name,COALESCE(duration_value,months) AS duration_value,
      COALESCE(duration_unit,'month') AS duration_unit,price_vnd,discount_percent
      FROM pro_plans WHERE active=true AND archived_at IS NULL
      ORDER BY CASE COALESCE(duration_unit,'month')
        WHEN 'day' THEN COALESCE(duration_value,months)
        WHEN 'month' THEN COALESCE(duration_value,months)*30
        WHEN 'year' THEN COALESCE(duration_value,months)*365 END,created_at`);
    return send(res, 200, { plans: result.rows.map(plan => ({
      id: plan.id, name: plan.name, durationValue: plan.duration_value,
      durationUnit: plan.duration_unit, price: Number(plan.price_vnd),
      discount: plan.discount_percent,
    })) });
  }
  if (req.method === "POST" && !sameOrigin(req)) return error(res, 403, "Invalid origin");
  if (path.startsWith("/api/app/")) return appAuth(req, res, path, { pool, send, error, body, cookie });
  if (req.method === "POST" && path === "/api/admin/login") {
    const address = req.socket.remoteAddress || "unknown";
    const input = await body(req);
    const email = typeof input.email === "string" ? input.email.trim().toLowerCase() : "";
    if (email.length > 254 || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return error(res, 400, "Invalid email");
    const now = Date.now();
    for (const [key, value] of loginAttempts) {
      if (now - value.at >= 15 * 60_000) loginAttempts.delete(key);
    }
    const attemptKey = address === "unknown" ? `email:${email}` : address;
    if (!loginAttempts.has(attemptKey) && loginAttempts.size >= 5000) return error(res, 429, "Too many attempts");
    const attempt = loginAttempts.get(attemptKey);
    if (attempt && attempt.count >= 8 && Date.now() - attempt.at < 15 * 60_000) return error(res, 429, "Too many attempts");
    const result = await pool.query("SELECT id,email,password_hash FROM admin_users WHERE email=$1", [email]);
    const account = result.rows[0];
    let valid = false;
    if (account && typeof input.password === "string") {
      const [salt, stored] = account.password_hash.split(":");
      const actual = await scrypt(input.password, salt, 64);
      const expected = Buffer.from(stored, "hex");
      valid = actual.length === expected.length && timingSafeEqual(actual, expected);
    }
    if (!valid) { loginAttempts.set(attemptKey, { count: (attempt?.count || 0) + 1, at: Date.now() }); return error(res, 401, "Email hoặc mật khẩu không đúng"); }
    loginAttempts.delete(attemptKey);
    const token = randomBytes(32).toString("base64url");
    await pool.query("INSERT INTO admin_sessions(token_hash,admin_id,expires_at) VALUES($1,$2,now()+interval '7 days')", [tokenHash(token), account.id]);
    const secure = process.env.NODE_ENV === "production" ? "; Secure" : "";
    res.setHeader("Set-Cookie", `admin_session=${token}; HttpOnly; SameSite=Strict; Path=/; Max-Age=604800${secure}`);
    return send(res, 200, { email: account.email });
  }
  const user = await admin(req);
  if (!user) return error(res, 401, "Authentication required");
  if (req.method === "GET" && path === "/api/admin/me") return send(res, 200, { email: user.email });
  if (req.method === "POST" && path === "/api/admin/logout") {
    const token = cookie(req).admin_session;
    if (token) await pool.query("DELETE FROM admin_sessions WHERE token_hash=$1", [tokenHash(token)]);
    res.setHeader("Set-Cookie", "admin_session=; HttpOnly; SameSite=Strict; Path=/; Max-Age=0");
    return send(res, 200, { ok: true });
  }
  if (req.method === "GET" && path === "/api/admin/data") {
    const [plans, access, overview, users, payments] = await Promise.all([
      pool.query(`SELECT id,name,months,COALESCE(duration_value,months) AS duration_value,
        COALESCE(duration_unit,'month') AS duration_unit,price_vnd,discount_percent,active
        FROM pro_plans WHERE archived_at IS NULL
        ORDER BY CASE COALESCE(duration_unit,'month')
          WHEN 'day' THEN COALESCE(duration_value,months)
          WHEN 'month' THEN COALESCE(duration_value,months)*30
          WHEN 'year' THEN COALESCE(duration_value,months)*365 END,created_at`),
      pool.query("SELECT content_id,access FROM content_access"),
      pool.query(`SELECT (SELECT count(*) FROM app_users)::int AS users, (SELECT count(DISTINCT user_id) FROM pro_subscriptions WHERE ends_at>now())::int AS pro_users, (SELECT coalesce(sum(amount_vnd),0) FROM payments WHERE status='paid')::text AS revenue`),
      pool.query("SELECT id,email,display_name,disabled_at,created_at FROM app_users ORDER BY created_at DESC LIMIT 100"),
      pool.query("SELECT p.id,p.amount_vnd,p.status,p.created_at,p.paid_at,u.email,u.display_name,v.name AS plan_name FROM payments p JOIN app_users u ON u.id=p.user_id LEFT JOIN pro_plans v ON v.id=p.plan_id ORDER BY p.created_at DESC LIMIT 100"),
    ]);
    return send(res, 200, {
      plans: plans.rows.map(p => ({ id: p.id, name: p.name, durationValue: p.duration_value, durationUnit: p.duration_unit, price: Number(p.price_vnd), discount: p.discount_percent, active: p.active })),
      access: Object.fromEntries(access.rows.map(row => [row.content_id, row.access])),
      overview: overview.rows[0], users: users.rows, payments: payments.rows,
    });
  }
  if (req.method === "POST" && path === "/api/admin/plans") {
    const p = await body(req);
    const durationValue = p.durationValue ?? p.months;
    const durationUnit = p.durationUnit ?? (Number.isInteger(p.months) ? "month" : undefined);
    const durationLimits = { day: 3650, month: 120, year: 10 };
    if (!uuid(p.id) || typeof p.name !== "string" || !p.name.trim() || p.name.length > 120 ||
        !Number.isInteger(durationValue) || !Object.hasOwn(durationLimits, durationUnit) ||
        durationValue < 1 || durationValue > durationLimits[durationUnit] ||
        !Number.isSafeInteger(p.price) || p.price < 0 || !Number.isInteger(p.discount) ||
        p.discount < 0 || p.discount > 100 || typeof p.active !== "boolean") return error(res, 400, "Invalid plan");
    const legacyMonths = durationUnit === "month" ? durationValue : null;
    await pool.query(`INSERT INTO pro_plans(id,name,months,duration_value,duration_unit,price_vnd,discount_percent,active)
      VALUES($1,$2,$3,$4,$5,$6,$7,$8)
      ON CONFLICT(id) DO UPDATE SET name=EXCLUDED.name,months=EXCLUDED.months,
        duration_value=EXCLUDED.duration_value,duration_unit=EXCLUDED.duration_unit,
        price_vnd=EXCLUDED.price_vnd,discount_percent=EXCLUDED.discount_percent,
        active=EXCLUDED.active,updated_at=now() WHERE pro_plans.archived_at IS NULL`,
      [p.id, p.name.trim(), legacyMonths, durationValue, durationUnit, p.price, p.discount, p.active]);
    return send(res, 200, { ok: true });
  }
  if (req.method === "POST" && path === "/api/admin/plans/archive") {
    const p = await body(req);
    if (!uuid(p.id)) return error(res, 400, "Invalid plan");
    await pool.query("UPDATE pro_plans SET archived_at=now(),active=false WHERE id=$1", [p.id]);
    return send(res, 200, { ok: true });
  }
  if (req.method === "POST" && path === "/api/admin/access") {
    const p = await body(req);
    if (typeof p.id !== "string" || p.id.length > 100 || !/^[a-zA-Z0-9_-]+$/.test(p.id) || !["free", "pro", "inherit"].includes(p.access)) return error(res, 400, "Invalid access rule");
    if (p.access === "inherit") await pool.query("DELETE FROM content_access WHERE content_id=$1", [p.id]);
    else await pool.query("INSERT INTO content_access(content_id,access,updated_by) VALUES($1,$2,$3) ON CONFLICT(content_id) DO UPDATE SET access=EXCLUDED.access,updated_by=EXCLUDED.updated_by,updated_at=now()", [p.id, p.access, user.id]);
    return send(res, 200, { ok: true });
  }
  return error(res, 404, "Not found");
}


let migration;
export async function initializeApi() {
  if (!migration) migration = migrateDatabase().catch(error => { migration = undefined; throw error; });
  await migration;
}
