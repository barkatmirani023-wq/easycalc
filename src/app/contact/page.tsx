import type { Metadata } from 'next';
export const metadata: Metadata = { title: 'Contact EasyCalc', description: 'Contact EasyCalc with feedback or a calculator request.' };
export default function Contact(){ return <div className="max-w-3xl mx-auto px-4 py-10"><h1 className="text-3xl font-bold">Contact EasyCalc</h1><p className="mt-4 text-lg">Have an idea for a new calculator? Found a mistake? Tell us.</p><p className="mt-4">Email us at hello@easycalc.vercel.app. We read every message.</p></div>; }
