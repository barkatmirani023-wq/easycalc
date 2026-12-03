'use client';
import { useState } from 'react';
import { CURRENCIES, CURRENCY_RATES_NOTE, RATES_PER_USD, convertCurrency, formatMoney } from '../lib/currency';

// Currency converter card on the homepage. It uses the static rates table
// in src/lib/currency.ts, with USD as the base. The result is a reference
// value only, never a live rate.
export default function CurrencyConverter() {
  const [amount, setAmount] = useState(100);
  const [from, setFrom] = useState('USD');
  const [to, setTo] = useState('PKR');
  const result = convertCurrency(Number.isFinite(amount) ? amount : 0, from, to);
  return (
    <section className="max-w-6xl mx-auto px-4 py-6">
      <div className="bg-brand-50 border border-brand-100 rounded-3xl p-6 md:p-8">
        <h2 className="text-3xl font-bold">Currency converter</h2>
        <p className="text-slate-600 mt-2 text-lg">Change money from one currency to another in seconds</p>
        <div className="grid md:grid-cols-4 gap-4 mt-6 items-end">
          <label className="block"><span className="block font-medium mb-1">Amount</span>
            <input type="number" inputMode="decimal" aria-label="Amount to convert" className="w-full border-2 rounded-xl px-4 py-4 text-lg bg-white" value={amount} onChange={(e) => setAmount(Number(e.target.value))} />
          </label>
          <label className="block"><span className="block font-medium mb-1">From</span>
            <select aria-label="From currency" className="w-full border-2 rounded-xl px-4 py-4 text-lg bg-white" value={from} onChange={(e) => setFrom(e.target.value)}>
              {CURRENCIES.map((c) => <option key={c.code} value={c.code}>{c.code} {c.symbol} • {c.name}</option>)}
            </select>
          </label>
          <label className="block"><span className="block font-medium mb-1">To</span>
            <select aria-label="To currency" className="w-full border-2 rounded-xl px-4 py-4 text-lg bg-white" value={to} onChange={(e) => setTo(e.target.value)}>
              {CURRENCIES.map((c) => <option key={c.code} value={c.code}>{c.code} {c.symbol} • {c.name}</option>)}
            </select>
          </label>
          <div className="bg-white rounded-2xl p-4 border">
            <span className="block text-slate-600">Converted amount</span>
            <strong className="text-2xl text-brand-700">{formatMoney(result, to)}</strong>
            <span className="block text-sm text-slate-500 mt-1">{formatMoney(Number.isFinite(amount) ? amount : 0, from)} is about {formatMoney(result, to)}</span>
          </div>
        </div>
        <p className="text-sm text-slate-500 mt-4">{CURRENCY_RATES_NOTE} • 1 USD is about {RATES_PER_USD[to]} {to}</p>
      </div>
    </section>
  );
}
