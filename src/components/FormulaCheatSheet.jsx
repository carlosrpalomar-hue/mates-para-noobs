import React, { useState } from 'react';
import { Calculator, ExternalLink } from 'lucide-react';
import { renderLineWithInlineFormatting } from './MathText.jsx';

// Sección de Chuletas de Fórmulas y Trucos
export default function FormulaCheatSheet() {
  const [activeTopic, setActiveTopic] = useState('aritmetica');

  const formulas = {
    aritmetica: {
      title: "Jerarquía de Operaciones y Fracciones",
      level: "1º/2º ESO · Aritmética",
      summary: "Orden obligatorio para operar números enteros y fracciones sin fallar en los signos.",
      steps: [
        "1º Paréntesis y corchetes (siempre de dentro hacia fuera).",
        "2º Potencias y raíces.",
        "3º Multiplicaciones y divisiones (de izquierda a derecha, aunque vayan seguidas).",
        "4º Sumas y restas (en fracciones, reduce antes a común denominador con el m.c.m.)."
      ],
      examTip: "Un signo menos delante de un paréntesis o de una fracción cambia el signo de TODO lo que lleva detrás."
    },
    ruffini: {
      title: "Regla de Ruffini (Factorizar Polinomios)",
      level: "3º/4º ESO & Bachillerato",
      summary: "Divide un polinomio entre (x - a) de forma rápida sin hacer la división larga.",
      steps: [
        "Escribe solo los coeficientes del polinomio ordenados de mayor a menor grado.",
        "⚠️ Si falta algún término (ej: x³ - 5x + 2), PON UN CERO en el hueco de x².",
        "Baja el primer número directo al resultado.",
        "Multiplica por la raíz 'a' y suma en la columna siguiente."
      ],
      examTip: "Los candidatos a probar como raíz son siempre los divisores del término independiente."
    },
    sarrus: {
      title: "Regla de Sarrus (Determinantes 3x3)",
      level: "2º Bachillerato",
      summary: "Método directo para calcular determinantes de orden 3.",
      steps: [
        "Suma de las 3 diagonales principales: (a₁₁·a₂₂·a₃₃ + a₁₂·a₂₃·a₃₁ + a₁₃·a₂₁·a₃₂)",
        "Resta la suma de las 3 diagonales secundarias: -(a₁₃·a₂₂·a₃₁ + a₁₁·a₂₃·a₃₂ + a₁₂·a₂₁·a₃₃)",
        "⚠️ Atención con los signos menos: si una multiplicación da negativa, con el menos de la fórmula pasa a SER POSITIVA."
      ],
      examTip: "Utiliza paréntesis alrededor de la parte secundaria para no trabarte con los signos."
    },
    alpes: {
      title: "Método ALPES (Integración por partes)",
      level: "2º Bachillerato",
      summary: "Cómo elegir 'u' al aplicar ∫ u dv = u·v - ∫ v du",
      steps: [
        "A: Arcotangente / Arcoseno (prioridad máxima para u)",
        "L: Logaritmos (ln x)",
        "P: Polinomios (x², 3x...)",
        "E: Exponenciales (eˣ)",
        "S: Seno / Coseno (prioridad mínima)"
      ],
      examTip: "La función que esté más arriba en la palabra ALPES es la que debes elegir como 'u'."
    },
    rectas: {
      title: "Ecuaciones de la Recta en el Plano",
      level: "4º ESO / 1º Bachillerato",
      summary: "De la forma vectorial a la general a partir del punto P(x₀,y₀) y vector v=(v₁,v₂).",
      steps: [
        "Vectorial: (x,y) = (x₀,y₀) + k(v₁,v₂)",
        "Paramétricas: \\system{x = x₀ + k·v₁|y = y₀ + k·v₂}",
        "Continua: \\frac{x - x₀}{v₁} = \\frac{y - y₀}{v₂}",
        "General/Implícita: Ax + By + C = 0  (donde el vector director es v = (-B, A))"
      ],
      examTip: "Para hallar la pendiente m teniendo el vector director: m = \\frac{v₂}{v₁}."
    }
  };

  const topicKeys = Object.keys(formulas);
  const current = formulas[activeTopic];

  return (
    <section id="formulas" className="py-20 relative scroll-mt-16">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        
        <div className="text-center mb-12">
          <div className="inline-flex items-center gap-2 px-3 py-1 bg-indigo-500/10 text-indigo-400 rounded-lg text-xs font-bold border border-indigo-500/20 mb-3">
            <Calculator className="w-4 h-4" />
            <span>Resumen de Examen</span>
          </div>
          <h2 className="text-3xl sm:text-4xl font-black text-white">
            Chuleta de Fórmulas y Trucos
          </h2>
          <p className="text-slate-400 text-sm sm:text-base mt-2">
            Lo indispensable para tener fresco antes de entrar a tu prueba.
          </p>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
          
          <div className="lg:col-span-4 space-y-2">
            {topicKeys.map((key) => {
              const item = formulas[key];
              const isActive = activeTopic === key;
              return (
                <button
                  key={key}
                  onClick={() => setActiveTopic(key)}
                  className={`w-full text-left p-4 rounded-2xl border transition-all ${
                    isActive 
                      ? 'bg-indigo-600/20 border-indigo-500 text-white shadow-lg' 
                      : 'bg-slate-900/60 border-slate-800 text-slate-400 hover:border-slate-700 hover:text-slate-200'
                  }`}
                >
                  <div className="text-xs font-mono font-bold text-indigo-400 mb-1">{item.level}</div>
                  <div className="font-bold text-sm sm:text-base">{item.title}</div>
                </button>
              );
            })}
          </div>

          <div className="lg:col-span-8 bg-slate-900/90 border border-slate-800 rounded-3xl p-6 sm:p-8">
            <div className="flex flex-col sm:flex-row sm:items-center justify-between border-b border-slate-800 pb-4 mb-6 gap-4">
              <div>
                <span className="text-xs font-mono text-cyan-400 font-bold bg-cyan-500/10 px-2.5 py-1 rounded border border-cyan-500/20">
                  {current.level}
                </span>
                <div className="flex items-center gap-3 mt-2">
                  <img 
                    src="https://i.postimg.cc/rFRP3pd8/Logo-circular.jpg" 
                    alt="Logo" 
                    className="w-7 h-7 rounded-full border border-indigo-400/50 object-cover shrink-0"
                  />
                  <h3 className="text-xl sm:text-2xl font-black text-white">{current.title}</h3>
                </div>
              </div>
              <button 
                onClick={() => window.print()}
                className="inline-flex items-center justify-center gap-2 px-4 py-2.5 bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-bold rounded-xl transition-all shadow-md shadow-indigo-600/20 shrink-0"
              >
                <ExternalLink className="w-4 h-4" />
                <span>Descargar Chuleta (PDF)</span>
              </button>
            </div>

            <p className="text-slate-300 text-sm font-medium mb-6 bg-slate-950 p-4 rounded-xl border border-slate-800">
              {renderLineWithInlineFormatting(current.summary)}
            </p>

            <h4 className="text-xs font-mono uppercase tracking-wider font-bold text-slate-400 mb-3">
              Pasos clave para la resolución:
            </h4>
            <ul className="space-y-4 mb-6">
              {current.steps.map((step, idx) => (
                <li key={idx} className="flex gap-3 text-xs sm:text-sm text-slate-300 items-start">
                  <span className="w-5 h-5 rounded-full bg-indigo-500/20 text-indigo-400 font-mono text-xs font-bold flex items-center justify-center shrink-0 mt-0.5">
                    {idx + 1}
                  </span>
                  <span className="leading-relaxed mt-1">{renderLineWithInlineFormatting(step)}</span>
                </li>
              ))}
            </ul>

            <div className="p-4 rounded-xl bg-amber-500/10 border border-amber-500/30 text-amber-200 text-xs sm:text-sm">
              <strong className="font-bold text-amber-300 block mb-1">💡 CONSEJO DE EXAMEN:</strong>
              <span>{renderLineWithInlineFormatting(current.examTip)}</span>
            </div>
          </div>

        </div>

      </div>
    </section>
  );
}
