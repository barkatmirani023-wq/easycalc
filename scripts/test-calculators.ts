import { compute } from '../src/lib/formulas';
import { calculators } from '../src/lib/calculators';
import { categories } from '../src/lib/categories';
import { CURRENCIES, DEFAULT_CURRENCY_CODE, convertCurrency, formatMoney } from '../src/lib/currency';
import { calculatorImage, TOPIC_IMAGES } from '../src/lib/images';
import { existsSync, readFileSync } from 'fs';
import { join } from 'path';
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
// Currency changer: 10 currencies, USD is the default, money results show
// the selected symbol and code, and the static rates table converts.
const currencyChecks: Array<[string, boolean, string]> = [
  ['currency list has 10 currencies', CURRENCIES.length === 10, `got ${CURRENCIES.length}`],
  ['default currency is USD', DEFAULT_CURRENCY_CODE === 'USD', `got ${DEFAULT_CURRENCY_CODE}`],
  ['Mortgage result is $1,199.10 USD by default', formatMoney(1199.10, 'USD') === '$1,199.10 USD', `got ${formatMoney(1199.10, 'USD')}`],
  ['Mortgage result shows Rs and PKR when PKR is selected', formatMoney(1199.10, 'PKR') === 'Rs1,199.10 PKR', `got ${formatMoney(1199.10, 'PKR')}`],
  ['100 USD converts to about 28000 PKR', Math.abs(convertCurrency(100, 'USD', 'PKR') - 28000) < 0.01, `got ${convertCurrency(100, 'USD', 'PKR')}`],
  ['100 USD converts to about 92 EUR', Math.abs(convertCurrency(100, 'USD', 'EUR') - 92) < 0.01, `got ${convertCurrency(100, 'USD', 'EUR')}`],
];
for (const [name, ok, detail] of currencyChecks) {
  if (ok) { pass++; console.log(`PASS | ${name} | ${detail}`); } else { console.log(`FAIL | ${name} | ${detail}`); }
}
// Relevant image per calculator: every calculator resolves to its own
// subtopic illustration, the file exists, and at least 60 distinct
// topic images are in use, so cards and pages do not all share one picture.
const imageSet = new Set(calculators.map((c) => calculatorImage(c)));
let imageBad = 0;
for (const c of calculators) {
  const file = join(process.cwd(), 'public', calculatorImage(c));
  if (!existsSync(file) || !readFileSync(file, 'utf8').startsWith('<svg')) { console.log(`IMAGE  ${c.slug}: missing ${calculatorImage(c)}`); imageBad++; }
}
for (const topic of TOPIC_IMAGES) {
  const file = join(process.cwd(), 'public', 'images', 'topics', `${topic}.svg`);
  if (!existsSync(file)) { console.log(`IMAGE  topic file missing: ${topic}`); imageBad++; }
}
const imageOk = imageBad === 0 && imageSet.size >= 60;
if (imageOk) { pass++; console.log(`PASS | relevant image per calculator | ${imageSet.size} distinct images for ${calculators.length} calculators`); } else { console.log(`FAIL | relevant image per calculator | ${imageSet.size} distinct images, ${imageBad} bad files`); }
const totalChecks = cases.length + 1 + currencyChecks.length + 1;
console.log(`\nCalculators in data: ${calculators.length}`);
console.log(`Tests: ${pass}/${totalChecks} passed`);
if (pass !== totalChecks) process.exit(1);
