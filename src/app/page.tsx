'use client';
import { useMemo, useState } from 'react';
import Link from 'next/link';
import Image from 'next/image';
import { calculators, popularCalculators } from '../lib/calculators';
import { categories } from '../lib/categories';
export default function HomePage() {
  const [q, setQ] = useState('');
  const results = useMemo(() => { const s = q.trim().toLowerCase(); if (!s) return []; return calculators.filter(c => (c.name + ' ' + c.description + ' ' + c.category).toLowerCase().includes(s)).slice(0, 24); }, [q]);
  return (
    <div>
      <section className="bg-brand-50"><div className="max-w-6xl mx-auto px-4 py-10 grid md:grid-cols-2 gap-8 items-center">
        <div><h1 className="text-4xl font-bold leading-tight">290 free calculators. One simple site.</h1><p className="mt-4 text-lg text-slate-600">EasyCalc gives instant answers for money, math, health, home and travel. Type a number and see the result at once.</p>
          <div className="mt-6"><label className="sr-only" htmlFor="search">Search calculators</label><input id="search" value={q} onChange={e => setQ(e.target.value)} placeholder="Search 290 calculators, for example mortgage" className="w-full border rounded-xl px-4 py-4 text-lg bg-white" />
          {q && (<div className="bg-white border rounded-xl mt-2 divide-y max-h-96 overflow-auto">{results.length ? results.map(c => <Link key={c.slug} href={`/${c.slug}`} className="block px-4 py-3 hover:bg-brand-50"><strong>{c.name}</strong><span className="block text-sm text-slate-500">{c.description}</span></Link>) : <p className="px-4 py-3">No calculator found. Try another word.</p>}</div>)}
          </div></div>
        <Image src="/images/hero.svg" alt="EasyCalc hero image showing a calculator with instant results and 290 free calculators" width={1200} height={600} priority className="rounded-2xl w-full h-auto" />
      </div></section>
      <section className="max-w-6xl mx-auto px-4 py-10"><h2 className="text-2xl font-bold">Popular calculators</h2><div className="grid sm:grid-cols-2 md:grid-cols-3 gap-4 mt-4">{popularCalculators.map(c => <Link key={c.slug} href={`/${c.slug}`} className="border rounded-xl p-4 hover:border-brand-500 bg-white"><strong>{c.name}</strong><span className="block text-sm text-slate-600 mt-1">{c.description}</span></Link>)}</div></section>
      <section className="max-w-6xl mx-auto px-4 py-6"><h2 className="text-2xl font-bold">Browse by category</h2><div className="grid sm:grid-cols-2 md:grid-cols-3 gap-4 mt-4">{categories.map(cat => { const count = calculators.filter(c => c.category === cat.slug).length; return <Link key={cat.slug} href={`/category/${cat.slug}`} className="border rounded-xl overflow-hidden bg-white hover:border-brand-500"><Image src={cat.image} alt={`${cat.name} calculators illustration`} width={800} height={600} loading="lazy" className="w-full h-40 object-cover" /><div className="p-4"><strong>{cat.name} ({count})</strong><span className="block text-sm text-slate-600 mt-1">{cat.description}</span></div></Link>; })}</div></section>
      <section className="max-w-6xl mx-auto px-4 py-6"><h2 className="text-2xl font-bold">All calculators A to Z</h2><div className="grid sm:grid-cols-2 md:grid-cols-3 gap-2 mt-4">{[...calculators].sort((a,b)=>a.name.localeCompare(b.name)).map(c => <Link key={c.slug} href={`/${c.slug}`} className="border rounded-lg px-3 py-2 text-sm hover:bg-brand-50">{c.name}</Link>)}</div></section>
    </div>
  );
}
