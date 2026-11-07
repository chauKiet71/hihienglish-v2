import { randomUUID, scrypt as scryptCallback } from "node:crypto";
import { promisify } from "node:util";
import { pool, migrateDatabase } from "./db.mjs";
const scrypt = promisify(scryptCallback);
const email = process.env.ADMIN_EMAIL?.trim().toLowerCase();
const password = process.env.ADMIN_PASSWORD;
if (!email || !password || password.length < 12) throw new Error("Set ADMIN_EMAIL and ADMIN_PASSWORD (at least 12 characters)");
const salt = randomUUID();
const hash = (await scrypt(password, salt, 64)).toString("hex");
try {
  await migrateDatabase();
  await pool.query(`INSERT INTO admin_users(id,email,password_hash) VALUES($1,$2,$3)
    ON CONFLICT(email) DO UPDATE SET password_hash=EXCLUDED.password_hash`, [randomUUID(), email, `${salt}:${hash}`]);
  console.log(`Admin account ready: ${email}`);
} finally { await pool.end(); }
