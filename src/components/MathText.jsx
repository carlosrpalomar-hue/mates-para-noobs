import React from 'react';

// Pequeño renderizador para las chuletas: negritas **...**, código `...`,
// fracciones apiladas \frac{a}{b} y sistemas \system{ec1|ec2}.

function StackedFraction({ num, den }) {
  return (
    <span className="inline-flex flex-col items-center justify-center align-middle mx-1 px-1.5 py-0.5 text-[0.85em] leading-none font-mono bg-slate-950/60 rounded border border-cyan-500/20">
      <span className="border-b border-cyan-400/80 pb-0.5 text-cyan-200 font-bold text-center w-full">{num}</span>
      <span className="pt-0.5 text-cyan-300 font-bold text-center w-full">{den}</span>
    </span>
  );
}

function SystemOfEquations({ dataStr }) {
  const eqs = dataStr.split('|');
  return (
    <span className="inline-flex items-center align-middle mx-1 my-1">
      <span className="text-cyan-400 font-light text-4xl mr-1.5 leading-none translate-y-[-2px]">{'{'}</span>
      <span className="flex flex-col justify-center gap-1 text-cyan-100 font-mono text-[0.85em] leading-tight">
        {eqs.map((eq, i) => <span key={i}>{eq.trim()}</span>)}
      </span>
    </span>
  );
}

export function renderLineWithInlineFormatting(line) {
  if (!line) return null;

  const tokenRegex = /(\\frac\{[^}]+\}\{[^}]+\}|\\system\{[^}]+\}|\*\*[^*]+\*\*|`[^`]+`)/g;
  const parts = line.split(tokenRegex);

  return parts.map((part, i) => {
    if (!part) return null;

    const systemMatch = part.match(/^\\system\{([^}]+)\}$/);
    if (systemMatch) return <SystemOfEquations key={i} dataStr={systemMatch[1]} />;

    const fracMatch = part.match(/^\\frac\{([^}]+)\}\{([^}]+)\}$/);
    if (fracMatch) return <StackedFraction key={i} num={fracMatch[1]} den={fracMatch[2]} />;

    if (part.startsWith('**') && part.endsWith('**') && part.length > 4) {
      return (
        <strong key={i} className="font-bold text-white bg-indigo-500/20 px-1.5 py-0.5 rounded border border-indigo-500/30">
          {part.slice(2, -2)}
        </strong>
      );
    }

    if (part.startsWith('`') && part.endsWith('`') && part.length > 2) {
      return (
        <code key={i} className="font-mono bg-slate-950 text-cyan-300 px-1.5 py-0.5 rounded border border-cyan-500/30 text-[0.9em]">
          {part.slice(1, -1)}
        </code>
      );
    }

    return <React.Fragment key={i}>{part}</React.Fragment>;
  });
}
