const BASE = ''; // proxied to backend in dev; set env var for prod

export async function searchRecipes(q, limit=100) {
  const url = `${BASE}/recipes/search?q=${encodeURIComponent(q)}&limit=${limit}`;
  const res = await fetch(url);
  if (!res.ok) throw new Error(`Search failed: ${res.status}`);
  return res.json(); // { total, items: [...] }
}

export async function loadAll() {
  const res = await fetch(`/admin/load-recipes`, { method: 'POST' });
  if (!res.ok) throw new Error('Load failed');
  return res.json();
}

