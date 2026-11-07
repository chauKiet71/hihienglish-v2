import type { NextRequest } from "next/server";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

export async function POST(request: NextRequest): Promise<Response> {
  if (!process.env.DATABASE_URL) return Response.json({ error: "Database is not configured" }, { status: 503 });
  try {
    const { initializeApi } = await import("../../../../../server/api.mjs");
    const { pool } = await import("../../../../../server/db.mjs");
    const { handleAvatarUpload } = await import("../../../../../server/avatar-service.mjs");
    await initializeApi();
    return handleAvatarUpload(request, { pool });
  } catch (cause) {
    console.error("Avatar API failed:", cause);
    return Response.json({ error: "Không thể tải ảnh đại diện lúc này." }, { status: 500 });
  }
}
