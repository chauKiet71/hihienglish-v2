import type { NextRequest } from "next/server";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

type LegacyResponse = {
  status: number;
  headers: Headers;
  body: string;
  setHeader: (name: string, value: string) => void;
  writeHead: (status: number, headers?: Record<string, string>) => void;
  end: (value?: string) => void;
};

async function handle(request: NextRequest): Promise<Response> {
  if (!process.env.DATABASE_URL) {
    return Response.json({ error: "Database is not configured" }, { status: 503 });
  }
  try {
    // Keep the existing domain and authentication logic while Next owns HTTP routing.
    const { api, initializeApi } = await import("../../../../server/api.mjs");
    await initializeApi();
    let requestBody = "";
    if (request.method === "POST") {
      const limit = 256_000;
      const declared = Number(request.headers.get("content-length"));
      if (declared > limit) return Response.json({ error: "Request too large" }, { status: 413 });
      const reader = request.body?.getReader();
      if (reader) {
        const chunks: Uint8Array[] = [];
        let size = 0;
        while (true) {
          const { done, value } = await reader.read();
          if (done) break;
          size += value.byteLength;
          if (size > limit) {
            await reader.cancel();
            return Response.json({ error: "Request too large" }, { status: 413 });
          }
          chunks.push(value);
        }
        requestBody = new TextDecoder().decode(Buffer.concat(chunks));
      }
    }
    const trustedHeader = process.env.TRUSTED_CLIENT_IP_HEADER?.toLowerCase();
    const clientAddress = trustedHeader && /^[a-z0-9-]+$/.test(trustedHeader)
      ? request.headers.get(trustedHeader) || "unknown"
      : "unknown";
    const req = {
      method: request.method,
      headers: Object.fromEntries(request.headers.entries()),
      // Only use an IP header when the deployment's ingress overwrites it.
      socket: { remoteAddress: clientAddress },
      async *[Symbol.asyncIterator]() { if (requestBody) yield Buffer.from(requestBody); },
    };
    const res: LegacyResponse = {
      status: 200,
      headers: new Headers(),
      body: "",
      setHeader(name, value) { this.headers.set(name, value); },
      writeHead(status, headers) {
        this.status = status;
        for (const [name, value] of Object.entries(headers || {})) this.headers.set(name, value);
      },
      end(value = "") { this.body = value; },
    };
    await api(req, res, request.nextUrl.pathname);
    return new Response(res.body, { status: res.status, headers: res.headers });
  } catch (cause) {
    console.error("API request failed:", cause);
    return Response.json({ error: "Server error" }, { status: 500 });
  }
}

export const GET = handle;
export const POST = handle;
