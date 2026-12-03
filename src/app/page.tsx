'use client';
import { useMemo, useState } from 'react';
import Link from 'next/link';
import Image from 'next/image';
import { calculators, popularCalculators } from '../lib/calculators';
import { categories, categoryBySlug } from '../lib/categories';
import HomePersonal from '../components/HomePersonal';
export default function HomePage() {
  const [q, setQ] = useState('');
  const results = useMemo(() => { const s = q.trim().toLowerCase(); if (!s) return []; return calculators.filter(c => (c.name + ' ' + c.description + ' ' + c.category).toLowerCase().includes(s)).slice(0, 24); }, [q]);
  return (
    <div>
      <section className="bg-brand-50"><div className="max-w-6xl mx-auto px-4 py-10 grid md:grid-cols-2 gap-8 items-center">
        <div><h1 className="text-4xl font-bold leading-tight">290 free calculators in one simple site</h1><p className="mt-4 text-lg text-slate-600">EasyCalc gives instant answers for money • math • health • home • travel — type a number and see the result at once</p>
          <div className="mt-6"><label className="sr-only" htmlFor="search">Search calculators</label><input id="search" value={q} onChange={e => setQ(e.target.value)} placeholder="Search 290 calculators • for example mortgage" className="w-full border rounded-xl px-4 py-4 text-lg bg-white" />
          {q && (<div className="bg-white border rounded-xl mt-2 divide-y max-h-96 overflow-auto">{results.length ? results.map(c => <Link key={c.slug} href={`/${c.slug}`} className="block px-4 py-3 hover:bg-brand-50"><strong>{c.name}</strong><span className="block text-sm text-slate-500">{c.description}</span></Link>) : <p className="px-4 py-3">No calculator found — try another word</p>}</div>)}
          </div></div>
        <Image src="/images/hero.svg" alt="EasyCalc hero image showing a calculator with instant results and 290 free calculators" width={1200} height={600} priority className="rounded-2xl w-full h-auto border shadow-sm" />
      </div></section>
      <HomePersonal />
      <section id="download-app" className="bg-gradient-to-br from-brand-700 via-brand-600 to-brand-500 text-white mt-10"><div className="max-w-6xl mx-auto px-4 py-12 grid md:grid-cols-2 gap-8 items-center">
        <div><p className="inline-block bg-white/20 rounded-full px-3 py-1 text-sm font-bold">EasyCalc App</p><h2 className="text-3xl md:text-4xl font-bold leading-tight mt-4">Get EasyCalc on your phone</h2><p className="mt-4 text-lg text-blue-100">Download the app and use all 290 calculators anywhere • No signup • Works offline</p>
          <div className="grid sm:grid-cols-2 gap-4 mt-6">
            <div className="bg-white text-slate-900 rounded-2xl p-5"><svg width="48" height="48" viewBox="0 0 48 48" aria-hidden="true"><rect x="12" y="4" width="24" height="40" rx="6" fill="#16a34a"/><rect x="16" y="10" width="16" height="22" rx="2" fill="#fff"/><path d="M24 16v8m0 0l-4-4m4 4l4-4" stroke="#16a34a" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round" fill="none"/><circle cx="24" cy="38" r="2.5" fill="#fff"/></svg><p className="font-bold text-lg mt-2">Android</p><p className="text-sm text-slate-600 mt-1">Download the app and run it with Expo Go on your Android phone</p><a href="/downloads/easycalc-app.zip" download className="inline-block mt-4 bg-brand-600 text-white font-bold rounded-xl px-4 py-3">Download for Android</a></div>
            <div className="bg-white text-slate-900 rounded-2xl p-5"><svg width="48" height="48" viewBox="0 0 48 48" aria-hidden="true"><rect x="12" y="4" width="24" height="40" rx="6" fill="#0f172a"/><rect x="16" y="10" width="16" height="22" rx="2" fill="#fff"/><path d="M24 16v8m0 0l-4-4m4 4l4-4" stroke="#0f172a" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round" fill="none"/><circle cx="24" cy="38" r="2.5" fill="#fff"/></svg><p className="font-bold text-lg mt-2">iPhone</p><p className="text-sm text-slate-600 mt-1">Download the app and run it with Expo Go on your iPhone</p><a href="/downloads/easycalc-app.zip" download className="inline-block mt-4 bg-slate-900 text-white font-bold rounded-xl px-4 py-3">Download for iPhone</a></div>
          </div>
          <ol className="mt-6 space-y-2 text-blue-100"><li><strong className="text-white">1</strong> Download the zip and unzip it on your computer</li><li><strong className="text-white">2</strong> Open the app folder and run npx expo start</li><li><strong className="text-white">3</strong> Scan the QR code with Expo Go and the app opens on your phone</li></ol>
          <p className="mt-4 text-sm text-blue-100">Play Store APK and App Store build need EAS Build and a developer account • Google Play one time $25 • Apple $99 a year</p>
        </div>
        <div className="flex flex-col items-center"><Image src="/icon.png" alt="EasyCalc app icon • a blue calculator with 290 on the screen" width={512} height={512} loading="lazy" className="w-56 h-56 md:w-72 md:h-72 rounded-[2rem] shadow-2xl" /><div className="grid grid-cols-3 gap-3 mt-6 w-full max-w-md"><Image src="/images/finance.svg" alt="Finance calculators" width={800} height={600} loading="lazy" className="rounded-xl w-full h-20 object-cover bg-white" /><Image src="/images/health.svg" alt="Health calculators" width={800} height={600} loading="lazy" className="rounded-xl w-full h-20 object-cover bg-white" /><Image src="/images/math.svg" alt="Math calculators" width={800} height={600} loading="lazy" className="rounded-xl w-full h-20 object-cover bg-white" /></div></div>
      </div></section>
      <section className="max-w-6xl mx-auto px-4 py-10"><h2 className="text-2xl font-bold">Popular calculators</h2><div className="grid sm:grid-cols-2 md:grid-cols-3 gap-4 mt-4">{popularCalculators.map(c => { const cat = categoryBySlug(c.category); return <Link key={c.slug} href={`/${c.slug}`} className="border rounded-xl overflow-hidden bg-white hover:border-brand-500 shadow-sm">{cat && <Image src={cat.image} alt={`${cat.name} calculators illustration`} width={800} height={600} loading="lazy" className="w-full h-24 object-cover" />}<div className="p-4"><strong>{c.name}</strong><span className="block text-sm text-slate-600 mt-1">{c.description}</span></div></Link>; })}</div></section>
      <section className="max-w-6xl mx-auto px-4 py-6"><h2 className="text-2xl font-bold">Browse by category</h2><div className="grid sm:grid-cols-2 md:grid-cols-3 gap-4 mt-4">{categories.map(cat => { const count = calculators.filter(c => c.category === cat.slug).length; return <Link key={cat.slug} href={`/category/${cat.slug}`} className="border rounded-xl overflow-hidden bg-white hover:border-brand-500 shadow-sm"><Image src={cat.image} alt={`${cat.name} calculators illustration`} width={800} height={600} loading="lazy" className="w-full h-48 object-cover" /><div className="p-4"><strong>{cat.name} ({count})</strong><span className="block text-sm text-slate-600 mt-1">{cat.description}</span></div></Link>; })}</div></section>
      <section className="max-w-6xl mx-auto px-4 py-6"><h2 className="text-2xl font-bold">All calculators A to Z</h2><div className="grid sm:grid-cols-2 md:grid-cols-3 gap-2 mt-4">{[...calculators].sort((a,b)=>a.name.localeCompare(b.name)).map(c => <Link key={c.slug} href={`/${c.slug}`} className="border rounded-lg px-3 py-2 text-sm hover:bg-brand-50">{c.name}</Link>)}</div></section>
    </div>
  );
}
