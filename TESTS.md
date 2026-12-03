# EasyCalc Tests

Run with: `npm test` (tsx scripts/test-calculators.ts)
Result on 2 Dec 2026 • 24/24 passed • Calculators in data 290

## Core formula checks (expected vs actual)

| Calculator | Expected | Actual | Result |
|---|---|---|---|
| Mortgage PMT ($200,000 • 6% • 30y) | 1199.10 | 1199.10 | PASS |
| Compound interest ($1,000 • 5% • 5y • monthly) | 1283.36 | 1283.36 | PASS |
| Simple interest ($1,000 • 5% • 3y) | 150.00 | 150.00 | PASS |
| BMI (70 kg • 175 cm) | 22.86 | 22.86 | PASS |
| Percent of (200 • 15%) | 30.00 | 30.00 | PASS |
| Percent change (100 to 120) | 20.00 | 20.00 | PASS |
| Discount ($100 • 20%) | 80.00 | 80.00 | PASS |
| Tip total ($50 • 15%) | 57.50 | 57.50 | PASS |
| Area of circle (r=5) | 78.54 | 78.54 | PASS |
| Area rectangle (10 x 6) | 60.00 | 60.00 | PASS |
| Volume sphere (r=5) | 523.60 | 523.60 | PASS |
| Future value ($1,000 • 5% • 10y) | 1628.89 | 1628.89 | PASS |
| ROI ($1,000 cost • $1,300 gain) | 30.00% | 30.00% | PASS |
| BMR male (70 kg • 175 cm • 30y) | 1648.75 | 1648.75 | PASS |
| Pythagorean (3, 4) | 5.00 | 5.00 | PASS |
| Speed (120 in 2h) | 60.00 | 60.00 | PASS |
| Square root (144) | 12.00 | 12.00 | PASS |
| Meters to feet (10 m) | 32.81 | 32.81 | PASS |
| Celsius to Fahrenheit (25C) | 77.00 | 77.00 | PASS |
| Fuel cost (300 km • 8/100km • $1.50) | 36.00 | 36.00 | PASS |
| Profit margin ($10,000 • $7,000) | 30.00% | 30.00% | PASS |
| Tax ($50,000 • 20%) | 10000.00 | 10000.00 | PASS |
| Salary hourly ($20 • 40h/week) | 41600.00 | 41600.00 | PASS |
| Circumference (r=5) | 31.42 | 31.42 | PASS |

## Formulas used

- Mortgage / loan: PMT = P x r / (1 - (1 + r)^-n), monthly rate = annual rate / 12.
- Compound interest: A = P x (1 + r/n)^(n x t).
- BMI: weight kg / height in metres squared.
- BMR: Mifflin-St Jeor. Male: 10w + 6.25h - 5a + 5. Female: 10w + 6.25h - 5a - 161.
- Body fat: US Navy method with log10 of waist, neck, hip and height.
- All other formulas are the standard textbook formulas in `src/lib/formulas.ts`.

## Notes

- Age uses the current date at run time • its exact day count changes by day • That is expected
- Add days returns a date string • not a number
- No formula was guessed • Where a calculator is a simple variation (for example car loan vs auto loan) it reuses the same standard loan formula with its own labels
- Build • `npm run build` passes • 310 static pages generated (290 calculators + 11 categories + home • about • contact • privacy • robots • sitemap)
