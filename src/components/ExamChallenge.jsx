import React, { useState } from 'react';
import { Award, Sparkles } from 'lucide-react';

// Test interactivo de autoevaluación
export default function ExamChallenge() {
  const [currentQuestion, setCurrentQuestion] = useState(0);
  const [selectedOption, setSelectedOption] = useState(null);
  const [score, setScore] = useState(0);
  const [showResult, setShowResult] = useState(false);

  const quiz = [
    {
      question: "¿Qué ocurre si al factorizar por Ruffini te falta un término del polinomio (ej: x³ - 4x + 1)?",
      options: [
        "No pasa nada, se ponen los números tal cual",
        "Debes poner un CERO en el lugar del término ausente (0x²)",
        "Tienes que multiplicar todo el polinomio por 2",
        "Ruffini no se puede usar si faltan términos"
      ],
      correct: 1,
      explanation: "¡Exacto! Siempre hay que colocar un cero en la columna del grado que falta para mantener el orden correcto de las potencias."
    },
    {
      question: "En un sistema de ecuaciones con fracciones, ¿cuál es el primer paso recomendable?",
      options: [
        "Despejar directamente la x con las fracciones",
        "Calcular el mcm de los denominadores para eliminarlos",
        "Sumar todos los numeradores",
        "Pasar todo a decimales"
      ],
      correct: 1,
      explanation: "¡Correcto! Hallar el mcm de los denominadores y multiplicar elimina las fracciones limpiamente para trabajar con enteros."
    },
    {
      question: "En la Regla ALPES para integrales por partes, ¿qué significa la 'L'?",
      options: [
        "Límites",
        "Logaritmos (ln x)",
        "Lineales",
        "Lógica"
      ],
      correct: 1,
      explanation: "¡Eso es! La 'L' corresponde a las funciones Logarítmicas. Si hay un logaritmo, casi siempre se elige como 'u'."
    }
  ];

  const handleSelect = (idx) => {
    if (selectedOption !== null) return;
    setSelectedOption(idx);
    if (idx === quiz[currentQuestion].correct) {
      setScore(score + 1);
    }
  };

  const handleNext = () => {
    if (currentQuestion + 1 < quiz.length) {
      setCurrentQuestion(currentQuestion + 1);
      setSelectedOption(null);
    } else {
      setShowResult(true);
    }
  };

  const resetQuiz = () => {
    setCurrentQuestion(0);
    setSelectedOption(null);
    setScore(0);
    setShowResult(false);
  };

  return (
    <section id="test" className="py-16 bg-slate-900/30 border-y border-slate-800/80 scroll-mt-16">
      <div className="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8">
        
        <div className="bg-slate-950 border border-slate-800 rounded-3xl p-6 sm:p-10 shadow-2xl">
          <div className="flex items-center justify-between mb-6">
            <div className="flex items-center gap-2">
              <Award className="w-5 h-5 text-indigo-400" />
              <span className="text-xs font-mono font-bold text-indigo-400 uppercase tracking-wider">
                Desafío de Examen Rápido
              </span>
            </div>
            {!showResult && (
              <span className="text-xs font-mono text-slate-400">
                Pregunta {currentQuestion + 1} de {quiz.length}
              </span>
            )}
          </div>

          {!showResult ? (
            <div>
              <h3 className="text-lg sm:text-xl font-bold text-white mb-6">
                {quiz[currentQuestion].question}
              </h3>

              <div className="space-y-3 mb-6">
                {quiz[currentQuestion].options.map((opt, idx) => {
                  let btnStyle = "bg-slate-900 border-slate-800 text-slate-300 hover:border-slate-700";
                  if (selectedOption !== null) {
                    if (idx === quiz[currentQuestion].correct) {
                      btnStyle = "bg-emerald-500/20 border-emerald-500 text-emerald-300 font-bold";
                    } else if (idx === selectedOption) {
                      btnStyle = "bg-red-500/20 border-red-500 text-red-300 font-bold";
                    }
                  }

                  return (
                    <button
                      key={idx}
                      onClick={() => handleSelect(idx)}
                      disabled={selectedOption !== null}
                      className={`w-full text-left p-4 rounded-xl border text-xs sm:text-sm transition-all ${btnStyle}`}
                    >
                      {opt}
                    </button>
                  );
                })}
              </div>

              {selectedOption !== null && (
                <div className="p-4 rounded-xl bg-slate-900 border border-slate-800 mb-6 text-xs sm:text-sm text-slate-300">
                  <p className="font-medium">{quiz[currentQuestion].explanation}</p>
                </div>
              )}

              {selectedOption !== null && (
                <div className="flex justify-end">
                  <button
                    onClick={handleNext}
                    className="px-6 py-2.5 bg-indigo-600 hover:bg-indigo-500 text-white rounded-xl text-xs font-bold transition-colors"
                  >
                    {currentQuestion + 1 < quiz.length ? "Siguiente Pregunta" : "Ver Resultado"}
                  </button>
                </div>
              )}
            </div>
          ) : (
            <div className="text-center py-6">
              <div className="w-16 h-16 rounded-full bg-indigo-600/20 border border-indigo-500 flex items-center justify-center text-indigo-400 mx-auto mb-4">
                <Sparkles className="w-8 h-8" />
              </div>
              <h3 className="text-2xl font-black text-white mb-2">
                ¡Has completado el desafío!
              </h3>
              <p className="text-slate-400 text-sm mb-6">
                Puntuación obtenida: <strong className="text-indigo-400 text-lg">{score} / {quiz.length}</strong>
              </p>
              <button
                onClick={resetQuiz}
                className="px-6 py-3 bg-indigo-600 hover:bg-indigo-500 text-white rounded-xl text-xs font-bold transition-colors"
              >
                Volver a intentarlo
              </button>
            </div>
          )}

        </div>

      </div>
    </section>
  );
}
