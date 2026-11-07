import test from "node:test";
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { handleAvatarUpload } from "../server/avatar-service.mjs";
import { detectAvatarMime } from "../server/avatar-cloudinary.mjs";

const origin = "https://hihi.example";
const png = Buffer.from([137, 80, 78, 71, 13, 10, 26, 10, 0, 0, 0, 0]);

function request(file = png, type = "image/png", cookie = "app_session=session-token") {
  const form = new FormData();
  form.set("avatar", new File([file], "avatar.png", { type }));
  return new Request(`${origin}/api/app/avatar`, { method: "POST", headers: { Origin: origin, Cookie: cookie }, body: form });
}

function context({ account = { id: "account-a", avatar_public_id: null }, failWrite = false } = {}) {
  const writes = [];
  const deleted = [];
  const pool = { query: async (sql, args) => {
    if (sql.includes("FROM app_sessions")) {
      assert.equal(args[0], createHash("sha256").update("session-token").digest("hex"));
      return { rows: account ? [account] : [] };
    }
    if (sql.startsWith("UPDATE app_users SET avatar_url")) {
      writes.push(args);
      if (failWrite) throw new Error("db unavailable");
      return { rows: [{ id: account.id }] };
    }
    throw new Error(`Unexpected query: ${sql}`);
  } };
  return { writes, deleted, pool, configured: () => true,
    upload: async () => ({ url: "https://res.cloudinary.com/demo/image/upload/avatar.png", publicId: "hihi-english/avatars/account-a/new" }),
    destroy: async id => { deleted.push(id); } };
}

test("avatar requires the signed-in session and same origin", async () => {
  const ctx = context();
  const anonymous = await handleAvatarUpload(request(png, "image/png", ""), ctx);
  assert.equal(anonymous.status, 401);
  const foreign = request();
  foreign.headers.set("Origin", "https://foreign.example");
  const rejected = await handleAvatarUpload(foreign, ctx);
  assert.equal(rejected.status, 403);
  assert.equal(ctx.writes.length, 0);
  const proxied = request();
  proxied.headers.set("Host", "hihi.example");
  assert.equal((await handleAvatarUpload(proxied, ctx)).status, 200);
  assert.equal(ctx.writes.length, 1);
});

test("avatar upload only updates the account from the session and replaces old Cloudinary image", async () => {
  const ctx = context({ account: { id: "account-a", avatar_public_id: "hihi-english/avatars/account-a/old" } });
  const result = await handleAvatarUpload(request(), ctx);
  assert.equal(result.status, 200);
  assert.deepEqual(await result.json(), { avatarUrl: "https://res.cloudinary.com/demo/image/upload/avatar.png" });
  assert.deepEqual(ctx.writes[0], ["account-a", "https://res.cloudinary.com/demo/image/upload/avatar.png", "hihi-english/avatars/account-a/new", "hihi-english/avatars/account-a/old"]);
  assert.deepEqual(ctx.deleted, ["hihi-english/avatars/account-a/old"]);
});

test("invalid image content is rejected before upload", async () => {
  const ctx = context();
  ctx.upload = () => { throw new Error("must not upload"); };
  const result = await handleAvatarUpload(request(Buffer.from("not an image")), ctx);
  assert.equal(result.status, 400);
  assert.equal(ctx.writes.length, 0);
  assert.equal(detectAvatarMime(png), "image/png");
  assert.equal(detectAvatarMime(Buffer.from("not an image")), null);
});

test("new Cloudinary image is removed when DB save fails", async () => {
  const ctx = context({ failWrite: true });
  const original = console.error;
  console.error = () => {};
  try {
    const result = await handleAvatarUpload(request(), ctx);
    assert.equal(result.status, 500);
    assert.deepEqual(ctx.deleted, ["hihi-english/avatars/account-a/new"]);
  } finally { console.error = original; }
});
