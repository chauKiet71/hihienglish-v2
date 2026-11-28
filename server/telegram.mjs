// Telegram notifications for admins. Never throws: a Telegram outage must not affect user flows.

const TIMEOUT_MS = 5000;

export function escapeHtml(value) {
  return String(value ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
}

export function formatVietnamTime(date = new Date()) {
  return new Intl.DateTimeFormat("vi-VN", {
    timeZone: "Asia/Ho_Chi_Minh", hour12: false,
    year: "numeric", month: "2-digit", day: "2-digit", hour: "2-digit", minute: "2-digit", second: "2-digit",
  }).format(date);
}

export function newUserMessage({ name, email, method, createdAt = new Date() }) {
  return [
    "🎉 <b>Người dùng mới đăng ký HihiEnglish</b>",
    `👤 Tên: ${escapeHtml(name || "(không có)")}`,
    `📧 Email: ${escapeHtml(email)}`,
    `🔑 Cách đăng ký: ${escapeHtml(method)}`,
    `🕒 Thời gian: ${escapeHtml(formatVietnamTime(createdAt))} (giờ VN)`,
  ].join("\n");
}

/** Sends an HTML message. Resolves to true on success, false when skipped or failed. Never rejects. */
export async function sendTelegramMessage(text, { env = process.env, fetchImpl = globalThis.fetch, timeoutMs = TIMEOUT_MS } = {}) {
  const token = env.TELEGRAM_BOT_TOKEN?.trim();
  const chatId = env.TELEGRAM_CHAT_ID?.trim();
  if (!token || !chatId) return false;
  try {
    const response = await fetchImpl(`https://api.telegram.org/bot${token}/sendMessage`, {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ chat_id: chatId, text, parse_mode: "HTML", disable_web_page_preview: true }),
      signal: AbortSignal.timeout(timeoutMs),
    });
    if (!response.ok) {
      const detail = await response.text().catch(() => "");
      console.error(`Telegram sendMessage failed: HTTP ${response.status} ${detail.slice(0, 300)}`);
      return false;
    }
    return true;
  } catch (cause) {
    console.error("Telegram sendMessage failed:", cause?.message ?? cause);
    return false;
  }
}

/** Fire-and-forget: call without awaiting. */
export function notifyNewUser(user, options) {
  try {
    return sendTelegramMessage(newUserMessage(user), options).catch(() => false);
  } catch (cause) {
    console.error("Telegram notification failed:", cause?.message ?? cause);
    return Promise.resolve(false);
  }
}
