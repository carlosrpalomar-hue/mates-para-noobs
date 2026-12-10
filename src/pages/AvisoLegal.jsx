import React from 'react';
import PaginaSimple from './PaginaSimple.jsx';

// /aviso-legal — Titular de la web y licencia de los contenidos (Creative Commons BY-NC-SA 4.0).
// Si algún día hay actividad económica (anuncios, algo de pago…), la LSSI obliga a añadir
// NIF y domicilio del titular.
const ACTUALIZADO = '9 de diciembre de 2026';
const CONTACTO = 'hola@matesparanoobs.com';
const LICENCIA_URL = 'https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es';

function Apartado({ titulo, children }) {
  return (
    <section className="mb-8">
      <h2 className="text-lg font-black text-white mb-2">{titulo}</h2>
      <div className="space-y-2 text-sm text-slate-300 leading-relaxed">{children}</div>
    </section>
  );
}

export default function AvisoLegal() {
  const mail = <a href={`mailto:${CONTACTO}`} className="text-indigo-400 underline">{CONTACTO}</a>;
  const enlaceLicencia = (
    <a href={LICENCIA_URL} target="_blank" rel="noreferrer license" className="text-indigo-400 underline">
      Creative Commons Reconocimiento-NoComercial-CompartirIgual 4.0 (CC BY-NC-SA 4.0)
    </a>
  );
  return (
    <PaginaSimple>
      <h1 className="text-2xl sm:text-3xl font-black text-white mb-2">Aviso legal</h1>
      <p className="text-xs text-slate-500 mb-8">Última actualización: {ACTUALIZADO}</p>

      <Apartado titulo="Quién está detrás">
        <p>Mates para Noobs (matesparanoobs.com) es un proyecto educativo personal y gratuito de Carlos J. Rodríguez, profesor de Matemáticas. Contacto: {mail}.</p>
      </Apartado>

      <Apartado titulo="Qué es esta web">
        <p>Vídeos explicativos y fichas de ejercicios resueltos de Matemáticas para ESO y Bachillerato, de acceso libre y sin necesidad de registrarse.</p>
      </Apartado>

      <Apartado titulo="Puedes usar las fichas en clase (licencia Creative Commons)">
        <p>Las fichas en PDF y los textos de esta web se publican bajo la licencia {enlaceLicencia}. Eso significa que puedes copiarlas, repartirlas a tus alumnos, subirlas a tu aula virtual o a Classroom y adaptarlas a tu clase, siempre que:</p>
        <ul className="list-disc pl-5 space-y-1">
          <li><strong className="text-white">Cites la fuente:</strong> «Mates para Noobs (matesparanoobs.com)».</li>
          <li><strong className="text-white">No las uses con fines comerciales:</strong> no se pueden vender ni incluir en un producto o servicio de pago sin permiso.</li>
          <li><strong className="text-white">Compartas tus adaptaciones con la misma licencia.</strong></li>
        </ul>
        <p>La licencia no incluye el nombre y el logotipo de Mates para Noobs, el diseño ni el código de la web. Los vídeos están alojados en YouTube y siguen sus propias condiciones.</p>
        <p>¿Quieres usar algo de otra forma? Escríbenos a {mail}.</p>
      </Apartado>

      <Apartado titulo="Responsabilidad">
        <p>Los contenidos tienen finalidad educativa. Los revisamos con cuidado, pero pueden contener errores: si encuentras alguno, avísanos y lo corregimos. La web se ofrece tal cual y puede dejar de estar disponible temporalmente por mantenimiento o por fallos de los servicios en los que se apoya.</p>
        <p>Esta web enlaza a páginas de terceros (YouTube, Google Classroom, redes sociales) que tienen sus propias condiciones y políticas, de las que no somos responsables.</p>
      </Apartado>

      <Apartado titulo="Tus datos">
        <p>Cómo tratamos los datos que nos das en «Pide tu ficha o vídeo» se explica en la <a href="/privacidad" className="text-indigo-400 underline">política de privacidad</a>.</p>
      </Apartado>

      <Apartado titulo="Legislación">
        <p>Este aviso se rige por la legislación española.</p>
      </Apartado>
    </PaginaSimple>
  );
}
