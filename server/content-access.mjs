export async function readContentAccess(pool, user) {
  const rules = await pool.query("SELECT content_id,access FROM content_access");
  const subscription = user ? await pool.query("SELECT 1 FROM pro_subscriptions WHERE user_id=$1 AND starts_at<=now() AND ends_at>now() LIMIT 1", [user.id]) : { rows: [] };
  return { access: Object.fromEntries(rules.rows.map(row => [row.content_id, row.access])), hasPro: subscription.rows.length > 0 };
}
