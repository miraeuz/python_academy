/** Typed access to the verified course (built by content/build.py). */
import raw from '../data/course.json';
import practical from '../data/practical.json';
import type { PyFile } from './python.svelte';

export type Block =
  | { t: 'p'; html: string }
  | { t: 'h'; text: string }
  | { t: 'ul'; items: string[] }
  | { t: 'tip'; html: string }
  | { t: 'warn'; html: string }
  | { t: 'table'; rows: string[][] }
  | { t: 'code'; code: string; stdin: string; norun: boolean; lang: string; files: PyFile[]; out?: string; err?: { type: string; msg: string; line: number | null } | null };

interface ExBase { id: string; lv: number; collection?: string; prerequisites?: string[]; focus?: string }
export type QuizMode = 'single' | 'true_false' | 'input' | 'output' | 'multiple' | 'order';
export interface QuizEx extends ExBase {
  kind: 'quiz'; q: string; code: string | null; options: string[]; answer: number; mono: boolean; why: string | null;
  mode?: QuizMode; prompt?: string; statement?: string; truth?: boolean; accepted?: string[];
  answers?: number[]; items?: string[]; validOrders?: number[][]; targetOutput?: string; studyOrder?: number;
  pairs?: { title: string; code: string | null; value: string; sourceId: string; correct: boolean; correctValue: string }[];
}
export interface FuncEx extends ExBase { kind: 'func'; title: string; prompt: string; starter: string; tests: { call: string; expect?: string; raises?: string }[]; solution: string; hint: string | null; name: string; files: PyFile[] }
export interface ProgEx extends ExBase { kind: 'prog'; title: string; prompt: string; starter: string; tests: { stdin: string; expect: string }[]; solution: string; hint: string | null; files: PyFile[] }
export interface LinkEx extends ExBase { kind: 'link'; site: string; siteName: string; title: string; url: string; note: string | null }
export type Exercise = QuizEx | FuncEx | ProgEx | LinkEx;
export type CodeEx = FuncEx | ProgEx;

export interface Topic { id: string; slug: string; title: string; short: string; mins: number; level: number; blocks: Block[]; ex: Exercise[] }
export interface Section { num: number; title: string; short: string; emoji: string; topics: Topic[] }

export const course = raw as unknown as { sections: Section[]; totals: Record<string, number> };
export const sections = course.sections;
// Keep the original 20 lesson exercises + practical tasks at their old indices.
// Added format questions go at the end; Topic presents their studyOrder separately.
// This preserves saved.last.ex as well as all ID-based progress from older releases.
const formatAdditions = new Map<string, Exercise[]>();
for (const topic of sections.flatMap(s => s.topics)) {
  formatAdditions.set(topic.id, topic.ex.filter(e => e.collection === 'quiz-formats-v1'));
  topic.ex = topic.ex.filter(e => e.collection !== 'quiz-formats-v1');
}
// Stable new IDs preserve all original progress and avoid double XP on review.
for (const task of practical) {
 const topic = sections.flatMap(s => s.topics).find(t => t.id === task.topic);
 if (topic && !topic.ex.some(e => e.id === task.id)) topic.ex.push(task as unknown as Exercise);
}
for (const topic of sections.flatMap(s => s.topics)) topic.ex.push(...(formatAdditions.get(topic.id) ?? []));
course.totals.ex += practical.length;
for (const task of practical) course.totals[task.kind] = (course.totals[task.kind] || 0) + 1;
export const allTopics: Topic[] = sections.flatMap((s) => s.topics);
export const topicById = new Map(allTopics.map((t) => [t.id, t]));
export const sectionOf = (topicId: string) => sections.find((s) => s.num === Number(topicId.split('.')[0]))!;
export const totalExercises = allTopics.reduce((n, t) => n + t.ex.length, 0);

export function neighbours(topicId: string): { prev: Topic | null; next: Topic | null } {
  const i = allTopics.findIndex((t) => t.id === topicId);
  return { prev: allTopics[i - 1] ?? null, next: allTopics[i + 1] ?? null };
}

/** Difficulty band per section — the course climbs from beginner to confident. */
export const BANDS: Record<number, { label: string; tone: 'turq' | 'lapis' | 'gold' | 'rose' }> = {
  2: { label: 'Boshlangʻich', tone: 'turq' },
  3: { label: 'Boshlangʻich', tone: 'turq' },
  4: { label: 'Asosiy', tone: 'lapis' },
  5: { label: 'Oʻrta', tone: 'lapis' },
  6: { label: 'Oʻrta+', tone: 'gold' },
  7: { label: 'Ilgʻor', tone: 'rose' },
  8: { label: 'Ilgʻor', tone: 'rose' },
  9: { label: 'Ilgʻor', tone: 'rose' },
  10: { label: 'Amaliy', tone: 'turq' },
  11: { label: 'Amaliy', tone: 'turq' },
  12: { label: 'Professional', tone: 'gold' },
  13: { label: 'Professional', tone: 'gold' },
  14: { label: 'Amaliyot', tone: 'rose' },
};

/** Fallback so a newly added section never breaks the UI before it gets a band. */
export const bandOf = (num: number) => BANDS[num] ?? { label: 'Yangi', tone: 'lapis' as const };

/** Human label for a lesson code block's language. */
export const LANG_LABEL: Record<string, string> = {
  py: '🐍 Python',
  bash: '⌘ Terminal',
  text: '▤ Matn',
  html: '◇ HTML shablon',
  toml: '⚙ TOML',
  ini: '⚙ Sozlama',
  json: '{ } JSON',
  sql: '⛁ SQL',
};

/** Editor mode for a file name: Python files get highlighting, the rest are plain text. */
export const langOfFile = (name: string) => (name.endsWith('.py') ? 'py' : 'text');

export const KIND_LABEL: Record<Exercise['kind'], string> = {
  quiz: 'Savol',
  func: 'Funksiya',
  prog: 'Dastur',
  link: 'Online masala',
};

/** XP for solving an exercise, by kind and difficulty. */
export function xpFor(e: Exercise): number {
  if (e.kind === 'quiz') return 5 + 5 * e.lv;
  if (e.kind === 'link') return 25;
  return 10 + 10 * e.lv;
}

export function exTitle(e: Exercise): string {
  if (e.kind === 'quiz') return e.code ? 'Natijani toping' : 'Savol';
  return e.title;
}

export const plain = (html: string) => html.replace(/<[^>]+>/g, '').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');

/** A cumulative study session contains current-topic tasks plus earlier review.
 * Reused tasks retain their ID, draft and XP; never presented as new questions.
 * Early topics remain shorter rather than introducing unlearned prerequisites.
 */
export function practicePlan(topicId: string): { ex: CodeEx; topic: Topic }[] {
 const at = allTopics.findIndex(t => t.id === topicId);
 if (at < 0) return [];
 const current = allTopics[at];
 const coding = (t: Topic) => t.ex.filter((e): e is CodeEx => e.kind === 'prog' || e.kind === 'func').map(ex => ({ex,topic:t}));
 const chosen = coding(current);
 const previous = allTopics.slice(0,at).reverse().map(coding);
 let round=0;
 while(chosen.length<50 && previous.some(x=>x.length>round)) {
  for(const group of previous) { if(group[round] && chosen.length<50) chosen.push(group[round]); }
  round++;
 }
 return chosen.slice(0,50);
}
