import test from "node:test";
import assert from "node:assert/strict";
import { randomBytes, scryptSync } from "node:crypto";
import { appAuth } from "../server/app-auth.mjs";

test("study progress accepts only the signed-in account ID", async () => {
  const writes = [];
  const account = { id: "account-a", email: "a@example.com", display_name: "A", password_hash: "hash", study_state: null };
  const pool = { query: async (sql, args) => {
    if (sql.startsWith("SELECT") && sql.includes("FROM app_sessions")) return { rows: [account] };
    if (sql.includes("UPDATE app_users SET study_state")) { writes.push(args); return { rows: [] }; }
    throw new Error(`Unexpected query: ${sql}`);
  } };
  const responses = [];
  const context = { pool, body: async req => req.payload, cookie: () => ({ app_session: "token" }),
    send: (_res, status, value) => responses.push({ status, value }),
    error: (_res, status, message) => responses.push({ status, message }) };
  const study = { saved: [], completed: [] };
  await appAuth({ method: "POST", payload: { userId: "account-b", study }, socket: {} }, {}, "/api/app/progress", context);
  assert.equal(responses.at(-1).status, 400);
  assert.equal(writes.length, 0);
  await appAuth({ method: "POST", payload: { userId: "account-a", study }, socket: {} }, {}, "/api/app/progress", context);
  assert.equal(responses.at(-1).status, 200);
  assert.equal(writes.length, 1);
});

test("profile writes are scoped to the authenticated account", async () => {
  const writes = [];
  const account = { id: "account-a", email: "a@example.com", display_name: "A", password_hash: null, study_state: null };
  const pool = { query: async (sql, args) => {
    if (sql.includes("FROM app_sessions")) return { rows: [account] };
    if (sql.includes("UPDATE app_users SET display_name")) { writes.push(args); return { rows: [{ ...account, display_name: args[1] }] }; }
    throw new Error(`Unexpected query: ${sql}`);
  } };
  const responses = [];
  const context = { pool, body: async req => req.payload, cookie: req => req.session ? { app_session: "token" } : {},
    send: (_res, status, value) => responses.push({ status, value }), error: (_res, status, message) => responses.push({ status, message }) };
  await appAuth({ method: "POST", payload: { name: "Tên mới", userId: "account-b" }, session: true, socket: {} }, {}, "/api/app/profile", context);
  assert.equal(responses.at(-1).value.user.name, "Tên mới");
  assert.deepEqual(writes[0], ["account-a", "Tên mới"]);
  await appAuth({ method: "POST", payload: { name: "Đổi trộm" }, session: false, socket: {} }, {}, "/api/app/profile", context);
  assert.equal(responses.at(-1).status, 401);
  assert.equal(writes.length, 1);
});

test("password change checks the current password and keeps only the current session", async () => {
  const salt = randomBytes(16).toString("hex");
  const stored = `${salt}:${scryptSync("current-password", salt, 64).toString("hex")}`;
  const account = { id: "account-a", email: "a@example.com", display_name: "A", password_hash: stored, study_state: null };
  const writes = [];
  const pool = { query: async (sql, args) => {
    if (sql.startsWith("SELECT") && sql.includes("FROM app_sessions")) return { rows: [account] };
    if (sql.includes("UPDATE app_users SET password_hash") || sql.includes("DELETE FROM app_sessions")) { writes.push({ sql, args }); return { rows: [] }; }
    throw new Error(`Unexpected query: ${sql}`);
  } };
  const responses = [];
  const context = { pool, body: async req => req.payload, cookie: () => ({ app_session: "token" }),
    send: (_res, status, value) => responses.push({ status, value }), error: (_res, status, message) => responses.push({ status, message }) };
  await appAuth({ method: "POST", payload: { currentPassword: "wrong", newPassword: "new-password-123" }, socket: {} }, {}, "/api/app/change-password", context);
  assert.equal(responses.at(-1).status, 401);
  assert.equal(writes.length, 0);
  await appAuth({ method: "POST", payload: { currentPassword: "current-password", newPassword: "new-password-123" }, socket: {} }, {}, "/api/app/change-password", context);
  assert.equal(responses.at(-1).status, 200);
  assert.deepEqual(writes.map(item => item.args[0]), ["account-a", "account-a"]);
  assert.match(writes[1].sql, /token_hash<>\$2/);
});
