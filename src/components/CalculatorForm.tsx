'use client';
import { useMemo, useState } from 'react';
import { compute } from '../lib/formulas';
import type { Calculator } from '../lib/types';
export default function CalculatorForm({ calc }: { calc: Calculator }) {
  const [values, setValues] = useState<Record<string, number | string>>(() => Object.fromEntries(calc.inputs.map(i => [i.key, i.defaultValue])));
  const [copied, setCopied] = useState(false);
  const results = useMemo(() => { try { return compute(calc.kind, values, calc.params || {}); } catch { return {}; } }, [values, calc]);
  const fmt = (key: string, v: unknown) => {
    const out = calc.outputs.find(o => o.key === key);
    if (out?.format === 'text') return String(v ?? '');
    if (typeof v !== 'number' || !Number.isFinite(v)) return '—';
    if (out?.format === 'currency') return '$' + v.toLocaleString('en-US', { maximumFractionDigits: 2, minimumFractionDigits: 2 });
    if (out?.format === 'percent') return v.toFixed(2) + '%';
    return v.toLocaleString('en-US', { maximumFractionDigits: out?.decimals ?? 2 });
  };
  const copyText = () => { const text = calc.outputs.map(o => `${o.label}: ${fmt(o.key, results[o.key])}`).join(', '); navigator.clipboard?.writeText(`${calc.name} - ${text}`).then(() => { setCopied(true); setTimeout(() => setCopied(false), 2000); }); };
  const share = async () => { const url = window.location.href; if (navigator.share) { try { await navigator.share({ title: calc.name, url }); } catch {} } else { await navigator.clipboard?.writeText(url); setCopied(true); setTimeout(() => setCopied(false), 2000); } };
  return (
    <div className="grid md:grid-cols-2 gap-6">
      <div className="bg-white border rounded-2xl p-5 shadow-sm">
        {calc.inputs.map(inp => (
          <label key={inp.key} className="block mb-4"><span className="block font-medium mb-1">{inp.label}{inp.unit ? ` (${inp.unit})` : ''}</span>
            {inp.type === 'select' ? (
              <select className="w-full border rounded-lg px-3 py-3" value={String(values[inp.key])} onChange={e => setValues({ ...values, [inp.key]: inp.options?.find(o => String(o.value) === e.target.value)?.value ?? e.target.value })}>{inp.options?.map(o => <option key={String(o.value)} value={String(o.value)}>{o.label}</option>)}</select>
            ) : inp.type === 'date' ? (
              <input type="date" className="w-full border rounded-lg px-3 py-3" value={String(values[inp.key])} onChange={e => setValues({ ...values, [inp.key]: e.target.value })} />
            ) : (
              <input type="number" className="w-full border rounded-lg px-3 py-3" placeholder={inp.placeholder || inp.label} value={String(values[inp.key])} min={inp.min} max={inp.max} onChange={e => setValues({ ...values, [inp.key]: e.target.value === '' ? '' : Number(e.target.value) })} />
            )}
          </label>
        ))}
        <p className="text-sm text-slate-500">Results update as you type. No signup needed.</p>
      </div>
      <div className="bg-brand-50 border border-brand-100 rounded-2xl p-5">
        <h2 className="font-bold text-lg">Your result</h2>
        <div className="mt-4 space-y-3">{calc.outputs.map(o => (<div key={o.key} className="bg-white rounded-xl p-4 flex justify-between gap-4"><span className="text-slate-600">{o.label}</span><strong className="text-xl text-brand-700">{fmt(o.key, results[o.key])}</strong></div>))}</div>
        <div className="flex gap-2 mt-4 no-print"><button onClick={copyText} className="bg-brand-600 text-white px-4 py-2 rounded-lg">{copied ? 'Copied' : 'Copy result'}</button><button onClick={share} className="border px-4 py-2 rounded-lg bg-white">Share</button><button onClick={() => window.print()} className="border px-4 py-2 rounded-lg bg-white">Print</button></div>
      </div>
    </div>
  );
}
