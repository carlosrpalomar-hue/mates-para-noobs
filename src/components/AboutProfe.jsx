import React from 'react';
import { GraduationCap, CheckCircle2 } from 'lucide-react';

// Sección sobre el profesor Carlos
export default function AboutProfe() {
  return (
    <section id="profe" className="py-24 relative scroll-mt-16">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="bg-gradient-to-br from-slate-900 to-slate-950 border border-slate-800 rounded-3xl p-8 sm:p-12 lg:p-16 relative overflow-hidden">
          
          <div className="grid grid-cols-1 lg:grid-cols-12 gap-12 items-center">
            
            <div className="lg:col-span-7 space-y-6">
              <div className="inline-flex items-center gap-2 px-3 py-1 bg-indigo-500/10 text-indigo-400 rounded-lg text-xs font-bold border border-indigo-500/20">
                <GraduationCap className="w-4 h-4" />
                <span>Enfoque Didáctico</span>
              </div>
              
              <h2 className="text-3xl sm:text-5xl font-black text-white tracking-tight">
                El método de <span className="text-indigo-400">Carlos</span>
              </h2>

              <div className="space-y-4 text-slate-300 text-base sm:text-lg leading-relaxed">
                <p>
                  Las matemáticas no se atragantan por falta de capacidad, sino porque a veces se enseñan con un lenguaje abstracto que desconecta del ejercicio real.
                </p>
                <p>
                  En <strong className="text-white font-bold">Mates para Noobs</strong> voy directo al grano. Explicamos exactamente lo que necesitas para resolver los exámenes de la ESO y Bachillerato en España, indicando la trampa de cada problema y el paso a paso estructurado.
                </p>
                <p className="p-4 bg-slate-950/80 border-l-4 border-indigo-500 rounded-r-xl text-slate-200 italic text-sm sm:text-base font-medium">
                  "Entender la estructura lógica de un problema vale más que memorizar 50 fórmulas de memoria."
                </p>
              </div>

              <div className="grid grid-cols-2 gap-4 pt-4">
                <div className="flex items-center gap-3">
                  <CheckCircle2 className="w-5 h-5 text-indigo-400 shrink-0" />
                  <span className="text-xs sm:text-sm font-semibold text-slate-200">Ejercicios de Examen</span>
                </div>
                <div className="flex items-center gap-3">
                  <CheckCircle2 className="w-5 h-5 text-indigo-400 shrink-0" />
                  <span className="text-xs sm:text-sm font-semibold text-slate-200">Preparación de Selectividad</span>
                </div>
                <div className="flex items-center gap-3">
                  <CheckCircle2 className="w-5 h-5 text-indigo-400 shrink-0" />
                  <span className="text-xs sm:text-sm font-semibold text-slate-200">Respuesta a dudas reales</span>
                </div>
                <div className="flex items-center gap-3">
                  <CheckCircle2 className="w-5 h-5 text-indigo-400 shrink-0" />
                  <span className="text-xs sm:text-sm font-semibold text-slate-200">Explicaciones claras y breves</span>
                </div>
              </div>
            </div>

            <div className="lg:col-span-5 flex justify-center">
              <div className="w-full max-w-sm bg-slate-950 border border-slate-800 rounded-2xl p-6 shadow-2xl">
                <div className="flex items-center gap-4 mb-6">
                  <div className="w-14 h-14 rounded-2xl bg-gradient-to-tr from-indigo-600 to-violet-600 flex items-center justify-center text-white font-black text-2xl shadow-lg">
                    M
                  </div>
                  <div>
                    <h4 className="text-white font-bold text-lg">Carlos - MatesParaNoobs</h4>
                    <p className="text-slate-400 text-xs font-mono">Profesor de ESO y Bachillerato</p>
                  </div>
                </div>

                <div className="p-4 bg-slate-900/90 rounded-xl border border-slate-800 text-center space-y-3">
                  <div className="text-xs font-mono font-bold text-indigo-400 uppercase tracking-wider">Fórmula MatesParaNoobs</div>
                  <div className="text-sm font-bold text-white bg-slate-950 p-3.5 rounded-lg border border-slate-800/80 shadow-inner leading-snug">
                    Entender la base + vigilar los signos = <span className="text-emerald-400">Aprobado asegurado</span>
                  </div>
                  <p className="text-xs text-slate-400 leading-relaxed">
                    Sin rodeos ni rollos teóricos. Ejercicios resueltos paso a paso para salvar tu próximo examen.
                  </p>
                </div>
              </div>
            </div>

          </div>

        </div>
      </div>
    </section>
  );
}
