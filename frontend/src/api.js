// Small wrapper around the clinic API.
const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

async function request(path, { token, ...options } = {}) {
  const headers = { "Content-Type": "application/json", ...(options.headers || {}) };
  if (token) headers.Authorization = `Bearer ${token}`;

  const response = await fetch(`${API_URL}${path}`, { ...options, headers });
  if (!response.ok) {
    const body = await response.json().catch(() => ({}));
    throw new Error(body.detail || `Request failed (${response.status})`);
  }
  return response.status === 204 ? null : response.json();
}

export function login(username, password) {
  return request("/auth/login", { method: "POST", body: JSON.stringify({ username, password }) });
}

export function logout(token) {
  return request("/auth/logout", { method: "POST", token });
}

export function getPatients(token) {
  return request("/patients", { token });
}
