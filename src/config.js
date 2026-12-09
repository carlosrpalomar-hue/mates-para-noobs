// Ajustes de la web que pueden cambiar.

// Clave PÚBLICA del antispam de Cloudflare (Turnstile → tu widget → "Site Key").
// No es secreta: va en la página. La clave secreta va solo en el panel de Cloudflare.
const TURNSTILE_SITEKEY_REAL = '0x4AAAAAAGny0pMQD6lGPlnQ';

// En local se usa la clave de pruebas oficial de Cloudflare, que siempre deja pasar.
export const TURNSTILE_SITEKEY = import.meta.env.DEV ? '1x00000000000000000000AA' : TURNSTILE_SITEKEY_REAL;
