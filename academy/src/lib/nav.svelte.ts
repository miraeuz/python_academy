/** Tiny in-memory router: the app has a handful of screens and no URLs to share. */
import { app, save } from './store.svelte';

export type Route =
  | { name: 'home' }
  | { name: 'practice' }
  | { name: 'path' }
  | { name: 'review' }
  | { name: 'progress' }
  | { name: 'notebook' }
  | { name: 'library' }
  | { name: 'topic'; id: string; tab: 'dars' | 'mashq'; ex: number }
  | { name: 'playground' }
  | { name: 'exams'; section?: 2 | 3 }
  | { name: 'settings' };

const routeKey = 'academy:exam-route';
function restoreRoute(): Route {
  const value = sessionStorage.getItem(routeKey);
  return value === '2' || value === '3' ? { name: 'exams', section: value === '3' ? 3 : 2 } : { name: 'home' };
}
function remember(r: Route) {
  if (r.name === 'exams') sessionStorage.setItem(routeKey, String(r.section ?? 2));
  else sessionStorage.removeItem(routeKey);
}

export const nav = $state({ route: restoreRoute(), history: [] as Route[], examActive: false });

export function go(r: Route) {
  if (nav.examActive && !confirm('Imtihondan chiqasizmi? Javoblaringiz saqlanadi.')) return;
  nav.examActive = false;
  if (r.name === 'exams' && !r.section) r = { name: 'exams', section: localStorage.getItem('academy:last-exam-section') === '3' ? 3 : 2 };
  nav.history.push(nav.route);
  if (nav.history.length > 40) nav.history.shift();
  remember(r);
  nav.route = r;
  if (r.name === 'topic') {
    app.saved.last = { topic: r.id, tab: r.tab, ex: r.ex };
    save();
  }
  document.querySelector('main')?.scrollTo({ top: 0 });
}

export function openTopic(id: string, tab: 'dars' | 'mashq' = 'dars', ex = 0) {
  go({ name: 'topic', id, tab, ex });
}

export function back() {
  if (nav.examActive && !confirm('Imtihondan chiqasizmi? Javoblaringiz saqlanadi.')) return;
  nav.examActive = false;
  const r = nav.history.pop();
  if (r) { remember(r); nav.route = r; }
}
