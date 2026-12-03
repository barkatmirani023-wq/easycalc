# EasyCalc

EasyCalc is a fast and simple calculator site with 290 free calculators • Finance • math • health • construction • business • dates • units • science • everyday life • crypto • travel • All calculations run in your browser • No signup • No ads clutter

Live site (expected free URL): https://easycalc.vercel.app
If that name is taken Vercel will offer a similar name like easycalc-xyz.vercel.app • Pick the free name shown at import time and update the URL in `src/app/layout.tsx` • `src/app/sitemap.ts` • `src/app/robots.ts`

## What is inside

- Next.js 14 App Router with TypeScript and Tailwind CSS
- One generic calculator engine in `src/lib/formulas.ts`
- Data for 290 calculators in `src/lib/calculators.ts`
- Categories • Finance 52 • Math 48 • Health and Fitness 38 • Construction and Home 28 • Business and Profit 28 • Date and Time 18 • Unit Converters 28 • Science 14 • Everyday Life 20 • Crypto and Investment 8 • Travel 8 • Total 290
- Homepage with instant search • popular calculators • category grid • A to Z list
- Calculator pages with SEO metadata • breadcrumb • related calculators • copy result • share • print
- Category pages • About • Contact • Privacy pages
- Dynamic `sitemap.xml` and `robots.txt`
- JSON-LD for WebSite and FAQPage
- Relevant SVG illustrations for every category • the homepage hero • every calculator page via its category image • Images use `next/image` with lazy loading and proper alt text • No external stock photos are used • images load fast and never break

## Run locally

```bash
npm install
npm run dev
```

Open http://localhost:3000

## Test the formulas

```bash
npm test
```

This runs 24 core calculator checks • See `TESTS.md` for expected vs actual results

## Deploy free on Vercel

1. Push this folder to GitHub • Create a new repo called `easycalc` and push:
```bash
git init
git add .
git commit -m "EasyCalc: 290 calculators"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/easycalc.git
git push -u origin main
```
2. Go to https://vercel.com and sign in with GitHub (free plan)
3. Click Add New then Project • Import the `easycalc` repo
4. Vercel detects Next.js • Leave the build settings as they are • Click Deploy
5. Your free site is live at `easycalc.vercel.app` if free • or the name Vercel shows

## Add a custom domain later

1. In Vercel open your project then Settings then Domains
2. Add your domain • for example `easycalc.com`
3. Add the DNS records Vercel shows at your domain registrar
4. Wait for DNS to update • Vercel gives free SSL
5. Update the site URL in `src/app/layout.tsx` • `src/app/sitemap.ts` • `src/app/robots.ts` to your new domain and redeploy

## Add a new calculator

1. Add a row to the spec list in `scripts/gen_data.py`
2. Run `python3 scripts/gen_data.py`
3. If it needs a new formula add a case in `src/lib/formulas.ts` first
4. Run `npm test` and `npm run build`
