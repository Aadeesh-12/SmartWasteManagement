export const API_BASE = "http://127.0.0.1:5000/api";

export async function getBins() {
  const res = await fetch(`${API_BASE}/bins`);
  return await res.json();
}

export async function getBinReadings(bin_id) {
  const res = await fetch(`${API_BASE}/bin/${bin_id}/readings`);
  return await res.json();
}
