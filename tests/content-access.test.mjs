import test from "node:test";
import assert from "node:assert/strict";
import { readContentAccess } from "../server/content-access.mjs";
test("content rules reflect admin changes and Pro is checked against the signed-in account", async () => {
  let access = "free";
  const pool = { query: async (sql, args) => {
    if (sql.includes("content_access")) return { rows: [{ content_id: "lesson", access }] };
    assert.match(sql, /starts_at<=now\(\) AND ends_at>now\(\)/);
    return { rows: args[0] === "active-user" ? [{}] : [] };
  } };
  assert.equal((await readContentAccess(pool, null)).access.lesson, "free");
  access = "pro";
  assert.deepEqual(await readContentAccess(pool, null), { access: { lesson: "pro" }, hasPro: false });
  assert.equal((await readContentAccess(pool, { id: "expired-user" })).hasPro, false);
  assert.equal((await readContentAccess(pool, { id: "active-user" })).hasPro, true);
});
