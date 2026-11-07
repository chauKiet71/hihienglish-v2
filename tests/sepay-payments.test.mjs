import test from "node:test";
import assert from "node:assert/strict";
import { createPayment, paymentReady, qrUrl, readPayment, receiveSePayWebhook } from "../server/sepay-payments.mjs";

const config = { bank: "BIDV", account: "96247BG235", holder: "LE CHAU KIET", store: "HIHIENGLISH", webhookKey: "a".repeat(32) };
const planId = "10000000-0000-4000-8000-000000000001";
const paymentId = "20000000-0000-4000-8000-000000000002";
const code = "HIHI123456789A";

test("SePay QR embeds server amount and unique transfer content", async () => {
  assert.equal(paymentReady(config), true);
  assert.equal(paymentReady({ ...config, webhookKey: "" }), false);
  const url = new URL(qrUrl(config, 75_000, code));
  assert.equal(url.hostname, "vietqr.app");
  assert.equal(url.searchParams.get("bank"), "BIDV");
  assert.equal(url.searchParams.get("acc"), "96247BG235");
  assert.equal(url.searchParams.get("amount"), "75000");
  assert.equal(url.searchParams.get("des"), code);
  assert.equal(url.searchParams.get("template"), "compact");
});

test("payment creation uses the active database plan price and owner", async () => {
  const calls = [];
  const pool = { query: async (sql, args) => {
    calls.push({ sql, args });
    if (sql.includes("FROM pro_plans")) return { rows: [{ id: planId, name: "Pro 1 tháng", duration_value: 1, duration_unit: "month", price_vnd: "150000", discount_percent: 50 }] };
    if (sql.includes("FROM payments WHERE user_id") && sql.includes("status='pending'")) return { rows: [] };
    if (sql.includes("count(*)::int")) return { rows: [{ count: 0 }] };
    if (sql.includes("INSERT INTO payments")) return { rows: [{ id: args[0], status: "pending", amount_vnd: args[3], transfer_code: args[4], plan_name: args[5], duration_value: args[6], duration_unit: args[7] }] };
    throw new Error(`Unexpected SQL: ${sql}`);
  } };
  const result = await createPayment(pool, "account-a", planId, config);
  assert.equal(result.status, 201);
  assert.equal(result.payment.amount, 75_000);
  assert.match(result.payment.transferCode, /^HIHI[0-9A-F]{10}$/);
  assert.equal(new URL(result.payment.qrUrl).searchParams.get("des"), result.payment.transferCode);
  const insert = calls.find(call => call.sql.includes("INSERT INTO payments"));
  assert.equal(insert.args[1], "account-a");
  assert.equal(insert.args[3], 75_000);
  assert.equal((await createPayment(pool, "account-a", planId, { ...config, webhookKey: "" })).status, 503);
});

test("payment status is scoped to the signed-in account", async () => {
  const pool = { query: async (_sql, args) => ({ rows: args[1] === "account-a" ? [{ id: paymentId, status: "pending" }] : [] }) };
  assert.equal((await readPayment(pool, "account-a", paymentId)).payment.status, "pending");
  assert.equal((await readPayment(pool, "account-b", paymentId)).status, 404);
});

test("webhook requires API key, correct account, amount and one-time transaction", async () => {
  let writes = 0;
  let connects = 0;
  const payment = { id: paymentId, user_id: "account-a", plan_id: planId, amount_vnd: "75000", status: "pending", duration_value: 1, duration_unit: "month" };
  const client = { release() {}, async query(sql) {
    if (sql.includes("FROM payments WHERE transfer_code")) return { rows: [payment] };
    if (sql.includes("FROM payments WHERE provider_reference")) return { rows: [] };
    if (sql.includes("UPDATE payments SET status='paid'")) { writes++; payment.status = "paid"; }
    if (sql.includes("INSERT INTO pro_subscriptions")) writes++;
    return { rows: [] };
  } };
  const pool = { async connect() { connects++; return client; } };
  const payload = { id: 92704, accountNumber: config.account, transferType: "in", transferAmount: 75_000, code, content: `${code} thanh toan` };
  assert.equal((await receiveSePayWebhook(pool, "Apikey wrong", payload, config)).status, 401);
  assert.equal((await receiveSePayWebhook(pool, `Apikey ${config.webhookKey}`, { ...payload, accountNumber: "WRONG" }, config)).status, 200);
  assert.equal(connects, 0);
  await receiveSePayWebhook(pool, `Apikey ${config.webhookKey}`, { ...payload, transferAmount: 1 }, config);
  assert.equal(writes, 0);
  await receiveSePayWebhook(pool, `Apikey ${config.webhookKey}`, payload, config);
  assert.equal(writes, 2);
  await receiveSePayWebhook(pool, `Apikey ${config.webhookKey}`, payload, config);
  assert.equal(writes, 2);
});

test("SePay virtual account webhook activates the matching order from transfer content", async () => {
  let activated = false;
  const client = { release() {}, async query(sql) {
    if (sql.includes("FROM payments WHERE transfer_code")) return { rows: [{
      id: paymentId, user_id: "account-a", plan_id: planId, amount_vnd: "75000",
      status: "pending", duration_value: 1, duration_unit: "month",
    }] };
    if (sql.includes("FROM payments WHERE provider_reference")) return { rows: [] };
    if (sql.includes("INSERT INTO pro_subscriptions")) activated = true;
    return { rows: [] };
  } };
  const pool = { async connect() { return client; } };
  const payload = { id: 44404, gateway: "BIDV", accountNumber: "0000000001",
    subAccount: config.account, code: null, content: code,
    transferType: "in", transferAmount: 75_000 };
  const result = await receiveSePayWebhook(pool, `Apikey ${config.webhookKey}`, payload, config);
  assert.equal(result.status, 200);
  assert.equal(activated, true);
});
