import type { Metadata } from 'next';
import Link from 'next/link';
import Image from 'next/image';
import { notFound } from 'next/navigation';
import { calculators, calculatorBySlug, calculatorsByCategory } from '../../lib/calculators';
import { categoryBySlug, categoryName } from '../../lib/categories';
import { calculatorImage } from '../../lib/images';
import CalculatorForm from '../../components/CalculatorForm';
export function generateStaticParams() { return calculators.map(c => ({ slug: c.slug })); }
export function generateMetadata({ params }: { params: { slug: string } }): Metadata {
  const c = calculatorBySlug(params.slug); if (!c) return {};
  const cat = categoryName(c.category);
  const title = `${c.name} — Free ${cat} Calculator | EasyCalc`;
  const description = `${c.description} — free ${cat} calculator with instant results and no signup`;
  return { title, description, alternates: { canonical: `https://easycalc-six.vercel.app/${c.slug}` }, openGraph: { title, description, type: 'website' } };
}
export default function CalcPage({ params }: { params: { slug: string } }) {
  const calc = calculatorBySlug(params.slug); if (!calc) notFound();
  const cat = categoryBySlug(calc.category); const related = calculatorsByCategory(calc.category).filter(c => c.slug !== calc.slug).slice(0, 6);
  const faqLd = { '@context': 'https://schema.org', '@type': 'FAQPage', mainEntity: calc.faqs.map(f => ({ '@type': 'Question', name: f.q, acceptedAnswer: { '@type': 'Answer', text: f.a } })) };
  return (<div className="max-w-6xl mx-auto px-4 py-8">
    <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(faqLd) }} />
    <nav className="text-sm text-slate-500"><Link href="/">Home</Link> / {cat ? <Link href={`/category/${cat.slug}`}>{cat.name}</Link> : calc.category} / {calc.name}</nav>
    {cat && <div className="rounded-3xl p-6 md:p-8 mt-6 text-white shadow-lg" style={{ backgroundColor: cat.color }}><span className="inline-block bg-white/25 text-white text-sm font-bold rounded-full px-4 py-2">{cat.name}</span><h1 className="text-4xl md:text-5xl font-bold mt-4">{calc.name}</h1><p className="text-xl mt-3 text-white/95">{calc.description}</p></div>}
    {!cat && <><h1 className="text-4xl font-bold mt-4">{calc.name}</h1><p className="text-lg text-slate-600 mt-2">{calc.description}</p></>}
    {cat && <Image src={calculatorImage(calc)} alt={`${calc.name} illustration`} width={800} height={600} loading="lazy" className="w-full max-w-2xl h-64 md:h-80 object-cover rounded-3xl mt-6 border shadow-lg" />}
    <div className="mt-6"><CalculatorForm calc={calc} /></div>
    <section className="mt-10"><h2 className="text-2xl font-bold">Worked example</h2><p className="mt-2">{calc.example}</p></section>
    <section className="mt-8"><h2 className="text-2xl font-bold">How to use</h2><ol className="list-decimal ml-6 mt-2 space-y-1">{calc.steps.map((s,i)=><li key={i}>{s}</li>)}</ol></section>
    <section className="mt-8"><h2 className="text-2xl font-bold">Frequently asked questions</h2><div className="mt-3 space-y-4">{calc.faqs.map((f,i)=><div key={i} className="border rounded-xl p-4"><h3 className="font-bold">{f.q}</h3><p className="mt-1 text-slate-600">{f.a}</p></div>)}</div></section>
    <section className="mt-10"><h2 className="text-2xl font-bold">Related calculators</h2><div className="grid sm:grid-cols-2 md:grid-cols-3 gap-4 mt-4">{related.map(c=><Link key={c.slug} href={`/${c.slug}`} className="border rounded-2xl overflow-hidden hover:border-brand-500 bg-white shadow-sm"><Image src={calculatorImage(c)} alt={`${c.name} illustration`} width={800} height={600} loading="lazy" className="card-img w-full h-24 object-cover" /><div className="p-5"><strong className="text-lg">{c.name}</strong><span className="block text-base text-slate-600 mt-1">{c.description}</span></div></Link>)}</div></section>
  </div>);
}
