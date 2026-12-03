'use client';
import { useMemo, useState } from 'react';

// Safe expression evaluator • numbers • plus minus times divide percent power root and brackets • No eval
function evaluate(expr: string): number {
  const clean = expr.replace(/×/g, '*').replace(/÷/g, '/').replace(/−/g, '-').replace(/√/g, 'sqrt');
  let i = 0;
  const peek = () => clean[i];
  const eat = (ch: string) => { if (clean[i] === ch) { i++; return true; } return false; };
  const skip = () => { while (clean[i] === ' ') i++; };
  function parseExpr(): number {
    let v = parseTerm();
    for (;;) { skip(); if (eat('+')) v += parseTerm(); else if (eat('-')) v -= parseTerm(); else break; }
    return v;
  }
  function parseTerm(): number {
    let v = parseFactor();
    for (;;) { skip(); if (eat('*')) v *= parseFactor(); else if (eat('/')) v /= parseFactor(); else if (eat('%')) v %= parseFactor(); else break; }
    return v;
  }
  function parseFactor(): number {
    skip();
    let v = parseUnary();
    skip();
    if (eat('^')) { const e = parseFactor(); v = Math.pow(v, e); }
    return v;
  }
  function parseUnary(): number {
    skip();
    if (eat('-')) return -parseUnary();
    if (eat('+')) return parseUnary();
    if (clean.slice(i, i + 4) === 'sqrt') { i += 4; return Math.sqrt(parseUnary()); }
    return parsePrimary();
  }
  function parsePrimary(): number {
    skip();
    if (eat('(')) { const v = parseExpr(); skip(); if (!eat(')')) throw new Error('missing bracket'); return v; }
    let s = '';
    while (i < clean.length && /[0-9.]/.test(clean[i])) s += clean[i++];
    if (!s || s.split('.').length > 2) throw new Error('bad number');
    return parseFloat(s);
  }
  const v = parseExpr();
  skip();
  if (i < clean.length) throw new Error('bad input');
  return v;
}

const KEYS: { label: string; value: string; kind?: 'clear' | 'back' | 'eq' | 'op' }[] = [
  { label: 'C', value: 'C', kind: 'clear' }, { label: '⌫', value: '⌫', kind: 'back' },
  { label: '%', value: '%' }, { label: '÷', value: '÷', kind: 'op' },
  { label: '7', value: '7' }, { label: '8', value: '8' }, { label: '9', value: '9' }, { label: '×', value: '×', kind: 'op' },
  { label: '4', value: '4' }, { label: '5', value: '5' }, { label: '6', value: '6' }, { label: '−', value: '−', kind: 'op' },
  { label: '1', value: '1' }, { label: '2', value: '2' }, { label: '3', value: '3' }, { label: '+', value: '+', kind: 'op' },
  { label: '√', value: '√', kind: 'op' }, { label: '0', value: '0' }, { label: '.', value: '.' }, { label: '=', value: '=', kind: 'eq' },
  { label: '(', value: '(' }, { label: ')', value: ')' }, { label: '^', value: '^', kind: 'op' }, { label: '±', value: '±' },
];

export default function ScientificKeypad() {
  const [expr, setExpr] = useState('2^8');
  const [done, setDone] = useState(false);
  const live = useMemo(() => {
    if (!expr.trim()) return null;
    try { const v = evaluate(expr); return Number.isFinite(v) ? v : null; } catch { return null; }
  }, [expr]);
  const fmt = (v: number) => v.toLocaleString('en-US', { maximumFractionDigits: 6 });
  const press = (k: { label: string; value: string; kind?: string }) => {
    if (k.kind === 'clear') { setExpr(''); setDone(false); return; }
    if (k.kind === 'back') { setExpr(e => e.slice(0, -1)); setDone(false); return; }
    if (k.kind === 'eq') {
      if (live !== null) { setExpr(String(live)); setDone(true); }
      return;
    }
    if (k.value === '±') {
      setExpr(e => (e.startsWith('-') ? e.slice(1) : '-' + e));
      return;
    }
    setExpr(e => (done ? k.value : e + k.value));
    setDone(false);
  };
  return (
    <div className="bg-white border rounded-2xl p-5 shadow-sm mt-6">
      <h2 className="font-bold text-lg">Keypad — type a sum and see the answer</h2>
      <div className="mt-3 bg-slate-900 text-white rounded-xl px-4 py-4 text-right">
        <div className="text-xl break-words min-h-7">{expr || '0'}</div>
        <div className="text-3xl font-bold text-emerald-300 mt-1">{live !== null ? fmt(live) : '—'}</div>
      </div>
      <div className="grid grid-cols-4 gap-2 mt-4">
        {KEYS.map(k => (
          <button key={k.label + k.kind} type="button" onClick={() => press(k)} aria-label={`Key ${k.label}`}
            className={`rounded-xl py-4 text-xl font-bold ${k.kind === 'eq' ? 'bg-brand-600 text-white' : k.kind === 'clear' ? 'bg-red-100 text-red-700' : k.kind === 'op' ? 'bg-brand-50 text-brand-700' : 'bg-slate-100 text-slate-900'} active:scale-95`}>
            {k.label}
          </button>
        ))}
      </div>
      <p className="text-sm text-slate-500 mt-3">Tap = to keep the answer and carry on with a new sum — no signup needed</p>
    </div>
  );
}
