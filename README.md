# Mates para Noobs

Web de [Mates para Noobs](https://youtube.com/@matesparanoobs): vídeos de matemáticas de ESO y Bachillerato, chuletas, fichas en PDF y un test rápido.

Hecha con React + Vite + Tailwind CSS. Se publica en Cloudflare (Workers con archivos estáticos).

## Arrancar en tu ordenador

```bash
npm install      # solo la primera vez
npm run dev      # abre http://localhost:5173
npm run build    # genera la carpeta dist/ para publicar
```

## Cómo añadir un vídeo

Todo está en **`src/data/videos.js`**. Copia una línea de `VIDEO_DATABASE` y cambia sus campos:

```js
{ id: 'ABC123xyz', title: '...', category: 'ecuaciones', categoryLabel: 'Ecuaciones y Sistemas',
  level: '3º/4º ESO', desc: '...', date: '2026-12-01' },
```

- `id`: el código de YouTube (lo que va tras `?v=`).
- `category`: uno de los `id` de `CATEGORIES` (arriba del mismo archivo).
- `date`: fecha de publicación (`AAAA-MM-DD`). Con ella la pestaña **Más recientes** se ordena sola (la fecha no se muestra en la web).

## Cómo añadir una ficha PDF

1. Guarda el PDF en la carpeta **`public/`** (nombre sin espacios ni tildes, p. ej. `ficha_igualacion.pdf`).
2. En el vídeo correspondiente de `videos.js` añade `pdfUrl: '/ficha_igualacion.pdf'`.
3. **`pdfTitle`** (siempre): título claro de la ficha, distinto al del vídeo. **`pdfDesc`** (siempre): de qué va la ficha (no la descripción del vídeo; es la columna "Descripción Ficha PDF" del Excel). Opcionales: `pdfLevel`, `pdfInfo`. Si falta `pdfTitle` se usa el del vídeo sin emojis; si falta `pdfDesc` la ficha sale sin descripción.

La sección **Fichas PDF** se rellena sola con todos los vídeos que tengan `pdfUrl`.

### Varias fichas para un mismo vídeo (otros cursos)

`pdfUrl` es la ficha **principal** (el curso al que va dirigido el vídeo). Si el mismo vídeo sirve para otros cursos, añade `otherPdfs` al vídeo:

```js
otherPdfs: [
  { pdfUrl: '/ecuaciones-03-ecuaciones-segundo-grado-4eso.pdf', pdfLevel: '4º ESO',
    pdfTitle: '...', pdfDesc: '...', pdfInfo: 'Ejercicios + soluciones' },
],
```

- En el reproductor aparece el botón **Otros cursos (N)** con esas fichas.
- En la tarjeta del vídeo el distintivo pasa a "+ N PDF".
- En el buscador de fichas cada una sale como ficha independiente, con su propio curso (`pdfLevel`).
- En el Excel: una fila más con el mismo ID de vídeo justo debajo de la principal.

## Convención de nombres de los PDF

`categoria-NN-slug.pdf`, donde `categoria` es el `id` de `CATEGORIES` (aritmetica, algebra, ecuaciones, inecuaciones, sucesiones, funciones, geometria, matrices, integrales). Para otros cursos del mismo vídeo, añade el curso al final: `...-4eso.pdf`.
Si una ficha no tiene vídeo, añádela a `EXTRA_WORKSHEETS` (mismo archivo).

## Vídeos "Destacados"

La lista `FEATURED_IDS` (en `src/data/videos.js`) decide qué vídeos salen en la pestaña **Destacados**. Pon ahí los ids de los vídeos que quieras resaltar (por ejemplo, los más vistos en YouTube Studio).

## Qué se ve al entrar y qué al buscar

La web enseña solo 6 vídeos destacados (y las últimas fichas). Al buscar, elegir un tema/curso o pulsar **Ver todos**, salen los resultados de 12 en 12 con el botón **Mostrar más**. Así funciona igual con 40 que con 1.000 vídeos.

## Publicación

- Cloudflare usa `wrangler.jsonc`: compila con `npm run build` y publica la carpeta `dist` con `npx wrangler deploy`. Cada subida a `main` se publica sola.
- `index.html` lleva `noindex, nofollow` mientras la web no esté terminada. **Quítalo el día del lanzamiento** para que Google la indexe.
