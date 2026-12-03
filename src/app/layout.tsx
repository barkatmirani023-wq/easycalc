import type { Metadata } from 'next';
import Link from 'next/link';
import Image from 'next/image';
import './globals.css';
import { categories } from '../lib/categories';
import CurrencySelector from '../components/CurrencySelector';
export const metadata: Metadata = {
  title: 'EasyCalc • 290 Free Online Calculators',
  description: '290 free calculators for money math health home and travel with instant results and no signup',
  metadataBase: new URL('https://easycalc-six.vercel.app'),
  icons: { icon: '/icon.png', apple: '/icon.png' },
  openGraph: { title: 'EasyCalc • 290 Free Online Calculators', description: 'Fast and simple calculators for daily life', type: 'website' },
};
export default function RootLayout({ children }: { children: React.ReactNode }) {
  const jsonLd = { '@context': 'https://schema.org', '@type': 'WebSite', name: 'EasyCalc', url: 'https://easycalc-six.vercel.app', description: '290 free online calculators with instant results and no signup' };
  return (
    <html lang="en"><head><script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }} /></head>
    <body>
      <header className="border-b bg-white sticky top-0 z-10 shadow-sm"><div className="max-w-6xl mx-auto px-4 py-3 flex items-center justify-between gap-3">
        <Link href="/" className="flex items-center gap-2 shrink-0"><Image src="/icon.png" alt="EasyCalc logo" width={40} height={40} className="w-10 h-10 rounded-xl" /><span className="text-2xl font-bold text-brand-600">EasyCalc</span></Link>
        <nav className="flex gap-4 text-base items-center"><Link href="/" className="font-medium">Home</Link><Link href="/about" className="font-medium">About</Link><Link href="/contact" className="font-medium">Contact</Link><Link href="/privacy" className="font-medium">Privacy</Link><CurrencySelector /><Link href="/#download-app" className="bg-brand-600 text-white font-bold rounded-full px-4 py-2">Download App</Link></nav>
      </div>
      <nav aria-label="Categories" className="border-t bg-brand-50"><div className="max-w-6xl mx-auto px-4 py-2 flex gap-2 overflow-x-auto cat-strip">{categories.map(cat => <Link key={cat.slug} href={`/category/${cat.slug}`} className="flex items-center gap-2 shrink-0 bg-white border rounded-full px-4 py-2 text-sm font-bold hover:border-brand-500"><span className="w-3 h-3 rounded-full" style={{ backgroundColor: cat.color }} />{cat.name}</Link>)}</div></nav>
      </header>
      <main className="min-h-screen">{children}</main>
      <footer className="border-t mt-12 bg-slate-50"><div className="max-w-6xl mx-auto px-4 py-8 text-sm text-slate-600">
        <p className="font-bold text-slate-900 text-base">EasyCalc</p><p className="mt-2">Free calculators for daily life — results are estimates so check important numbers with a professional</p>
        <p className="mt-4"><Link href="/about">About</Link> · <Link href="/contact">Contact</Link> · <Link href="/privacy">Privacy</Link></p>
      </div></footer>
    </body></html>
  );
}
