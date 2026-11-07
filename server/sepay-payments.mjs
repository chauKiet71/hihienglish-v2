import { randomBytes, randomUUID, timingSafeEqual } from "node:crypto";

const ORDER_CODE = /^HIHI[0-9A-F]{10}$/;
const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

export function paymentConfig(env = process.env) {
  return {
    bank: env.SEPAY_BANK_CODE || "BIDV",
    account: env.SEPAY_ACCOUNT_NUMBER || "96247BG235",
    holder: env.SEPAY_ACCOUNT_HOLDER || "LE CHAU KIET",
    store: env.SEPAY_STORE_NAME || "HIHIENGLISH",
    webhookKey: env.SEPAY_WEBHOOK_API_KEY || "",
  };
}

export function paymentReady(config = paymentConfig()) {
  return Boolean(config.webhookKey?.length >= 24 && !config.webhookKey.startsWith("replace-with") &&
    /^[A-Za-z0-9]{1,19}$/.test(config.account) && /^[A-Za-z0-9]+$/.test(config.bank));
}

export function qrUrl(config, amount, transferCode) {
  const url = new URL("https://vietqr.app/img");
  for (const [key, value] of Object.entries({
    bank: config.bank, acc: config.account, template: "compact", amount: String(amount),
    des: transferCode, showinfo: "true", holder: config.holder, store: config.store,
  })) url.searchParams.set(key, value);
  return url.toString();
}

function publicPayment(row, config) {
  const amount = Number(row.amount_vnd);
  return {
    id: row.id, status: row.status, amount, transferCode: row.transfer_code,
    planName: row.plan_name, durationValue: row.duration_value, durationUnit: row.duration_unit,
    bank: config.bank, account: config.account, holder: config.holder,
    qrUrl: qrUrl(config, amount, row.transfer_code),
  };
}

export async function createPayment(pool, userId, planId, config = paymentConfig()) {
  if (!paymentReady(config)) return { status: 503, error: "Thanh toán SePay chưa được cấu hình. Vui lòng thử lại sau." };
  if (!UUID.test(planId)) return { status: 400, error: "Gói Pro không hợp lệ." };
  const plan = (await pool.query(`SELECT id,name,COALESCE(duration_value,months) AS duration_value,
    COALESCE(duration_unit,'month') AS duration_unit,price_vnd,discount_percent
    FROM pro_plans WHERE id=$1 AND active=true AND archived_at IS NULL`, [planId])).rows[0];
  if (!plan) return { status: 404, error: "Gói Pro không còn khả dụng." };
  const price = Number(plan.price_vnd);
  const discount = Number(plan.discount_percent);
  const amount = Math.round(price * (1 - discount / 100));
  if (!Number.isSafeInteger(amount) || amount <= 0 || amount > 1_000_000_000 ||
      !Number.isInteger(plan.duration_value) || !["day", "month", "year"].includes(plan.duration_unit))
    return { status: 400, error: "Giá hoặc thời hạn gói chưa hợp lệ." };

  const recent = (await pool.query(`SELECT id,status,amount_vnd,transfer_code,plan_name,duration_value,duration_unit
    FROM payments WHERE user_id=$1 AND plan_id=$2 AND provider='sepay' AND status='pending'
      AND amount_vnd=$3 AND created_at>now()-interval '30 minutes'
    ORDER BY created_at DESC LIMIT 1`, [userId, planId, amount])).rows[0];
  if (recent?.transfer_code) return { status: 200, payment: publicPayment(recent, config) };
  const attempts = Number((await pool.query("SELECT count(*)::int AS count FROM payments WHERE user_id=$1 AND provider='sepay' AND created_at>now()-interval '10 minutes'", [userId])).rows[0]?.count ?? 0);
  if (attempts >= 5) return { status: 429, error: "Bạn đã tạo nhiều mã thanh toán. Vui lòng thử lại sau." };

  const id = randomUUID();
  const code = `HIHI${randomBytes(5).toString("hex").toUpperCase()}`;
  const created = (await pool.query(`INSERT INTO payments
    (id,user_id,plan_id,amount_vnd,status,provider,transfer_code,plan_name,duration_value,duration_unit)
    VALUES($1,$2,$3,$4,'pending','sepay',$5,$6,$7,$8)
    RETURNING id,status,amount_vnd,transfer_code,plan_name,duration_value,duration_unit`,
  [id, userId, planId, amount, code, plan.name, plan.duration_value, plan.duration_unit])).rows[0];
  return { status: 201, payment: publicPayment(created, config) };
}

export async function readPayment(pool, userId, id) {
  if (!UUID.test(id)) return { status: 400, error: "Mã thanh toán không hợp lệ." };
  const row = (await pool.query("SELECT id,status FROM payments WHERE id=$1 AND user_id=$2 AND provider='sepay'", [id, userId])).rows[0];
  if (!row) return { status: 404, error: "Không tìm thấy thanh toán." };
  return { status: 200, payment: { id: row.id, status: row.status } };
}

function equalSecret(actual, expected) {
  const left = Buffer.from(actual);
  const right = Buffer.from(expected);
  return left.length === right.length && timingSafeEqual(left, right);
}

export async function receiveSePayWebhook(pool, authorization, payload, config = paymentConfig()) {
  if (!paymentReady(config)) return { status: 503, body: { success: false } };
  if (!equalSecret(authorization || "", `Apikey ${config.webhookKey}`)) return { status: 401, body: { success: false } };
  if (!payload || typeof payload !== "object" || !/^\d+$/.test(String(payload.id ?? "")) ||
      payload.transferType !== "in" || !Number.isSafeInteger(payload.transferAmount) || payload.transferAmount <= 0)
    return { status: 400, body: { success: false } };
  const configuredAccount = config.account.toUpperCase();
  const account = String(payload.accountNumber ?? "").replace(/\s+/g, "").toUpperCase();
  const subAccount = String(payload.subAccount ?? "").replace(/\s+/g, "").toUpperCase();
  if (account !== configuredAccount && subAccount !== configuredAccount)
    return { status: 200, body: { success: true } };
  const codeFromField = typeof payload.code === "string" ? payload.code.toUpperCase() : "";
  const codesInContent = typeof payload.content === "string" ? payload.content.toUpperCase().match(/\bHIHI[0-9A-F]{10}\b/g) ?? [] : [];
  const code = ORDER_CODE.test(codeFromField) ? codeFromField : codesInContent.length === 1 ? codesInContent[0] : "";
  if (!code || (codesInContent.length && !codesInContent.includes(code))) return { status: 200, body: { success: true } };

  const client = await pool.connect();
  try {
    await client.query("BEGIN");
    const payment = (await client.query(`SELECT id,user_id,plan_id,amount_vnd,status,provider_reference,duration_value,duration_unit
      FROM payments WHERE transfer_code=$1 AND provider='sepay' FOR UPDATE`, [code])).rows[0];
    const reference = `sepay:${payload.id}`;
    if (!payment || payment.status !== "pending" || Number(payment.amount_vnd) !== payload.transferAmount) {
      await client.query("ROLLBACK");
      return { status: 200, body: { success: true } };
    }
    const alreadyUsed = (await client.query("SELECT id FROM payments WHERE provider_reference=$1", [reference])).rows[0];
    if (alreadyUsed) { await client.query("ROLLBACK"); return { status: 200, body: { success: true } }; }
    if (!Number.isInteger(payment.duration_value) || !["day", "month", "year"].includes(payment.duration_unit))
      throw new Error("Invalid payment duration snapshot");
    await client.query("SELECT id FROM app_users WHERE id=$1 FOR UPDATE", [payment.user_id]);
    await client.query("UPDATE payments SET status='paid',provider_reference=$2,paid_at=now() WHERE id=$1", [payment.id, reference]);
    await client.query(`INSERT INTO pro_subscriptions(id,user_id,plan_id,payment_id,starts_at,ends_at)
      SELECT $1,$2,$3,$4,base.starts_at,base.starts_at +
        CASE $6::text WHEN 'day' THEN $5::int * interval '1 day'
          WHEN 'month' THEN $5::int * interval '1 month'
          ELSE $5::int * interval '1 year' END
      FROM (SELECT greatest(now(),coalesce(max(ends_at),now())) AS starts_at
        FROM pro_subscriptions WHERE user_id=$2 AND ends_at>now()) base`,
    [randomUUID(), payment.user_id, payment.plan_id, payment.id, payment.duration_value, payment.duration_unit]);
    await client.query("COMMIT");
    return { status: 200, body: { success: true } };
  } catch (error) {
    await client.query("ROLLBACK");
    if (error?.code === "23505") return { status: 200, body: { success: true } };
    throw error;
  } finally { client.release(); }
}
