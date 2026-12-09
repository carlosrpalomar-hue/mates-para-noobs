# Instrucciones para Claude en este proyecto

## Cabeceras de seguridad: actualizarlas al añadir algo a la web

La web tiene una lista blanca de lo que puede cargar (Content-Security-Policy). Está en **dos sitios que deben ser idénticos**:

- `public/_headers`: para los archivos de la web.
- `worker/index.js`, constante `CABECERAS`: para las páginas que sirve el servidor (`/privacidad`, `/baja`, `/aviso-legal` y `/api`).

**Siempre que añadamos algo que cargue contenido de otra web** hay que añadir su dominio a la lista en los dos sitios. Por ejemplo: estadísticas de visitas, un vídeo o reproductor nuevo, un mapa, fuentes externas, un script o un formulario de otro servicio, o imágenes de otro dominio. Si no, ese elemento no funcionará en la web publicada.

**Avisa al usuario** de que lo haces, y **prueba en local** con `npx wrangler dev` que no salen errores de «Content Security Policy» en la consola del navegador.

Cuando cambie lo que la web carga o guarda, revisa también la página de privacidad (`src/pages/Privacidad.jsx`).
