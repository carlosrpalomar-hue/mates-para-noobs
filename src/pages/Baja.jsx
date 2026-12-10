import React, { useState } from 'react';
import { BellOff, Trash2, CheckCircle2, AlertTriangle, Loader2 } from 'lucide-react';
import PaginaSimple from './PaginaSimple.jsx';

// /baja?c=<código>: dejar de recibir avisos y, si se quiere, borrar todos los datos.
// La baja necesita pulsar el botón (no se hace sola al abrir el enlace), porque algunos
// programas de correo abren los enlaces por su cuenta para revisarlos.
export default function Baja() {
  const codigo = new URLSearchParams(window.location.search).get('c') || '';
  const [estado, setEstado] = useState(codigo ? 'inicio' : 'sin-codigo');
  // inicio → de-baja → borrado   (o error)
  const [cargando, setCargando] = useState('');
  const [error, setError] = useState('');
  const [confirmar, setConfirmar] = useState(false);

  const llamar = async (accion) => {
    setCargando(accion);
    setError('');
    try {
      const r = await fetch(`/api/${accion}`, {
        method: 'POST',
        headers: { 'content-type': 'application/json' },
        body: JSON.stringify({ codigo }),
      });
      const res = await r.json().catch(() => ({}));
      if (!r.ok || !res.ok) throw new Error(res.error || 'Algo ha fallado. Prueba otra vez en un rato.');
      setEstado(accion === 'baja' ? 'de-baja' : 'borrado');
    } catch (err) {
      setError(err.message === 'Failed to fetch' ? 'Sin conexión. Revisa internet y prueba otra vez.' : err.message);
    } finally {
      setCargando('');
    }
  };

  const caja = 'bg-slate-900/90 border border-slate-800 rounded-3xl p-6 sm:p-8 text-center';
  const boton = 'inline-flex items-center justify-center gap-2 px-5 py-3 rounded-xl text-sm font-bold transition-colors disabled:opacity-60';

  return (
    <PaginaSimple>
      <h1 className="text-2xl sm:text-3xl font-black text-white mb-6 text-center">Darse de baja de los avisos</h1>

      {estado === 'sin-codigo' && (
        <div className={caja}>
          <AlertTriangle className="w-10 h-10 text-amber-400 mx-auto mb-3" />
          <p className="text-slate-300 text-sm">
            Este enlace no está completo. Usa el enlace que aparece al final de nuestros correos o escríbenos a{' '}
            <a href="mailto:hola@matesparanoobs.com" className="text-indigo-400 underline">hola@matesparanoobs.com</a>.
          </p>
        </div>
      )}

      {estado === 'inicio' && (
        <div className={caja}>
          <BellOff className="w-10 h-10 text-indigo-400 mx-auto mb-3" />
          <p className="text-slate-300 text-sm mb-6">¿Quieres dejar de recibir nuestros avisos por correo?</p>
          <button type="button" onClick={() => llamar('baja')} disabled={!!cargando}
            className={`${boton} text-white bg-indigo-600 hover:bg-indigo-500`}>
            {cargando === 'baja' ? <Loader2 className="w-4 h-4 animate-spin" /> : <BellOff className="w-4 h-4" />}
            Darme de baja
          </button>
        </div>
      )}

      {estado === 'de-baja' && (
        <div className={caja}>
          <CheckCircle2 className="w-10 h-10 text-emerald-400 mx-auto mb-3" />
          <p className="text-white font-bold mb-1">Listo, ya no recibirás más avisos.</p>
          <p className="text-slate-400 text-sm mb-8">Si cambias de idea, puedes volver a apuntarte desde «Pide tu ficha o vídeo».</p>

          <div className="border-t border-slate-800 pt-6">
            <p className="text-slate-400 text-sm mb-4">
              También puedes borrar todo lo que tenemos tuyo: tu correo y tus peticiones.
            </p>
            {!confirmar ? (
              <button type="button" onClick={() => setConfirmar(true)}
                className={`${boton} text-red-300 bg-red-500/10 border border-red-500/30 hover:bg-red-500/20`}>
                <Trash2 className="w-4 h-4" />
                Borrar todos mis datos
              </button>
            ) : (
              <div className="flex flex-col sm:flex-row items-center justify-center gap-3">
                <span className="text-sm text-slate-300">¿Seguro? No se puede deshacer.</span>
                <button type="button" onClick={() => llamar('borrar')} disabled={!!cargando}
                  className={`${boton} text-white bg-red-600 hover:bg-red-500`}>
                  {cargando === 'borrar' ? <Loader2 className="w-4 h-4 animate-spin" /> : <Trash2 className="w-4 h-4" />}
                  Sí, borrar todo
                </button>
                <button type="button" onClick={() => setConfirmar(false)} className="text-sm font-bold text-slate-400 hover:text-white">
                  Cancelar
                </button>
              </div>
            )}
          </div>
        </div>
      )}

      {estado === 'borrado' && (
        <div className={caja}>
          <CheckCircle2 className="w-10 h-10 text-emerald-400 mx-auto mb-3" />
          <p className="text-white font-bold mb-1">Hemos borrado todos tus datos.</p>
          <p className="text-slate-400 text-sm">Tu correo y tus peticiones ya no están en nuestra base de datos.</p>
        </div>
      )}

      {error && (
        <p role="alert" className="mt-4 text-sm font-semibold text-red-300 bg-red-500/10 border border-red-500/30 rounded-xl px-4 py-3 text-center">
          {error}
        </p>
      )}
    </PaginaSimple>
  );
}
