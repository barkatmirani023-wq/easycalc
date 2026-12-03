import type { MetadataRoute } from 'next';
import { calculators } from '../lib/calculators';
import { categories } from '../lib/categories';
export default function sitemap(): MetadataRoute.Sitemap {
  const base = 'https://easycalc-six.vercel.app';
  const pages: MetadataRoute.Sitemap = [{ url: base, lastModified: new Date() }, { url: `${base}/about`, lastModified: new Date() }, { url: `${base}/contact`, lastModified: new Date() }, { url: `${base}/privacy`, lastModified: new Date() }];
  for (const c of categories) pages.push({ url: `${base}/category/${c.slug}`, lastModified: new Date() });
  for (const c of calculators) pages.push({ url: `${base}/${c.slug}`, lastModified: new Date() });
  return pages;
}
