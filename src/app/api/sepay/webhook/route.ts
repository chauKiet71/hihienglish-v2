import type { NextRequest } from "next/server";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

export async function POST(request: NextRequest): Promise<Response> {
  if (!process.env.DATABASE_URL) return Response.json({ success: false }, { status: 503 });
  const declared = Number(request.headers.get("content-length"));
  if (declared > 16_384) return Response.json({ success: false }, { status: 413 });
  const reader = request.body?.getReader();
  if (!reader) return Response.json({ success: false }, { status: 400 });
  const chunks: Uint8Array[] = [];
  let size = 0;
  while (true) {
    const { done, value } = await reader.read();
    if (done) break;
    size += value.byteLength;
    if (size > 16_384) {
      await reader.cancel();
      return Response.json({ success: false }, { status: 413 });
    }
    chunks.push(value);
  }
  const raw = Buffer.concat(chunks).toString("utf8");
  let payload: unknown;
  try { payload = JSON.parse(raw); } catch { return Response.json({ success: false }, { status: 400 }); }
  try {
    const { initializeApi } = await import("../../../../../server/api.mjs");
    const { pool } = await import("../../../../../server/db.mjs");
    const { receiveSePayWebhook } = await import("../../../../../server/sepay-payments.mjs");
    await initializeApi();
    const result = await receiveSePayWebhook(pool, request.headers.get("authorization"), payload);
    return Response.json(result.body, { status: result.status, headers: { "Cache-Control": "no-store" } });
  } catch (error) {
    console.error("SePay webhook processing failed:", error);
    return Response.json({ success: false }, { status: 500 });
  }
}
