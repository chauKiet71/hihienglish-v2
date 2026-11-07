export const dynamic = "force-dynamic";

export function GET() {
  // Only the public OAuth client identifier is exposed, never the secret.
  return Response.json({ googleClientId: process.env.GOOGLE_CLIENT_ID?.trim() || null }, {
    headers: { "Cache-Control": "no-store" },
  });
}
