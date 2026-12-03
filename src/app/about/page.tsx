import type { Metadata } from 'next';
import Image from 'next/image';
import Link from 'next/link';
export const metadata: Metadata = { title: 'About EasyCalc', description: 'EasyCalc is a free site with 290 simple calculators' };
export default function About(){ return <div className="max-w-6xl mx-auto px-4 py-10"><h1 className="text-4xl md:text-5xl font-bold">About EasyCalc</h1><p className="mt-4 text-xl text-slate-600">EasyCalc is a free calculator site • We built it to make daily maths simple • No clutter • No signup • Just type a number and see the answer</p>
<Image src="/images/hero.svg" alt="EasyCalc hero image showing a calculator with instant results" width={1200} height={900} loading="lazy" className="rounded-3xl w-full max-w-2xl h-auto border-4 border-white shadow-2xl mt-8" />
<div className="grid md:grid-cols-3 gap-5 mt-8">
<div className="border rounded-3xl overflow-hidden bg-white shadow-sm"><Image src="/images/finance.svg" alt="Finance calculators illustration" width={800} height={600} loading="lazy" className="card-img w-full h-40 object-cover" /><div className="p-5"><h2 className="font-bold text-xl">Money made simple</h2><p className="text-slate-600 mt-1">Loans • interest • savings • tax in plain words</p></div></div>
<div className="border rounded-3xl overflow-hidden bg-white shadow-sm"><Image src="/images/health.svg" alt="Health calculators illustration" width={800} height={600} loading="lazy" className="card-img w-full h-40 object-cover" /><div className="p-5"><h2 className="font-bold text-xl">Know your body</h2><p className="text-slate-600 mt-1">BMI • calories • heart rate • healthy targets</p></div></div>
<div className="border rounded-3xl overflow-hidden bg-white shadow-sm"><Image src="/images/travel.svg" alt="Travel calculators illustration" width={800} height={600} loading="lazy" className="card-img w-full h-40 object-cover" /><div className="p-5"><h2 className="font-bold text-xl">Plan trips with ease</h2><p className="text-slate-600 mt-1">Fuel cost • travel time • distance</p></div></div>
</div>
<p className="mt-8 text-lg">We cover finance • math • health • home • business • dates • units • science • everyday life • crypto • travel • Every calculator runs in your browser • Your numbers stay on your device</p>
<p className="mt-6"><Link href="/" className="inline-block bg-brand-600 text-white font-bold rounded-xl px-6 py-4 text-lg">Browse all 290 calculators</Link></p></div>; }
