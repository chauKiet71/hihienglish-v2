import { sameOriginRequest, suggestSentences } from "../../../../../server/sentence-suggestions.mjs";
export const runtime = "nodejs";
const budget = { start: 0, used: 0, active: 0 };
export async function POST(request: Request) {
  const fail = (error: string, status: number) => Response.json({ error }, { status });
  if (!sameOriginRequest(request)) return fail("Yêu cầu không hợp lệ.", 403);
  if (!process.env.OPENROUTER_API_KEY) return fail("Chức năng gợi ý chưa được cấu hình. Bạn có thể tự nhập câu tiếng Anh.", 503);
  if (Date.now() - budget.start > 3600000) { budget.start = Date.now(); budget.used = 0; }
  if (budget.used >= 60 || budget.active >= 3) return fail("Đã có nhiều yêu cầu gợi ý. Vui lòng thử lại sau.", 429);
  try {
    const reader = request.body?.getReader(); if (!reader) return fail("Vui lòng nhập câu tiếng Việt.", 400);
    const chunks: Uint8Array[] = []; let size = 0;
    while (true) { const { done, value } = await reader.read(); if (done) break; size += value.length; if (size > 4096) { await reader.cancel(); return fail("Câu quá dài.", 413); } chunks.push(value); }
    const input = JSON.parse(Buffer.concat(chunks).toString("utf8"));
    const vi = typeof input.vi === "string" ? input.vi.trim() : "";
    if (vi.length < 2 || vi.length > 500) return fail("Nhập câu tiếng Việt từ 2 đến 500 ký tự.", 400);
    budget.used++; budget.active++;
    try { return Response.json({ suggestions: await suggestSentences(vi) }, { headers: { "Cache-Control": "no-store" } }); }
    catch { return fail("Chưa tạo được gợi ý. Vui lòng thử lại hoặc tự nhập câu tiếng Anh.", 502); }
    finally { budget.active--; }
  } catch { return fail("Dữ liệu không hợp lệ.", 400); }
}
