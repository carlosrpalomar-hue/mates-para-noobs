// Servidor de la web en Cloudflare.
// Los archivos de dist (la web y los PDF) los sirve Cloudflare directamente; este código
// solo se ejecuta cuando la dirección pedida NO es un archivo:
//   POST /api/pedir     → guarda una petición de "Pide tu ficha o vídeo" y te avisa por correo
//   POST /api/baja      → da de baja de los avisos a quien trae su código
//   POST /api/borrar    → borra todos los datos de quien trae su código
//   /privacidad, /baja, /aviso-legal → páginas de la web (se sirve index.html y React pinta la página)
// Todo lo demás → 404.

import { EmailMessage } from 'cloudflare:email';

const PAGINAS = new Set(['/privacidad', '/baja', '/aviso-legal']);
const PERFILES = new Set(['', 'Alumno/a', 'Profesor/a', 'Familia']);
const TIPOS = new Set(['Ficha', 'Vídeo', 'Las dos']);
const CURSOS = new Set(['1º ESO', '2º ESO', '3º ESO', '4º ESO', '1º Bachillerato', '2º Bachillerato']);
const TEMAS = {
  aritmetica: 'Aritmética y Números', algebra: 'Álgebra', ecuaciones: 'Ecuaciones y Sistemas',
  inecuaciones: 'Inecuaciones', sucesiones: 'Sucesiones y Progresiones', funciones: 'Funciones y Límites',
  geometria: 'Geometría y Vectores', matrices: 'Matrices y Determinantes', integrales: 'Integrales y Derivadas',
  otro: 'Otro tema',
};
const MAX_TEXTO = 500;
const REMITENTE = 'avisos@matesparanoobs.com';
const DESTINO = 'matesparanoobs@gmail.com';

// Cabeceras de seguridad: las MISMAS que public/_headers (que solo cubre los archivos).
// Si cambias una, cambia la otra. Lista blanca (CSP): ver comentario en public/_headers.
const CABECERAS = {
  'Content-Security-Policy': "default-src 'self'; script-src 'self' https://challenges.cloudflare.com; style-src 'self' 'unsafe-inline'; img-src 'self' data: https://img.youtube.com https://i.ytimg.com; font-src 'self' data:; connect-src 'self' https://challenges.cloudflare.com; frame-src https://www.youtube-nocookie.com https://challenges.cloudflare.com; frame-ancestors 'none'; base-uri 'self'; form-action 'self'; object-src 'none'",
  'Strict-Transport-Security': 'max-age=31536000; includeSubDomains',
  'X-Content-Type-Options': 'nosniff',
  'X-Frame-Options': 'DENY',
  'Referrer-Policy': 'strict-origin-when-cross-origin',
  'Permissions-Policy': 'camera=(), microphone=(), geolocation=(), payment=(), usb=()',
};

function conCabeceras(res) {
  const r = new Response(res.body, res); // copia editable de la respuesta
  for (const [k, v] of Object.entries(CABECERAS)) r.headers.set(k, v);
  return r;
}

export default {
  async fetch(request, env) {
    return conCabeceras(await atender(request, env));
  },

  // Tarea diaria (ver "triggers" en wrangler.jsonc): borra el correo de las peticiones
  // con más de un año, como promete la política de privacidad. La petición se queda,
  // pero sin correo. La lista de avisos para profesores no se toca.
  async scheduled(event, env, ctx) {
    ctx.waitUntil(limpiarCorreosAntiguos(env.DB));
  },
};

async function atender(request, env) {
    const url = new URL(request.url);
    try {
      if (url.pathname.startsWith('/api/')) {
        if (request.method !== 'POST') return json({ ok: false, error: 'Método no permitido' }, 405);
        await prepararTablas(env.DB);
        if (url.pathname === '/api/pedir') return await pedir(request, env);
        if (url.pathname === '/api/baja') return await baja(request, env);
        if (url.pathname === '/api/borrar') return await borrar(request, env);
        return json({ ok: false, error: 'No existe' }, 404);
      }
      if (PAGINAS.has(url.pathname)) {
        // Se pide "/" (no "/index.html", que Cloudflare redirige a "/") y se entrega en esta dirección.
        return env.ASSETS.fetch(new Request(new URL('/', url), request));
      }
      return new Response('Página no encontrada', { status: 404, headers: { 'content-type': 'text/plain; charset=utf-8' } });
    } catch (err) {
      console.error(err);
      return json({ ok: false, error: 'Error del servidor' }, 500);
    }
}

async function limpiarCorreosAntiguos(db) {
  await prepararTablas(db);
  const haceUnAno = new Date(Date.now() - 365 * 24 * 60 * 60 * 1000).toISOString();
  const r = await db.prepare(
    'UPDATE peticiones SET email = NULL, codigo = NULL WHERE email IS NOT NULL AND fecha < ?'
  ).bind(haceUnAno).run();
  console.log(`Limpieza: ${r.meta.changes} correos de peticiones antiguas borrados`);
}

// ── Tablas (se crean solas la primera vez) ────────────────────────────────────
let tablasListas = false;
async function prepararTablas(db) {
  if (tablasListas) return;
  await db.batch([
    db.prepare(`CREATE TABLE IF NOT EXISTS peticiones (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      fecha TEXT NOT NULL,
      perfil TEXT, curso TEXT NOT NULL, tema TEXT NOT NULL, texto TEXT NOT NULL,
      email TEXT, codigo TEXT,
      estado TEXT NOT NULL DEFAULT 'Pendiente')`),
    db.prepare(`CREATE TABLE IF NOT EXISTS suscriptores (
      email TEXT PRIMARY KEY,
      fecha_alta TEXT NOT NULL,
      codigo TEXT NOT NULL UNIQUE,
      de_baja INTEGER NOT NULL DEFAULT 0,
      fecha_baja TEXT)`),
  ]);
  // Columna añadida después (ficha, vídeo o las dos). Si ya existe, SQLite da error y no pasa nada.
  try { await db.prepare('ALTER TABLE peticiones ADD COLUMN tipo TEXT').run(); } catch { /* ya estaba */ }
  tablasListas = true;
}

// ── POST /api/pedir ───────────────────────────────────────────────────────────
async function pedir(request, env) {
  const d = await leerJSON(request);
  if (!d) return json({ ok: false, error: 'Datos no válidos' }, 400);

  // Campo trampa: si viene relleno es un robot. Se responde "ok" sin guardar nada.
  if (d.web) return json({ ok: true });

  const perfil = str(d.perfil);
  const tipo = str(d.tipo) || 'Ficha';
  const curso = str(d.curso);
  const tema = str(d.tema);
  const texto = str(d.texto).trim().slice(0, MAX_TEXTO);
  const email = str(d.email).trim().toLowerCase();
  const permiso = d.permiso === true;
  const novedades = d.novedades === true && perfil === 'Profesor/a';

  if (!PERFILES.has(perfil) || !TIPOS.has(tipo) || !CURSOS.has(curso) || !(tema in TEMAS) || texto.length < 10) {
    return json({ ok: false, error: 'Faltan datos o no son válidos' }, 400);
  }
  if (email && (!correoValido(email) || !permiso)) {
    return json({ ok: false, error: 'Revisa el correo y acepta la casilla de privacidad' }, 400);
  }
  if (novedades && !email) return json({ ok: false, error: 'Falta el correo para los avisos' }, 400);

  if (!(await humano(request, env, str(d.turnstile)))) {
    return json({ ok: false, error: 'No hemos podido comprobar que no eres un robot. Recarga la página y prueba otra vez.' }, 403);
  }

  const ahora = new Date().toISOString();
  const codigo = email ? nuevoCodigo() : null;
  await env.DB.prepare(
    'INSERT INTO peticiones (fecha, tipo, perfil, curso, tema, texto, email, codigo) VALUES (?, ?, ?, ?, ?, ?, ?, ?)'
  ).bind(ahora, tipo, perfil || null, curso, TEMAS[tema], texto, email || null, codigo).run();

  if (novedades) {
    // Si ya estaba, se reactiva (lo ha vuelto a pedir); si no, se da de alta con su código.
    await env.DB.prepare(
      `INSERT INTO suscriptores (email, fecha_alta, codigo) VALUES (?, ?, ?)
       ON CONFLICT(email) DO UPDATE SET de_baja = 0, fecha_baja = NULL`
    ).bind(email, ahora, nuevoCodigo()).run();
  }

  await avisarte(env, { tipo, perfil, curso, tema: TEMAS[tema], texto, email, novedades });
  return json({ ok: true });
}

// ── POST /api/baja  { codigo } ────────────────────────────────────────────────
async function baja(request, env) {
  const codigo = str((await leerJSON(request))?.codigo);
  if (!codigoValido(codigo)) return json({ ok: false, error: 'Enlace no válido' }, 400);
  const r = await env.DB.prepare(
    `UPDATE suscriptores SET de_baja = 1, fecha_baja = ? WHERE codigo = ?`
  ).bind(new Date().toISOString(), codigo).run();
  // El código de una petición suelta (sin lista de avisos) también vale: no hay nada que dar de baja.
  const existe = r.meta.changes > 0 || (await env.DB.prepare('SELECT 1 FROM peticiones WHERE codigo = ?').bind(codigo).first());
  if (!existe) return json({ ok: false, error: 'Este enlace ya no existe (puede que ya borraras tus datos)' }, 404);
  return json({ ok: true });
}

// ── POST /api/borrar  { codigo } ──────────────────────────────────────────────
async function borrar(request, env) {
  const codigo = str((await leerJSON(request))?.codigo);
  if (!codigoValido(codigo)) return json({ ok: false, error: 'Enlace no válido' }, 400);
  const fila = (await env.DB.prepare('SELECT email FROM suscriptores WHERE codigo = ?').bind(codigo).first())
    || (await env.DB.prepare('SELECT email FROM peticiones WHERE codigo = ?').bind(codigo).first());
  if (!fila?.email) return json({ ok: false, error: 'Este enlace ya no existe (puede que ya borraras tus datos)' }, 404);
  // Se borra todo lo que tenga ese correo, en las dos tablas.
  await env.DB.batch([
    env.DB.prepare('DELETE FROM peticiones WHERE email = ?').bind(fila.email),
    env.DB.prepare('DELETE FROM suscriptores WHERE email = ?').bind(fila.email),
  ]);
  return json({ ok: true });
}

// ── Antispam (Cloudflare Turnstile) ──────────────────────────────────────────
// Si aún no se ha configurado la clave secreta, no se comprueba (útil en pruebas).
async function humano(request, env, token) {
  if (!env.TURNSTILE_SECRET) return true;
  if (!token) return false;
  const body = new FormData();
  body.append('secret', env.TURNSTILE_SECRET);
  body.append('response', token);
  const ip = request.headers.get('CF-Connecting-IP');
  if (ip) body.append('remoteip', ip);
  const r = await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify', { method: 'POST', body });
  const res = await r.json();
  return res.success === true;
}

// ── Aviso a tu Gmail (Cloudflare Email Routing) ───────────────────────────────
// Si el envío falla, la petición ya está guardada: no se pierde nada.
async function avisarte(env, p) {
  if (!env.AVISO) return;
  try {
    const que = p.tipo === 'Las dos' ? 'ficha y vídeo' : p.tipo.toLowerCase();
    const asunto = `📩 Piden ${que}: ${p.curso} · ${p.tema}`;
    const cuerpo = [
      `Qué pide: ${p.tipo === 'Las dos' ? 'Ficha y vídeo' : p.tipo}`,
      `Curso: ${p.curso}`,
      `Tema: ${p.tema}`,
      `Quién: ${p.perfil || 'No lo dice'}`,
      `Correo: ${p.email || 'No ha dejado'}`,
      p.novedades ? 'Se ha apuntado a los avisos para profesores.' : null,
      '',
      'Qué necesita:',
      p.texto,
      '',
      '— Aviso automático de matesparanoobs.com',
    ].filter((l) => l !== null).join('\r\n');
    const raw = [
      `From: Mates para Noobs <${REMITENTE}>`,
      `To: ${DESTINO}`,
      p.email ? `Reply-To: ${p.email}` : null,
      `Subject: =?UTF-8?B?${b64(asunto)}?=`,
      `Date: ${new Date().toUTCString()}`,
      `Message-ID: <${crypto.randomUUID()}@matesparanoobs.com>`,
      'MIME-Version: 1.0',
      'Content-Type: text/plain; charset=UTF-8',
      'Content-Transfer-Encoding: base64',
      '',
      b64(cuerpo).replace(/.{76}/g, '$&\r\n'),
    ].filter((l) => l !== null).join('\r\n');
    await env.AVISO.send(new EmailMessage(REMITENTE, DESTINO, raw));
  } catch (err) {
    console.error('No se pudo enviar el aviso:', err);
  }
}

// ── Utilidades ────────────────────────────────────────────────────────────────
function json(data, status = 200) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' },
  });
}
async function leerJSON(request) {
  try { return await request.json(); } catch { return null; }
}
function str(v) {
  return typeof v === 'string' ? v : '';
}
function correoValido(e) {
  return e.length <= 254 && /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(e);
}
function nuevoCodigo() {
  const bytes = crypto.getRandomValues(new Uint8Array(18));
  return btoa(String.fromCharCode(...bytes)).replace(/\+/g, '-').replace(/\//g, '_');
}
function codigoValido(c) {
  return /^[A-Za-z0-9_-]{24}$/.test(c);
}
function b64(texto) {
  const bytes = new TextEncoder().encode(texto);
  let s = '';
  for (const b of bytes) s += String.fromCharCode(b);
  return btoa(s);
}
