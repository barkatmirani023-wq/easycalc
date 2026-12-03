'use client';
import { useEffect, useMemo, useRef, useState } from 'react';
import { compute } from '../lib/formulas';
import type { Calculator } from '../lib/types';
import { MONEY_INPUT_KEYS, formatMoney } from '../lib/currency';
import { clearHistory, getCurrencyCode, getHistory, isFavorite, pushHistory, recordVisit, toggleFavorite, type HistoryEntry } from '../lib/storage';
import ScientificKeypad from './ScientificKeypad';

export default function CalculatorForm({ calc }: { calc: Calculator }) {
  const [values, setValues] = useState<Record<string, number | string>>(() => Object.fromEntries(calc.inputs.map(i => [i.key, i.defaultValue])));
  const [copied, setCopied] = useState(false);
  const [fav, setFav] = useState(false);
  const [history, setHistory] = useState<HistoryEntry[]>([]);
  // Selected currency, saved on this device. USD is the default. Money
  // results show in this currency and money amounts are typed in it.
  const [currency, setCurrency] = useState(() => getCurrencyCode());
  useEffect(() => {
    const sync = () => setCurrency(getCurrencyCode());
    window.addEventListener('easycalc:currency', sync);
    window.addEventListener('easycalc:changed', sync);
    return () => {
      window.removeEventListener('easycalc:currency', sync);
      window.removeEventListener('easycalc:changed', sync);
    };
  }, []);
  const hasMoney = calc.outputs.some((o) => o.format === 'currency');
  const results = useMemo(() => { try { return compute(calc.kind, values, calc.params || {}); } catch { return {}; } }, [values, calc]);
  const fmt = (key: string, v: unknown) => {
    const out = calc.outputs.find(o => o.key === key);
    if (out?.format === 'text') {
      // A date result shows as words (31 Jan 2026), never as an ISO date.
      const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(v ?? ''));
      if (m) { const months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']; return `${Number(m[3])} ${months[Number(m[2]) - 1]} ${m[1]}`; }
      return String(v ?? '');
    }
    if (typeof v !== 'number' || !Number.isFinite(v)) return '—';
    if (out?.format === 'currency') return formatMoney(v, currency);
    if (out?.format === 'percent') return v.toFixed(2) + '%';
    return v.toLocaleString('en-US', { maximumFractionDigits: out?.decimals ?? 2 });
  };
  const mainText = calc.outputs.map(o => `${o.label}: ${fmt(o.key, results[o.key])}`).join(' · ');
  const copyText = () => { const text = mainText; navigator.clipboard?.writeText(`${calc.name} — ${text}`).then(() => { setCopied(true); setTimeout(() => setCopied(false), 2000); }); };
  const share = async () => { const url = window.location.href; if (navigator.share) { try { await navigator.share({ title: calc.name, url }); } catch {} } else { await navigator.clipboard?.writeText(url); setCopied(true); setTimeout(() => setCopied(false), 2000); } };
  const onFav = () => setFav(toggleFavorite(calc.slug));

  useEffect(() => {
    recordVisit(calc.slug);
    setFav(isFavorite(calc.slug));
    setHistory(getHistory());
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [calc.slug]);

  const timer = useRef<ReturnType<typeof setTimeout> | null>(null);
  useEffect(() => {
    if (timer.current) clearTimeout(timer.current);
    timer.current = setTimeout(() => {
      if (mainText.includes('—')) return;
      pushHistory({ slug: calc.slug, name: calc.name, result: mainText, at: Date.now() });
      setHistory(getHistory());
    }, 800);
    return () => { if (timer.current) clearTimeout(timer.current); };
  }, [mainText, calc.slug, calc.name]);

  return (
    <div>
      <div className="grid md:grid-cols-2 gap-6">
        <div className="bg-white border rounded-2xl p-5 shadow-sm">
          {calc.inputs.map(inp => (
            <label key={inp.key} className="block mb-4"><span className="block font-medium mb-1 text-base">{inp.label}{hasMoney && inp.type === 'number' && MONEY_INPUT_KEYS.has(inp.key) ? ` (${currency})` : ''}{inp.unit ? ` (${inp.unit})` : ''}</span>
              {inp.type === 'select' ? (
                <select aria-label={inp.label} className="w-full border-2 rounded-xl px-4 py-5 text-lg bg-white" value={String(values[inp.key])} onChange={e => setValues({ ...values, [inp.key]: inp.options?.find(o => String(o.value) === e.target.value)?.value ?? e.target.value })}>{inp.options?.map(o => <option key={String(o.value)} value={String(o.value)}>{o.label}</option>)}</select>
              ) : inp.type === 'date' ? (
                <input type="date" aria-label={inp.label} className="w-full border-2 rounded-xl px-4 py-5 text-lg" value={String(values[inp.key])} onChange={e => setValues({ ...values, [inp.key]: e.target.value })} />
              ) : (
                <input type="number" inputMode="decimal" aria-label={inp.label} className="w-full border-2 rounded-xl px-4 py-5 text-lg" placeholder={inp.placeholder || inp.label} value={String(values[inp.key])} min={inp.min} max={inp.max} onChange={e => setValues({ ...values, [inp.key]: e.target.value === '' ? '' : Number(e.target.value) })} />
              )}
            </label>
          ))}
          <p className="text-sm text-slate-500">Results update as you type — no signup needed{hasMoney ? ` • Amounts are in ${currency}` : ''}</p>
        </div>
        <div className="bg-brand-50 border border-brand-100 rounded-2xl p-5">
          <div className="flex items-start justify-between gap-3">
            <h2 className="font-bold text-lg">Your result</h2>
            <button onClick={onFav} aria-pressed={fav} className={`shrink-0 rounded-full px-3 py-2 text-sm font-bold ${fav ? 'bg-amber-400 text-slate-900' : 'bg-white border'}`}>{fav ? '★ Saved to favorites' : '☆ Save to favorites'}</button>
          </div>
          <div className="mt-4 space-y-3">{calc.outputs.map((o, idx) => (<div key={o.key} className="bg-white rounded-2xl p-5 flex justify-between gap-4 items-center"><span className="text-slate-600 text-lg">{o.label}</span><strong className={idx === 0 ? 'text-4xl text-brand-700' : 'text-2xl text-brand-700'}>{fmt(o.key, results[o.key])}</strong></div>))}</div>
          <div className="flex flex-wrap gap-3 mt-5 no-print">
            <button onClick={copyText} className="bg-brand-600 text-white px-6 py-4 rounded-xl font-bold text-lg">{copied ? 'Copied' : 'Copy result'}</button>
            <button onClick={share} className="border px-6 py-4 rounded-xl bg-white font-bold text-lg">Share</button>
            <button onClick={() => window.print()} className="border px-6 py-4 rounded-xl bg-white font-bold text-lg">Print</button>
          </div>
        </div>
      </div>
      {calc.slug === 'scientific-calculator' && <ScientificKeypad />}
      {history.length > 0 && (
        <div className="bg-white border rounded-2xl p-5 mt-6">
          <div className="flex items-center justify-between gap-3">
            <h2 className="font-bold text-lg">Your recent calculations</h2>
            <button onClick={() => { clearHistory(); setHistory([]); }} className="text-sm border rounded-full px-3 py-2 bg-white">Clear history</button>
          </div>
          <ul className="mt-3 space-y-2">
            {history.slice(0, 5).map((h, i) => (
              <li key={`${h.at}-${i}`} className="flex flex-wrap justify-between gap-2 border-b pb-2 last:border-0 text-sm">
                <span className="font-medium">{h.name}</span>
                <span className="text-slate-600">{h.result}</span>
              </li>
            ))}
          </ul>
          <p className="text-sm text-slate-500 mt-2">Saved only on this device — nothing leaves your browser</p>
        </div>
      )}
    </div>
  );
}
