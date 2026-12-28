// Requests go to /api, which the Vite dev server or nginx forwards to the API.

const BASE_URL = "/api";

export async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${BASE_URL}${path}`, {
    ...init,
    headers: { "Content-Type": "application/json", ...init?.headers },
  });
  if (!response.ok) {
    const body = await response.json().catch(() => null);
    const detail =
      typeof body?.detail === "string" ? body.detail : response.statusText;
    throw new Error(`${response.status}: ${detail}`);
  }
  // 204 No Content has no body to parse
  return (response.status === 204 ? undefined : await response.json()) as T;
}
