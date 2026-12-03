import { compute } from '../src/lib/formulas';
import { calculators } from '../src/lib/calculators';
import { categories } from '../src/lib/categories';
type Case = { name: string; kind: string; values: Record<string, number | string>; params?: Record<string, number | string>; key: string; expected: number; tol: number };
const cases: Case[] = [
  { name: 'Mortgage PMT', kind: 'loan-payment', values: { principal: 200000, rate: 6, years: 30 }, key: 'monthly', expected: 1199.10, tol: 1 },
  { name: 'Compound interest', kind: 'compound-interest', values: { principal: 1000, rate: 5, years: 5, compounds: 12 }, key: 'total', expected: 1283.36, tol: 1 },
  { name: 'Simple interest', kind: 'simple-interest', values: { principal: 1000, rate: 5, years: 3 }, key: 'interest', expected: 150, tol: 0.01 },
  { name: 'BMI', kind: 'bmi', values: { weight: 70, height: 175 }, key: 'result', expected: 22.86, tol: 0.05 },
  { name: 'Percent of', kind: 'percent-of', values: { value: 200, percent: 15 }, key: 'result', expected: 30, tol: 0.01 },
  { name: 'Percent change', kind: 'percent-change', values: { oldValue: 100, newValue: 120 }, key: 'result', expected: 20, tol: 0.01 },
  { name: 'Discount', kind: 'discount', values: { price: 100, discountPercent: 20 }, key: 'result', expected: 80, tol: 0.01 },
  { name: 'Tip total', kind: 'tip', values: { bill: 50, tipPercent: 15, people: 2 }, key: 'total', expected: 57.5, tol: 0.01 },
  { name: 'Area of circle', kind: 'area-circle', values: { radius: 5 }, key: 'result', expected: 78.54, tol: 0.05 },
  { name: 'Area rectangle', kind: 'area-rect', values: { length: 10, width: 6 }, key: 'result', expected: 60, tol: 0.01 },
  { name: 'Volume sphere', kind: 'volume-sphere', values: { radius: 5 }, key: 'result', expected: 523.6, tol: 0.5 },
  { name: 'Future value', kind: 'future-value', values: { principal: 1000, rate: 5, years: 10 }, key: 'total', expected: 1628.89, tol: 1 },
  { name: 'ROI', kind: 'roi', values: { cost: 1000, gain: 1300 }, key: 'result', expected: 30, tol: 0.01 },
  { name: 'BMR male', kind: 'bmr', values: { weight: 70, height: 175, age: 30, gender: 'male' }, key: 'result', expected: 1648.75, tol: 0.5 },
  { name: 'Pythagorean', kind: 'pythagorean', values: { a: 3, b: 4 }, key: 'result', expected: 5, tol: 0.01 },
  { name: 'Speed', kind: 'speed', values: { distance: 120, time: 2 }, key: 'result', expected: 60, tol: 0.01 },
  { name: 'Square root', kind: 'square-root', values: { value: 144 }, key: 'result', expected: 12, tol: 0.01 },
  { name: 'Meters to feet', kind: 'convert-linear', values: { value: 10 }, params: { factor: 3.28084 }, key: 'result', expected: 32.81, tol: 0.05 },
  { name: 'Celsius to Fahrenheit', kind: 'convert-temp-cf', values: { value: 25 }, key: 'result', expected: 77, tol: 0.01 },
  { name: 'Fuel cost', kind: 'fuel-cost', values: { distance: 300, consumption: 8, price: 1.5 }, key: 'result', expected: 36, tol: 0.01 },
  { name: 'Profit margin', kind: 'profit-margin', values: { revenue: 10000, cost: 7000 }, key: 'result', expected: 30, tol: 0.01 },
  { name: 'Tax', kind: 'tax-simple', values: { income: 50000, rate: 20 }, key: 'tax', expected: 10000, tol: 0.01 },
  { name: 'Salary hourly', kind: 'salary-hourly', values: { hourlyRate: 20, hoursPerWeek: 40 }, key: 'annual', expected: 41600, tol: 0.01 },
  { name: 'Circumference', kind: 'circumference', values: { radius: 5 }, key: 'result', expected: 31.42, tol: 0.05 },
];
let pass = 0;
for (const c of cases) {
  const out = compute(c.kind, c.values, c.params || {});
  const actual = Number(out[c.key]);
  const ok = Math.abs(actual - c.expected) <= c.tol;
  if (ok) pass++;
  console.log(`${ok ? 'PASS' : 'FAIL'} | ${c.name} | expected ${c.expected} | actual ${actual}`);
}
// Punctuation audit: visible text has zero comma, dot, hyphen and
// underscore. Only number punctuation is allowed: a decimal dot or a
// thousands comma inside a number (22.86, $1,199.10). Dates are words
// (1 Jan 2026), so an ISO date in visible text is a failure too.
const stripNumbers = (s: string) => s.replace(/\d[\d,]*\.\d+/g, 'NUM').replace(/\d,\d/g, 'NUM');
let punctBad = 0;
for (const c of calculators) {
  const texts = [c.name, c.description, c.example, ...c.inputs.map((i) => i.label), ...c.outputs.map((o) => o.label), ...c.steps, ...c.faqs.flatMap((f) => [f.q, f.a])];
  for (const text of texts) {
    if (/[.,_-]/.test(stripNumbers(text))) { console.log(`PUNCT  ${c.slug}: "${text}"`); punctBad++; }
  }
}
for (const cat of categories) {
  if (/[.,_-]/.test(stripNumbers(cat.description)) || /[.,_-]/.test(stripNumbers(cat.name))) { console.log(`PUNCT  category ${cat.slug}: "${cat.description}"`); punctBad++; }
}
if (punctBad === 0) { pass++; console.log('PASS | visible text has zero comma dot hyphen underscore'); } else { console.log(`FAIL | visible text has zero comma dot hyphen underscore | ${punctBad} texts still have one`); }
const totalChecks = cases.length + 1;
console.log(`\nCalculators in data: ${calculators.length}`);
console.log(`Tests: ${pass}/${totalChecks} passed`);
if (pass !== totalChecks) process.exit(1);
