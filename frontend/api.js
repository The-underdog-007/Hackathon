/** Centralized API client. Set data-api-base-url on <html> at deployment time. */
const configuredApiBaseUrl = document.documentElement.dataset.apiBaseUrl || "";
const API_BASE_URL = configuredApiBaseUrl.replace(/\/$/, "");

function apiUrl(path) { return `${API_BASE_URL}${path}`; }

async function readResponse(response) {
  const body = await response.json().catch(() => null);
  if (response.ok) return body;
  const detail = Array.isArray(body?.detail) ? body.detail.map((error) => error.msg).join(" ") : body?.detail;
  throw new Error(detail || `Request failed with status ${response.status}.`);
}

export async function auditPrompt({ systemPrompt, userPrompt, assistantResponse }) {
  const response = await fetch(apiUrl("/audit"), {
    method: "POST", headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ system_prompt: systemPrompt, user_prompt: userPrompt || null, assistant_response: assistantResponse || null }),
  });
  return readResponse(response);
}

export function getDocsUrl() { return apiUrl("/docs"); }
