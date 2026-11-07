import test from "node:test";
import assert from "node:assert/strict";

process.env.DATABASE_URL ||= "postgresql://unused:unused@localhost/unused";
const { ensureSchema, missingColumns } = await import("../server/db.mjs");

test("schema reconciliation renames legacy tier data before creating Pro tables and indexes", async () => {
  const statements = [];
  await ensureSchema({ query: async sql => { statements.push(sql); } });
  assert.match(statements[0], /ALTER TABLE public\.vip_plans RENAME TO pro_plans/);
  assert.match(statements[1], /CREATE TABLE IF NOT EXISTS admin_users/);
  assert.match(statements.at(-1), /CREATE INDEX IF NOT EXISTS payments_created_at_idx/);
  const expected = Object.values(missingColumns).reduce((total, columns) => total + columns.length, 0);
  assert.equal(statements.length, expected + Object.keys(missingColumns).length + 6);
  assert(statements.indexOf("ALTER TABLE admin_users ADD COLUMN IF NOT EXISTS id uuid") < statements.findIndex(sql => sql.includes("CREATE TABLE IF NOT EXISTS admin_sessions")));
  assert(statements.some(sql => sql === "ALTER TABLE pro_plans ADD COLUMN IF NOT EXISTS discount_percent integer NOT NULL DEFAULT 0"));
  assert(statements.some(sql => sql === "ALTER TABLE payments ADD COLUMN IF NOT EXISTS paid_at timestamptz"));
  assert(statements.some(sql => sql.includes("UPDATE public.content_access SET access = 'pro' WHERE access = 'vip'")));
  assert(statements.some(sql => sql.includes("UPDATE pro_plans SET name = regexp_replace")));
  const expandAt = statements.findIndex(sql => sql.includes("ALTER TABLE public.pro_plans ALTER COLUMN months DROP NOT NULL"));
  const backfillAt = statements.findIndex(sql => sql.includes("SET duration_value = COALESCE(duration_value, months)"));
  assert(expandAt > statements.findIndex(sql => sql.includes("CREATE TABLE IF NOT EXISTS pro_plans")));
  assert(backfillAt > expandAt);
});
