import type { Metadata } from 'next';
import Link from 'next/link';
import Image from 'next/image';
import { notFound } from 'next/navigation';
import { categories, categoryBySlug } from '../../../lib/categories';
import { calculatorImage } from '../../../lib/images';
import { calculatorsByCategory } from '../../../lib/calculators';
export function generateStaticParams() { return categories.map(c => ({ slug: c.slug })); }
export function generateMetadata({ params }: { params: { slug: string } }): Metadata { const c = categoryBySlug(params.slug); if (!c) return {}; return { title: `${c.name} Calculators • EasyCalc`, description: c.description }; }
export default function CategoryPage({ params }: { params: { slug: string } }) {
  const cat = categoryBySlug(params.slug); if (!cat) notFound();
  const list = calculatorsByCategory(cat.slug);
  return (<div className="max-w-6xl mx-auto px-4 py-8">
    <nav className="text-sm text-slate-500"><Link href="/">Home</Link> / {cat.name}</nav>
    <div className="rounded-3xl p-6 md:p-8 mt-6 text-white shadow-lg" style={{ backgroundColor: cat.color }}><h1 className="text-4xl md:text-5xl font-bold">{cat.name} Calculators</h1><p className="text-xl mt-3 text-white/95">{cat.description}</p><p className="mt-4 font-bold bg-white/25 inline-block rounded-full px-4 py-2">{list.length} calculators in this category</p></div>
    <Image src={cat.image} alt={`${cat.name} calculators illustration`} width={800} height={600} loading="lazy" className="w-full h-64 md:h-80 object-cover rounded-3xl mt-6 border shadow-lg" />
    <div className="grid sm:grid-cols-2 md:grid-cols-3 gap-5 mt-8">{list.map(c => <Link key={c.slug} href={`/${c.slug}`} className="border rounded-3xl overflow-hidden bg-white hover:border-brand-500 shadow-sm hover:shadow-lg"><Image src={calculatorImage(c)} alt={`${c.name} illustration`} width={800} height={600} loading="lazy" className="card-img w-full h-28 object-cover" /><div className="p-5"><strong className="text-lg">{c.name}</strong><span className="block text-base text-slate-600 mt-1">{c.description}</span></div></Link>)}</div>
  </div>);
}
