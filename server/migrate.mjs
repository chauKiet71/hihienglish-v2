import { pool, migrateDatabase } from "./db.mjs";
try { await migrateDatabase(); }
finally { await pool.end(); }
