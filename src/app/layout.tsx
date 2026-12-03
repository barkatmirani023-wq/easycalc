import type { Metadata } from 'next';
import Link from 'next/link';
import './globals.css';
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
      <header className="border-b bg-white sticky top-0 z-10"><div className="max-w-6xl mx-auto px-4 py-3 flex items-center justify-between">
        <Link href="/" className="text-2xl font-bold text-brand-600">EasyCalc</Link>
        <nav className="flex gap-4 text-sm items-center"><Link href="/">Home</Link><Link href="/about">About</Link><Link href="/contact">Contact</Link><Link href="/privacy">Privacy</Link><Link href="/#download-app" className="bg-brand-600 text-white font-bold rounded-full px-3 py-1">Download App</Link></nav>
      </div></header>
      <main className="min-h-screen">{children}</main>
      <footer className="border-t mt-12"><div className="max-w-6xl mx-auto px-4 py-8 text-sm text-slate-600">
        <p className="font-bold text-slate-900 text-base">EasyCalc</p><p className="mt-2">Free calculators for daily life — results are estimates so check important numbers with a professional</p>
        <p className="mt-4"><Link href="/about">About</Link> · <Link href="/contact">Contact</Link> · <Link href="/privacy">Privacy</Link></p>
      </div></footer>
    </body></html>
  );
}
