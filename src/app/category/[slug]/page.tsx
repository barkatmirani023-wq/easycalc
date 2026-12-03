import type { Metadata } from 'next';
import Link from 'next/link';
import Image from 'next/image';
import { notFound } from 'next/navigation';
import { categories, categoryBySlug } from '../../../lib/categories';
import { calculatorsByCategory } from '../../../lib/calculators';
export function generateStaticParams() { return categories.map(c => ({ slug: c.slug })); }
export function generateMetadata({ params }: { params: { slug: string } }): Metadata { const c = categoryBySlug(params.slug); if (!c) return {}; return { title: `${c.name} Calculators • EasyCalc`, description: c.description }; }
export default function CategoryPage({ params }: { params: { slug: string } }) {
  const cat = categoryBySlug(params.slug); if (!cat) notFound();
  const list = calculatorsByCategory(cat.slug);
  return (<div className="max-w-6xl mx-auto px-4 py-8">
    <nav className="text-sm text-slate-500"><Link href="/">Home</Link> / {cat.name}</nav>
    <h1 className="text-3xl font-bold mt-4">{cat.name} Calculators</h1><p className="text-lg text-slate-600 mt-2">{cat.description}</p>
    <Image src={cat.image} alt={`${cat.name} calculators illustration`} width={800} height={600} loading="lazy" className="w-full max-w-xl h-auto rounded-2xl mt-6 border shadow-sm" />
    <p className="mt-6 font-medium">{list.length} calculators in this category</p>
    <div className="grid sm:grid-cols-2 md:grid-cols-3 gap-4 mt-4">{list.map(c => <Link key={c.slug} href={`/${c.slug}`} className="border rounded-xl p-4 hover:border-brand-500"><strong>{c.name}</strong><span className="block text-sm text-slate-600 mt-1">{c.description}</span></Link>)}</div>
  </div>);
}
