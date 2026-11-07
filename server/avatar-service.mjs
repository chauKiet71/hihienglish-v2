import { createHash } from "node:crypto";
import { MAX_AVATAR_BYTES, cloudinaryConfigured, detectAvatarMime, destroyAvatar, uploadAvatar } from "./avatar-cloudinary.mjs";

const json = (value, status = 200) => Response.json(value, { status, headers: { "Cache-Control": "no-store" } });
const failure = (status, error) => json({ error }, status);
const MAX_REQUEST_BYTES = MAX_AVATAR_BYTES + 64 * 1024;

async function limitedFormData(request) {
  const reader = request.body?.getReader();
  if (!reader) return null;
  const chunks = [];
  let size = 0;
  try {
    while (true) {
      const { done, value } = await reader.read();
      if (done) break;
      size += value.byteLength;
      if (size > MAX_REQUEST_BYTES) { await reader.cancel(); return null; }
      chunks.push(value);
    }
    const copy = new Request("http://localhost/avatar", { method: "POST", headers: { "Content-Type": request.headers.get("content-type") }, body: Buffer.concat(chunks) });
    return await copy.formData();
  } catch { return null; }
}

function sessionToken(request) {
  return request.headers.get("cookie")?.split(/;\s*/).find(part => part.startsWith("app_session="))?.slice("app_session=".length) ?? null;
}

export async function handleAvatarUpload(request, { pool, upload = uploadAvatar, destroy = destroyAvatar, configured = cloudinaryConfigured }) {
  let sameOrigin = false;
  try { sameOrigin = new URL(request.headers.get("origin")).host === (request.headers.get("host") || new URL(request.url).host); } catch { /* A browser upload must supply a valid Origin. */ }
  if (!sameOrigin) return failure(403, "Yêu cầu không hợp lệ.");
  const token = sessionToken(request);
  if (!token) return failure(401, "Vui lòng đăng nhập để đổi ảnh đại diện.");
  const user = (await pool.query(`SELECT u.id,u.avatar_public_id FROM app_sessions s
    JOIN app_users u ON u.id=s.user_id WHERE s.token_hash=$1 AND s.expires_at>now() AND u.disabled_at IS NULL`,
  [createHash("sha256").update(token).digest("hex")])).rows[0];
  if (!user) return failure(401, "Phiên đăng nhập đã hết hạn.");
  if (!configured()) return failure(503, "Chức năng tải ảnh chưa được cấu hình.");
  const contentType = request.headers.get("content-type") ?? "";
  if (!/^multipart\/form-data;\s*boundary=/.test(contentType)) return failure(400, "Vui lòng chọn một ảnh hợp lệ.");
  const declaredSize = Number(request.headers.get("content-length"));
  if (declaredSize > MAX_REQUEST_BYTES) return failure(413, "Ảnh cần nhỏ hơn 2 MB.");
  const form = await limitedFormData(request);
  if (!form) return failure(413, "Ảnh không hợp lệ hoặc quá lớn.");
  const files = form.getAll("avatar");
  if (files.length !== 1 || typeof files[0] === "string" || !files[0] || typeof files[0].arrayBuffer !== "function") return failure(400, "Vui lòng chọn một ảnh hợp lệ.");
  const file = files[0];
  if (!file.size || file.size > MAX_AVATAR_BYTES) return failure(413, "Ảnh cần nhỏ hơn 2 MB.");
  const buffer = Buffer.from(await file.arrayBuffer());
  const mime = detectAvatarMime(buffer);
  if (!mime || file.type !== mime) return failure(400, "Chỉ hỗ trợ ảnh JPG, PNG hoặc WebP.");
  let uploaded;
  try { uploaded = await upload(buffer, mime, user.id); }
  catch (cause) { console.error("Avatar upload failed:", cause); return failure(502, "Chưa tải được ảnh đại diện. Vui lòng thử lại."); }
  try {
    const saved = await pool.query(`UPDATE app_users SET avatar_url=$2,avatar_public_id=$3
      WHERE id=$1 AND avatar_public_id IS NOT DISTINCT FROM $4 AND disabled_at IS NULL RETURNING id`,
    [user.id, uploaded.url, uploaded.publicId, user.avatar_public_id]);
    if (!saved.rows.length) {
      try { await destroy(uploaded.publicId); } catch (cause) { console.error("Avatar cleanup failed:", cause); }
      return failure(409, "Ảnh đại diện đã thay đổi. Vui lòng thử lại.");
    }
  } catch (cause) {
    console.error("Avatar save failed:", cause);
    try { await destroy(uploaded.publicId); } catch (cleanupError) { console.error("Avatar cleanup failed:", cleanupError); }
    return failure(500, "Chưa lưu được ảnh đại diện. Vui lòng thử lại.");
  }
  if (user.avatar_public_id && user.avatar_public_id !== uploaded.publicId) {
    try { await destroy(user.avatar_public_id); } catch (cause) { console.error("Old avatar cleanup failed:", cause); }
  }
  return json({ avatarUrl: uploaded.url });
}
