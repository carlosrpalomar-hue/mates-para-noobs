import React from 'react';
import PaginaSimple from './PaginaSimple.jsx';

// /privacidad — Política de privacidad.
// Si cambia lo que se guarda o los servicios que se usan, hay que actualizar este texto y la fecha.
const ACTUALIZADA = '10 de diciembre de 2026';
const CONTACTO = 'hola@matesparanoobs.com';

function Apartado({ titulo, children }) {
  return (
    <section className="mb-8">
      <h2 className="text-lg font-black text-white mb-2">{titulo}</h2>
      <div className="space-y-2 text-sm text-slate-300 leading-relaxed">{children}</div>
    </section>
  );
}

export default function Privacidad() {
  const mail = <a href={`mailto:${CONTACTO}`} className="text-indigo-400 underline">{CONTACTO}</a>;
  return (
    <PaginaSimple>
      <h1 className="text-2xl sm:text-3xl font-black text-white mb-2">Política de privacidad</h1>
      <p className="text-xs text-slate-500 mb-8">Última actualización: {ACTUALIZADA}</p>

      <Apartado titulo="En resumen">
        <ul className="list-disc pl-5 space-y-1">
          <li>Puedes ver los vídeos y descargar las fichas sin darnos ningún dato.</li>
          <li>Solo guardamos datos si usas «Pide tu ficha o vídeo», y el correo es opcional.</li>
          <li>No vendemos ni cedemos tus datos a nadie, ni los usamos para publicidad.</li>
          <li>Puedes darte de baja o borrar todos tus datos cuando quieras, con un clic.</li>
        </ul>
      </Apartado>

      <Apartado titulo="Quién es el responsable">
        <p>Carlos J. Rodríguez, autor de Mates para Noobs (matesparanoobs.com). Contacto: {mail}.</p>
      </Apartado>

      <Apartado titulo="Qué datos guardamos y para qué">
        <p><strong className="text-white">Peticiones de fichas y vídeos.</strong> Cuando usas «Pide tu ficha o vídeo» guardamos si pides una ficha, un vídeo o las dos cosas, el curso, el tema, lo que escribes y, si lo indicas, si eres alumno/a, profesor/a o familia. Lo usamos para saber qué fichas y vídeos preparar.</p>
        <p><strong className="text-white">Tu correo, si lo dejas.</strong> Solo para avisarte de que la ficha o el vídeo que pediste está listo.</p>
        <p><strong className="text-white">Avisos para profesores.</strong> Si eres profesor/a y marcas «avísame de material nuevo», usamos tu correo para enviarte de vez en cuando novedades: fichas nuevas y herramientas para clase.</p>
      </Apartado>

      <Apartado titulo="Por qué podemos hacerlo">
        <p>Porque nos das tu consentimiento al enviar el formulario y marcar las casillas. Puedes retirarlo cuando quieras, sin tener que dar explicaciones.</p>
      </Apartado>

      <Apartado titulo="Menores de 14 años">
        <p>Si tienes menos de 14 años, puedes pedir fichas y vídeos sin dejar tu correo. Para dejarlo necesitas el permiso de tu madre, padre o tutor.</p>
      </Apartado>

      <Apartado titulo="Cuánto tiempo los guardamos">
        <p>El correo de una petición se borra cuando te avisamos de que lo que pediste está listo y, en cualquier caso, se borra automáticamente al cumplir un año.</p>
        <p>Los correos de la lista de avisos para profesores se guardan mientras sigas apuntado/a. Si te das de baja, solo guardamos la constancia de que no quieres recibir más correos, para no volver a escribirte por error.</p>
        <p>El texto de las peticiones, sin correo, puede guardarse para saber qué temas se piden más.</p>
      </Apartado>

      <Apartado titulo="Quién más trata tus datos">
        <p>No cedemos tus datos a nadie. Para que la web funcione usamos estos servicios, que solo los tratan por encargo nuestro:</p>
        <ul className="list-disc pl-5 space-y-1">
          <li><strong className="text-white">Cloudflare</strong>: aloja la web y la base de datos y nos reenvía los avisos por correo. Además, al rellenar «Pide tu ficha o vídeo», su comprobación antispam (Turnstile) analiza datos técnicos de tu conexión, como la dirección IP y el navegador, solo para distinguir personas de robots.</li>
          <li><strong className="text-white">Google (Gmail)</strong>: el buzón donde recibimos los avisos de las peticiones y desde el que respondemos.</li>
          <li><strong className="text-white">Google (YouTube)</strong>: las miniaturas y los vídeos se cargan desde los servidores de YouTube, que por eso reciben datos técnicos de tu conexión, como la dirección IP.</li>
        </ul>
        <p>Algunos de estos servicios pueden tratar datos fuera de la Unión Europea, con las garantías que exige la ley (como el Marco de Privacidad de Datos UE-EE. UU. o cláusulas contractuales tipo).</p>
      </Apartado>

      <Apartado titulo="Tus derechos">
        <p>Puedes pedir ver, corregir o borrar tus datos, oponerte a su uso, limitarlo o llevártelos. Hay dos formas:</p>
        <ul className="list-disc pl-5 space-y-1">
          <li>Con el enlace de baja que va al final de cada correo, donde también puedes borrar todos tus datos con un clic.</li>
          <li>Escribiendo a {mail} desde el correo que nos diste.</li>
        </ul>
        <p>Te contestaremos en menos de un mes. Si crees que no hemos atendido bien tu petición, puedes reclamar ante la Agencia Española de Protección de Datos (<a href="https://www.aepd.es" target="_blank" rel="noreferrer" className="text-indigo-400 underline">aepd.es</a>).</p>
      </Apartado>

      <Apartado titulo="Cookies">
        <p>Esta web no usa cookies propias de publicidad ni de seguimiento. Los vídeos se muestran con el modo de privacidad mejorada de YouTube; al reproducir uno, YouTube puede guardar datos en tu navegador según su propia política. La comprobación antispam de Cloudflare solo se carga al rellenar «Pide tu ficha o vídeo» y sirve únicamente para distinguir personas de robots.</p>
      </Apartado>
    </PaginaSimple>
  );
}
