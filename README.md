# Mates para Noobs

Web de [Mates para Noobs](https://youtube.com/@matesparanoobs): vídeos de matemáticas de ESO y Bachillerato, chuletas, fichas en PDF y un test rápido.

Hecha con React + Vite + Tailwind CSS. Se despliega en Netlify.

## Arrancar en tu ordenador

```bash
npm install      # solo la primera vez
npm run dev      # abre http://localhost:5173
npm run build    # genera la carpeta dist/ para publicar
```

## Cómo añadir un vídeo

Todo está en **`src/data/videos.js`**. Copia una línea de `VIDEO_DATABASE` y cambia sus campos:

```js
{ id: 'ABC123xyz', title: '...', category: 'algebra', categoryLabel: 'Ecuaciones y Sistemas',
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
Si una ficha no tiene vídeo, añádela a `EXTRA_WORKSHEETS` (mismo archivo).

## Vídeos "Destacados"

La lista `FEATURED_IDS` (en `src/data/videos.js`) decide qué vídeos salen en la pestaña **Destacados**. Pon ahí los ids de los vídeos que quieras resaltar (por ejemplo, los más vistos en YouTube Studio).

## Qué se ve al entrar y qué al buscar

La web enseña solo 6 vídeos destacados (y las últimas fichas). Al buscar, elegir un tema/curso o pulsar **Ver todos**, salen los resultados de 12 en 12 con el botón **Mostrar más**. Así funciona igual con 40 que con 1.000 vídeos.

## Publicación

- Netlify usa `netlify.toml`: comando `npm run build`, carpeta `dist`.
- `index.html` lleva `noindex, nofollow` mientras la web no esté terminada. **Quítalo el día del lanzamiento** para que Google la indexe.
