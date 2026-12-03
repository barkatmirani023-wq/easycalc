'use client';
import { useEffect, useState } from 'react';
import { CURRENCIES } from '../lib/currency';
import { getCurrencyCode, setCurrencyCode } from '../lib/storage';

// Currency changer in the header, on the side next to the main nav.
// Default is USD. The choice is saved on this device.
export default function CurrencySelector() {
  const [code, setCode] = useState(() => getCurrencyCode());
  useEffect(() => {
    const sync = () => setCode(getCurrencyCode());
    window.addEventListener('easycalc:currency', sync);
    window.addEventListener('easycalc:changed', sync);
    return () => {
      window.removeEventListener('easycalc:currency', sync);
      window.removeEventListener('easycalc:changed', sync);
    };
  }, []);
  return (
    <label className="flex items-center gap-2 shrink-0">
      <span className="text-sm font-bold text-slate-600">Currency</span>
      <select
        aria-label="Currency"
        value={code}
        onChange={(e) => { setCurrencyCode(e.target.value); setCode(e.target.value); }}
        className="border-2 rounded-full px-3 py-2 text-sm font-bold bg-white"
      >
        {CURRENCIES.map((c) => (
          <option key={c.code} value={c.code}>{c.code} {c.symbol} • {c.name}</option>
        ))}
      </select>
    </label>
  );
}
