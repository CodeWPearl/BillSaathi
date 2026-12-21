import { z } from "zod";

/**
 * Typed client for the BillSaathi API.
 *
 * In the browser we call relative URLs (/api/...), which Next.js rewrites
 * to the FastAPI project (see next.config.ts), so users only see one domain
 * and no API keys ever reach the browser.
 */

export class ApiError extends Error {
  constructor(
    message: string,
    readonly status: number,
    readonly requestId: string | null,
  ) {
    super(message);
    this.name = "ApiError";
  }
}

async function request<T>(path: string, schema: z.ZodType<T>, init?: RequestInit): Promise<T> {
  const response = await fetch(path, {
    ...init,
    headers: { Accept: "application/json", ...init?.headers },
  });
  const requestId = response.headers.get("X-Request-ID");
  if (!response.ok) {
    throw new ApiError(`${path} failed with ${response.status}`, response.status, requestId);
  }
  return schema.parse(await response.json());
}

export const healthSchema = z.object({
  status: z.literal("ok"),
  version: z.string(),
  env: z.string(),
});
export type Health = z.infer<typeof healthSchema>;

export const api = {
  health: (init?: RequestInit) => request("/api/health", healthSchema, init),
};
