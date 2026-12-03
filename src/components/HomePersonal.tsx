'use client';
import { useEffect, useState } from 'react';
import Link from 'next/link';
import { calculatorBySlug } from '../lib/calculators';
import { getFavorites, getRecent, mostUsed } from '../lib/storage';

function Row({ title, slugs, empty }: { title: string; slugs: string[]; empty?: string }) {
  if (!slugs.length) return null;
  const items = slugs.map(s => calculatorBySlug(s)).filter((c): c is NonNullable<typeof c> => !!c);
  if (!items.length) return null;
  return (
    <div className="mt-4">
      <h3 className="font-bold text-lg">{title}</h3>
      <div className="flex flex-wrap gap-2 mt-2">
        {items.map(c => (
          <Link key={c.slug} href={`/${c.slug}`} className="border rounded-full px-5 py-3 bg-white hover:border-brand-500 text-base font-medium shadow-sm">{c.name}</Link>
        ))}
      </div>
      {empty && <p className="text-sm text-slate-500 mt-2">{empty}</p>}
    </div>
  );
}

export default function HomePersonal() {
  const [ready, setReady] = useState(false);
  const [favs, setFavs] = useState<string[]>([]);
  const [recent, setRecent] = useState<string[]>([]);
  const [used, setUsed] = useState<string[]>([]);
  const load = () => {
    setFavs(getFavorites());
    setRecent(getRecent());
    setUsed(mostUsed(6));
    setReady(true);
  };
  useEffect(() => {
    load();
    window.addEventListener('easycalc:changed', load);
    return () => window.removeEventListener('easycalc:changed', load);
  }, []);
  if (!ready) {
    return (
      <section className="max-w-6xl mx-auto px-4 pt-8" aria-label="Your calculators">
        <div className="bg-brand-50 border border-brand-100 rounded-3xl p-6"><h2 className="text-2xl font-bold">Your calculators</h2></div>
      </section>
    );
  }
  const hasAny = favs.length > 0 || recent.length > 0 || used.length > 0;
  return (
    <section className="max-w-6xl mx-auto px-4 pt-8" aria-label="Your calculators">
      <div className="bg-brand-50 border border-brand-100 rounded-3xl p-6">
      <h2 className="text-2xl font-bold">Your calculators</h2>
      {!hasAny && (
        <p className="text-slate-600 mt-2 text-lg">Nothing saved yet — open any calculator and tap Save to favorites to pin it here for one tap access</p>
      )}
      <Row title="Your favorites" slugs={favs} />
      <Row title="Recent calculators" slugs={recent} />
      <Row title="Most used by you" slugs={used} />
      {used.length > 0 && <p className="text-sm text-slate-500 mt-2">Most used is based only on your own recent use on this device</p>}
      </div>
    </section>
  );
}
