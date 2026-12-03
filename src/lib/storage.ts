// Tiny localStorage helpers for favorites, recent calculators, most-used counts
// and a simple history of recent calculations. No signup, no backend.
export interface HistoryEntry { slug: string; name: string; result: string; at: number }

import { DEFAULT_CURRENCY_CODE, isCurrencyCode } from './currency';

const CURRENCY_KEY = 'easycalc:currency';
const FAV_KEY = 'easycalc:favorites';
const RECENT_KEY = 'easycalc:recent';
const HISTORY_KEY = 'easycalc:history';
const USAGE_KEY = 'easycalc:usage';

function read<T>(key: string, fallback: T): T {
  if (typeof window === 'undefined') return fallback;
  try {
    const raw = window.localStorage.getItem(key);
    return raw ? (JSON.parse(raw) as T) : fallback;
  } catch { return fallback; }
}
function write(key: string, value: unknown) {
  if (typeof window === 'undefined') return;
  try {
    window.localStorage.setItem(key, JSON.stringify(value));
    window.dispatchEvent(new Event('easycalc:changed'));
  } catch { /* storage full or blocked — stay silent */ }
}
function readSlugs(key: string): string[] {
  const v = read<unknown>(key, []);
  return Array.isArray(v) ? v.filter((x): x is string => typeof x === 'string') : [];
}

export function getFavorites(): string[] { return readSlugs(FAV_KEY); }
export function isFavorite(slug: string): boolean { return getFavorites().includes(slug); }
export function toggleFavorite(slug: string): boolean {
  const favs = getFavorites();
  const next = favs.includes(slug) ? favs.filter(s => s !== slug) : [slug, ...favs];
  write(FAV_KEY, next.slice(0, 30));
  return next.includes(slug);
}
export function getRecent(): string[] { return readSlugs(RECENT_KEY); }
export function getUsage(): Record<string, number> { return read<Record<string, number>>(USAGE_KEY, {}); }
export function recordVisit(slug: string) {
  const recent = [slug, ...getRecent().filter(s => s !== slug)].slice(0, 12);
  write(RECENT_KEY, recent);
  const usage = getUsage();
  usage[slug] = (usage[slug] || 0) + 1;
  write(USAGE_KEY, usage);
}
export function mostUsed(limit = 6): string[] {
  return Object.entries(getUsage()).sort((a, b) => b[1] - a[1]).slice(0, limit).map(([s]) => s);
}
export function getHistory(): HistoryEntry[] {
  const v = read<unknown>(HISTORY_KEY, []);
  return Array.isArray(v) ? (v as HistoryEntry[]).filter(e => e && typeof e.slug === 'string') : [];
}
export function pushHistory(entry: HistoryEntry) {
  const prev = getHistory();
  if (prev[0] && prev[0].slug === entry.slug && prev[0].result === entry.result) return;
  write(HISTORY_KEY, [entry, ...prev].slice(0, 8));
}
export function clearHistory() { write(HISTORY_KEY, []); }

// Currency choice, saved on this device. USD is the default.
export function getCurrencyCode(): string {
  if (typeof window === 'undefined') return DEFAULT_CURRENCY_CODE;
  try {
    const raw = window.localStorage.getItem(CURRENCY_KEY);
    return raw && isCurrencyCode(raw) ? raw : DEFAULT_CURRENCY_CODE;
  } catch { return DEFAULT_CURRENCY_CODE; }
}
export function setCurrencyCode(code: string) {
  if (!isCurrencyCode(code)) return;
  if (typeof window === 'undefined') return;
  try {
    window.localStorage.setItem(CURRENCY_KEY, code);
    window.dispatchEvent(new Event('easycalc:currency'));
    window.dispatchEvent(new Event('easycalc:changed'));
  } catch { /* storage blocked — stay silent */ }
}
