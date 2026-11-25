export const API_BASE_URL = 'https://fzaepsyg89.execute-api.us-east-1.amazonaws.com/dev';

// Forma de un wish según tu API
export interface Wish {
  name: string;
  wish: string;
  wishUUID: string;
}

const endpoints = {
  create: () => `${API_BASE_URL}/wishes`,               // POST
  list:   () => `${API_BASE_URL}/wishes`,               // GET
  get:    (uuid: string) => `${API_BASE_URL}/wishes/${encodeURIComponent(uuid)}`, // GET por uuid
};

async function handle(res: Response) {
  if (!res.ok) {
    const text = await res.text().catch(() => '');
    throw new Error(`Error ${res.status}: ${text || res.statusText}`);
  }
  return res.json();
}

// POST /wishes — envía { name, wish }; el backend genera wishUUID
export async function crearWish(data: { name: string; wish: string }): Promise<Wish> {
  const res = await fetch(endpoints.create(), {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data),
  });
  return handle(res);
}

// GET /wishes — devuelve { items: Wish[] }
export async function listarWishes(): Promise<Wish[]> {
  const res = await fetch(endpoints.list());
  const data = await handle(res);
  return data.items ?? [];
}

// GET /wishes/{uuid} — devuelve un Wish
export async function obtenerWish(uuid: string): Promise<Wish> {
  const res = await fetch(endpoints.get(uuid));
  return handle(res);
}

