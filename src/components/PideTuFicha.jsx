import React, { useEffect, useRef, useState } from 'react';
import { MessageSquarePlus, Send, CheckCircle2, ChevronDown, ClipboardList, PenTool, Bell, Loader2, FileText, PlayCircle, Layers } from 'lucide-react';
import { CATEGORIES } from '../data/videos.js';
import { COURSES } from '../utils/search.js';
import { TURNSTILE_SITEKEY } from '../config.js';

const PERFILES = ['Alumno/a', 'Profesor/a', 'Familia'];
// Qué se pide. El valor viaja tal cual al servidor (worker/index.js, TIPOS).
const TIPOS = [
  { v: 'Ficha', icon: FileText },
  { v: 'Vídeo', icon: PlayCircle },
  { v: 'Las dos', icon: Layers },
];
const MAX = 500;
const MIN_TEXTO = 10;
const TURNSTILE_JS = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit';

// Carga el script del antispam de Cloudflare una sola vez, y solo cuando hace falta.
let turnstileCargando = null;
function cargarTurnstile() {
  if (window.turnstile) return Promise.resolve(window.turnstile);
  if (!turnstileCargando) {
    turnstileCargando = new Promise((resolve, reject) => {
      const s = document.createElement('script');
      s.src = TURNSTILE_JS;
      s.async = true;
      s.onload = () => resolve(window.turnstile);
      s.onerror = () => { turnstileCargando = null; reject(new Error('turnstile')); };
      document.head.appendChild(s);
    });
  }
  return turnstileCargando;
}

// "Pide tu ficha o vídeo": cualquiera puede pedir una ficha o un vídeo de un tema concreto.
// Se envía a /api/pedir (worker/index.js), que la guarda en la base de datos y avisa por correo.
export default function PideTuFicha() {
  const [tipo, setTipo] = useState('Ficha');
  const [perfil, setPerfil] = useState('');
  const [curso, setCurso] = useState('');
  const [tema, setTema] = useState('');
  const [texto, setTexto] = useState('');
  const [email, setEmail] = useState('');
  const [permiso, setPermiso] = useState(false);
  const [novedades, setNovedades] = useState(false); // solo profesores: lista de avisos de material nuevo
  const [enviado, setEnviado] = useState(false);
  const [enviando, setEnviando] = useState(false);
  const [error, setError] = useState('');
  const [token, setToken] = useState('');           // comprobante del antispam
  const [antispam, setAntispam] = useState(false);  // se activa al empezar a rellenar
  const cajaRef = useRef(null);
  const trampaRef = useRef(null);
  const widgetRef = useRef(null);
  const widgetId = useRef(null);

  const esProfe = perfil === 'Profesor/a';
  const conEmail = email.trim() !== '';
  const quiereNovedades = esProfe && novedades;
  const conAntispam = Boolean(TURNSTILE_SITEKEY);
  // Lo que falta para poder enviar. El botón está siempre activo: al pulsarlo, si falta algo,
  // se muestra esta lista (y se va actualizando sola mientras se completa).
  const faltan = [
    !curso && 'Elige el curso.',
    !tema && 'Elige el tema.',
    texto.trim().length < MIN_TEXTO && `Cuéntame un poco más qué necesitas (al menos ${MIN_TEXTO} letras).`,
    conEmail && !permiso && 'Marca la casilla de permiso para que pueda usar tu correo.',
    quiereNovedades && !conEmail && 'Escribe tu correo para recibir los avisos de material nuevo.',
    conAntispam && !token && 'Espera a que el recuadro de Cloudflare dé el visto bueno (o púlsalo si te lo pide).',
  ].filter(Boolean);
  const valido = faltan.length === 0;
  const [intentado, setIntentado] = useState(false);

  // El antispam no se carga al entrar en la web, sino cuando alguien empieza a rellenar el formulario.
  useEffect(() => {
    if (!antispam || !conAntispam || enviado || widgetId.current !== null) return;
    let cancelado = false;
    cargarTurnstile().then((ts) => {
      if (cancelado || !widgetRef.current) return;
      widgetId.current = ts.render(widgetRef.current, {
        sitekey: TURNSTILE_SITEKEY,
        theme: 'dark',
        language: 'es',
        size: 'flexible',
        callback: (t) => setToken(t),
        'expired-callback': () => setToken(''),
        'error-callback': () => setToken(''),
      });
    }).catch(() => setError('No se ha podido cargar la comprobación antispam. Recarga la página.'));
    return () => { cancelado = true; };
  }, [antispam, conAntispam, enviado]);

  const quitarWidget = () => {
    if (widgetId.current !== null && window.turnstile) window.turnstile.remove(widgetId.current);
    widgetId.current = null;
    setToken('');
  };

  const enviar = async (e) => {
    e.preventDefault();
    if (enviando) return;
    if (!valido) { setIntentado(true); return; }
    setEnviando(true);
    setError('');
    try {
      const r = await fetch('/api/pedir', {
        method: 'POST',
        headers: { 'content-type': 'application/json' },
        body: JSON.stringify({
          tipo, perfil, curso, tema, texto, email: email.trim(), permiso, novedades: quiereNovedades,
          turnstile: token, web: trampaRef.current?.value || '',
        }),
      });
      const res = await r.json().catch(() => ({}));
      if (!r.ok || !res.ok) throw new Error(res.error || 'No se ha podido enviar. Prueba otra vez en un rato.');
      quitarWidget();
      setEnviado(true);
      // El formulario encoge al enviarlo: se lleva la vista al mensaje de confirmación.
      requestAnimationFrame(() => cajaRef.current?.scrollIntoView({ behavior: 'smooth', block: 'start' }));
    } catch (err) {
      setError(err.message === 'Failed to fetch' ? 'Sin conexión. Revisa internet y prueba otra vez.' : err.message);
      // El comprobante del antispam solo vale una vez: se pide uno nuevo.
      if (widgetId.current !== null && window.turnstile) window.turnstile.reset(widgetId.current);
      setToken('');
    } finally {
      setEnviando(false);
    }
  };

  const otraPeticion = () => {
    setTipo('Ficha'); setPerfil(''); setCurso(''); setTema(''); setTexto(''); setEmail(''); setPermiso(false); setNovedades(false);
    setError('');
    setIntentado(false);
    setEnviado(false);
  };

  const campo = 'w-full bg-slate-950 border border-slate-800 rounded-xl py-2.5 px-4 text-sm text-white placeholder-slate-500 focus:outline-none focus:border-indigo-500 transition-colors';
  const etiqueta = 'block text-xs font-bold text-slate-300 mb-1.5';

  return (
    <section id="pide" className="py-20 relative scroll-mt-16">
      <div className="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8">

        <div className="text-center mb-10">
          <div className="inline-flex items-center gap-2 px-3 py-1 bg-indigo-500/10 text-indigo-400 rounded-lg text-xs font-bold border border-indigo-500/20 mb-3">
            <MessageSquarePlus className="w-4 h-4" />
            <span>Material a la carta</span>
          </div>
          <h2 className="text-3xl sm:text-4xl font-black text-white tracking-tight">
            ¿No encuentras tu ficha o tu vídeo? Pídemelo
          </h2>
          <p className="text-slate-400 text-sm sm:text-base mt-2 max-w-2xl mx-auto">
            Dime qué tema necesitas y para qué curso: una ficha para practicar o un vídeo nuevo para el canal. Lo más pedido es lo primero que preparo.
          </p>
        </div>

        <div className="max-w-3xl mx-auto space-y-4">

          {/* Cómo funciona: una franja corta y destacada */}
          <ol className="grid grid-cols-1 sm:grid-cols-3 gap-2 p-2 rounded-2xl bg-indigo-600/15 border border-indigo-500/40">
            {[
              { icon: ClipboardList, t: 'Me pides ficha o vídeo' },
              { icon: PenTool, t: 'Lo preparo' },
              { icon: Bell, t: 'Te aviso si dejas correo' },
            ].map(({ icon: Icon, t }, i) => (
              <li key={t} className="flex items-center gap-2.5 px-3 py-2 rounded-xl bg-slate-950/40">
                <span className="w-6 h-6 rounded-full bg-indigo-500 text-white text-xs font-black flex items-center justify-center shrink-0">
                  {i + 1}
                </span>
                <Icon className="w-4 h-4 text-indigo-300 shrink-0" />
                <span className="text-sm font-bold text-white">{t}</span>
              </li>
            ))}
          </ol>

          {/* Formulario */}
          <div ref={cajaRef} className="bg-slate-900/90 border border-slate-800 rounded-3xl p-5 sm:p-8 scroll-mt-24">
            {enviado ? (
              <div className="text-center py-10">
                <CheckCircle2 className="w-12 h-12 text-emerald-400 mx-auto mb-3" />
                <h3 className="text-xl font-black text-white mb-1">¡Petición recibida!</h3>
                <p className="text-slate-400 text-sm mb-6">
                  Gracias. {conEmail
                    ? `Te escribiré cuando ${{ Ficha: 'la ficha esté lista', 'Vídeo': 'el vídeo esté listo', 'Las dos': 'la ficha y el vídeo estén listos' }[tipo]}.`
                    : 'Échale un ojo a la web y al canal de vez en cuando.'}
                  {quiereNovedades && ' Y te avisaré del material nuevo para profes.'}
                </p>
                <button
                  type="button"
                  onClick={otraPeticion}
                  className="text-sm font-bold text-indigo-400 hover:text-indigo-300"
                >
                  Pedir otra cosa
                </button>
              </div>
            ) : (
              <form
                onSubmit={enviar}
                onFocusCapture={() => setAntispam(true)}
                onPointerDownCapture={() => setAntispam(true)}
                className="space-y-5"
                noValidate
              >
                <fieldset>
                  <legend className={etiqueta}>¿Qué quieres que prepare?</legend>
                  <div className="grid grid-cols-3 gap-2">
                    {TIPOS.map(({ v, icon: Icon }) => (
                      <button
                        key={v}
                        type="button"
                        aria-pressed={tipo === v}
                        onClick={() => setTipo(v)}
                        className={`inline-flex items-center justify-center gap-1.5 sm:gap-2 px-2 sm:px-3 py-2.5 rounded-xl text-xs sm:text-sm font-bold whitespace-nowrap transition-all ${
                          tipo === v
                            ? 'bg-indigo-600 text-white'
                            : 'bg-slate-950 text-slate-400 hover:text-slate-200 border border-slate-800'
                        }`}
                      >
                        <Icon className="w-4 h-4 shrink-0" />
                        {v}
                      </button>
                    ))}
                  </div>
                </fieldset>

                <fieldset>
                  <legend className={etiqueta}>Soy… <span className="font-normal text-slate-500">(opcional)</span></legend>
                  <div className="flex flex-wrap gap-2">
                    {PERFILES.map((p) => (
                      <button
                        key={p}
                        type="button"
                        aria-pressed={perfil === p}
                        onClick={() => setPerfil(perfil === p ? '' : p)}
                        className={`px-3.5 py-2 rounded-xl text-xs font-bold transition-all ${
                          perfil === p
                            ? 'bg-indigo-600 text-white'
                            : 'bg-slate-950 text-slate-400 hover:text-slate-200 border border-slate-800'
                        }`}
                      >
                        {p}
                      </button>
                    ))}
                  </div>
                </fieldset>

                <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                  <div>
                    <label htmlFor="pide-curso" className={etiqueta}>Curso</label>
                    <div className="relative">
                      <select id="pide-curso" value={curso} onChange={(e) => setCurso(e.target.value)} className={`${campo} appearance-none pr-10 cursor-pointer`} required>
                        <option value="">Elige un curso</option>
                        {COURSES.map((c) => <option key={c} value={c}>{c}</option>)}
                      </select>
                      <ChevronDown className="w-4 h-4 absolute right-3.5 top-1/2 -translate-y-1/2 text-slate-400 pointer-events-none" />
                    </div>
                  </div>
                  <div>
                    <label htmlFor="pide-tema" className={etiqueta}>Tema</label>
                    <div className="relative">
                      <select id="pide-tema" value={tema} onChange={(e) => setTema(e.target.value)} className={`${campo} appearance-none pr-10 cursor-pointer`} required>
                        <option value="">Elige un tema</option>
                        {CATEGORIES.map((c) => <option key={c.id} value={c.id}>{c.label}</option>)}
                        <option value="otro">Otro tema</option>
                      </select>
                      <ChevronDown className="w-4 h-4 absolute right-3.5 top-1/2 -translate-y-1/2 text-slate-400 pointer-events-none" />
                    </div>
                  </div>
                </div>

                <div>
                  <label htmlFor="pide-texto" className={etiqueta}>¿Qué necesitas?</label>
                  <textarea
                    id="pide-texto"
                    rows={4}
                    maxLength={MAX}
                    value={texto}
                    onChange={(e) => setTexto(e.target.value)}
                    placeholder="Ej.: problemas de móviles con ecuaciones, que vengan resueltos paso a paso."
                    className={`${campo} resize-y`}
                    required
                  />
                  <div className="flex justify-between gap-3 text-[11px] text-slate-500 mt-1">
                    <span>
                      {texto.trim().length < MIN_TEXTO
                        ? `Cuéntame qué necesitas, al menos ${MIN_TEXTO} letras.`
                        : '¡Perfecto!'}
                    </span>
                    <span>{texto.length}/{MAX}</span>
                  </div>
                </div>

                <div>
                  <label htmlFor="pide-email" className={etiqueta}>
                    Tu correo{' '}
                    <span className="font-normal text-slate-500">
                      {quiereNovedades ? '(necesario para los avisos)' : '(opcional, solo para avisarte)'}
                    </span>
                  </label>
                  <input
                    id="pide-email"
                    type="email"
                    value={email}
                    onChange={(e) => setEmail(e.target.value)}
                    placeholder="tucorreo@ejemplo.com"
                    className={campo}
                    autoComplete="email"
                  />
                  {conEmail && (
                    <label className="flex items-start gap-2.5 mt-3 text-xs text-slate-300 leading-relaxed cursor-pointer">
                      <input
                        type="checkbox"
                        checked={permiso}
                        onChange={(e) => setPermiso(e.target.checked)}
                        className="mt-0.5 w-4 h-4 accent-indigo-500 shrink-0"
                      />
                      <span>
                        {esProfe
                          ? <>Acepto que se use mi correo para avisarme cuando esté listo lo que pido{quiereNovedades ? ' y de material nuevo para profesores' : ''}.</>
                          : <>Tengo 14 años o más (o mi madre, padre o tutor me da permiso) y acepto que se use mi correo solo para avisarme cuando esté listo lo que pido.</>}
                        {' '}<a href="/privacidad" target="_blank" rel="noreferrer" className="text-indigo-400 underline">Política de privacidad</a>.
                      </span>
                    </label>
                  )}
                </div>

                {/* Lista de avisos para profesores (solo si marca "Profesor/a") */}
                {esProfe && (
                  <label className="flex items-start gap-3 p-4 rounded-2xl bg-indigo-600/15 border border-indigo-500/40 cursor-pointer">
                    <input
                      type="checkbox"
                      checked={novedades}
                      onChange={(e) => setNovedades(e.target.checked)}
                      className="mt-0.5 w-4 h-4 accent-indigo-500 shrink-0"
                    />
                    <span className="text-xs sm:text-sm leading-relaxed">
                      <span className="font-bold text-white">Soy profe: avísame de material nuevo.</span>{' '}
                      <span className="text-slate-300">
                        Fichas nuevas y herramientas para clase, como el futuro generador de exámenes.
                        Sin spam y puedes darte de baja cuando quieras.
                      </span>
                      {novedades && !conEmail && (
                        <span className="block mt-1.5 text-amber-300 font-semibold">Escribe tu correo arriba para recibir los avisos.</span>
                      )}
                    </span>
                  </label>
                )}

                {/* Campo trampa para robots: las personas no lo ven */}
                <input ref={trampaRef} type="text" name="web" tabIndex={-1} autoComplete="off" className="hidden" aria-hidden="true" />

                {/* Antispam de Cloudflare: aparece al empezar a rellenar y casi siempre se resuelve solo */}
                {conAntispam && <div ref={widgetRef} className="min-h-[65px]" />}

                {error && (
                  <p role="alert" className="text-sm font-semibold text-red-300 bg-red-500/10 border border-red-500/30 rounded-xl px-4 py-3">
                    {error}
                  </p>
                )}

                {intentado && faltan.length > 0 && (
                  <div role="alert" className="text-sm text-amber-200 bg-amber-500/10 border border-amber-500/40 rounded-xl px-4 py-3">
                    <p className="font-bold mb-1">Antes de enviar, falta:</p>
                    <ul className="list-disc pl-5 space-y-0.5">
                      {faltan.map((f) => <li key={f}>{f}</li>)}
                    </ul>
                  </div>
                )}

                <button
                  type="submit"
                  disabled={enviando}
                  className="w-full sm:w-auto inline-flex items-center justify-center gap-2 px-6 py-3 rounded-xl text-sm font-bold text-white bg-indigo-600 hover:bg-indigo-500 disabled:bg-slate-800 disabled:text-slate-500 disabled:cursor-not-allowed transition-colors"
                >
                  {enviando ? <Loader2 className="w-4 h-4 animate-spin" /> : <Send className="w-4 h-4" />}
                  {enviando ? 'Enviando…' : 'Enviar petición'}
                </button>
              </form>
            )}
          </div>
        </div>
      </div>
    </section>
  );
}
