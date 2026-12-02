import type { Metadata } from 'next';
export const metadata: Metadata = { title: 'Privacy Policy - EasyCalc', description: 'EasyCalc privacy policy. Calculations run in your browser.' };
export default function Privacy(){ return <div className="max-w-3xl mx-auto px-4 py-10"><h1 className="text-3xl font-bold">Privacy Policy</h1><p className="mt-4">EasyCalc does not ask you to sign up. Calculations run in your browser. We do not store the numbers you type.</p><p className="mt-4">If you contact us by email, we use your message only to reply.</p></div>; }
