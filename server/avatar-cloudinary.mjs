import { createHash, randomUUID } from "node:crypto";

export const MAX_AVATAR_BYTES = 2 * 1024 * 1024;
const folder = "hihi-english/avatars";

export function detectAvatarMime(buffer) {
  if (buffer.length >= 3 && buffer[0] === 0xff && buffer[1] === 0xd8 && buffer[2] === 0xff) return "image/jpeg";
  if (buffer.length >= 8 && buffer.subarray(0, 8).equals(Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]))) return "image/png";
  if (buffer.length >= 12 && buffer.toString("ascii", 0, 4) === "RIFF" && buffer.toString("ascii", 8, 12) === "WEBP") return "image/webp";
  return null;
}

export function cloudinaryConfigured() {
  const { CLOUDINARY_CLOUD_NAME: cloud, CLOUDINARY_API_KEY: key, CLOUDINARY_API_SECRET: secret } = process.env;
  return Boolean(cloud && /^[a-zA-Z0-9_-]+$/.test(cloud) && key && /^\d+$/.test(key) && secret && secret.length >= 10 && !secret.startsWith("your-"));
}

function credentials() {
  if (!cloudinaryConfigured()) throw new Error("Cloudinary is not configured");
  return { cloud: process.env.CLOUDINARY_CLOUD_NAME, key: process.env.CLOUDINARY_API_KEY, secret: process.env.CLOUDINARY_API_SECRET };
}

function signature(params, secret) {
  const data = Object.entries(params).sort(([a], [b]) => a.localeCompare(b)).map(([key, value]) => `${key}=${value}`).join("&");
  return createHash("sha1").update(`${data}${secret}`).digest("hex");
}

function endpoint(cloud, action) {
  return `https://api.cloudinary.com/v1_1/${cloud}/image/${action}`;
}

export async function uploadAvatar(buffer, mime, userId) {
  if (!Buffer.isBuffer(buffer) || !buffer.length || buffer.length > MAX_AVATAR_BYTES || detectAvatarMime(buffer) !== mime) throw new Error("Invalid avatar image");
  const { cloud, key, secret } = credentials();
  const publicId = `${folder}/${userId}/${randomUUID()}`;
  const params = { public_id: publicId, timestamp: String(Math.floor(Date.now() / 1000)) };
  const form = new FormData();
  form.set("file", new Blob([buffer], { type: mime }), `avatar.${mime.split("/")[1] === "jpeg" ? "jpg" : mime.split("/")[1]}`);
  for (const [name, value] of Object.entries(params)) form.set(name, value);
  form.set("api_key", key);
  form.set("signature", signature(params, secret));
  const response = await fetch(endpoint(cloud, "upload"), { method: "POST", body: form, signal: AbortSignal.timeout(25_000) });
  if (!response.ok) throw new Error("Cloudinary upload failed");
  const uploaded = await response.json();
  const url = new URL(uploaded.secure_url);
  if (uploaded.public_id !== publicId || uploaded.resource_type !== "image" || url.protocol !== "https:" || url.hostname !== "res.cloudinary.com" || !url.pathname.startsWith(`/${cloud}/image/upload/`)) throw new Error("Invalid Cloudinary response");
  return { publicId, url: uploaded.secure_url };
}

export async function destroyAvatar(publicId) {
  if (typeof publicId !== "string" || !publicId.startsWith(`${folder}/`)) return;
  const { cloud, key, secret } = credentials();
  const params = { public_id: publicId, timestamp: String(Math.floor(Date.now() / 1000)) };
  const form = new FormData();
  for (const [name, value] of Object.entries(params)) form.set(name, value);
  form.set("api_key", key);
  form.set("signature", signature(params, secret));
  const response = await fetch(endpoint(cloud, "destroy"), { method: "POST", body: form, signal: AbortSignal.timeout(15_000) });
  if (!response.ok) throw new Error("Cloudinary delete failed");
}
