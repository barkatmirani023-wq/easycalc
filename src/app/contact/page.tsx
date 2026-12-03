import type { Metadata } from 'next';
import Image from 'next/image';
export const metadata: Metadata = { title: 'Contact EasyCalc', description: 'Contact EasyCalc with feedback or a calculator request' };
export default function Contact(){ return <div className="max-w-3xl mx-auto px-4 py-10"><h1 className="text-4xl font-bold">Contact EasyCalc</h1><p className="mt-4 text-xl text-slate-600">Have an idea for a new calculator? Found a mistake? Tell us</p><Image src="/images/everyday.svg" alt="Everyday calculators illustration" width={800} height={600} loading="lazy" className="rounded-3xl w-full max-w-xl h-56 object-cover border shadow-lg mt-8" /><p className="mt-6 text-lg">We read every message • Tell us in a few words</p></div>; }
