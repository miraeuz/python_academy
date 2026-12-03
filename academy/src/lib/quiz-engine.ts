import type { QuizEx, QuizMode } from './course';
export interface QuizResponse { selected: number[]; text: string; order: number[] }
export const MODE_LABEL: Record<QuizMode, string> = {
  single: 'Bitta javob', true_false: 'Rost yoki yolgʻon', input: 'Qisqa javob',
  output: 'Natijani yozish', multiple: 'Bir nechta javob', order: 'Toʻgʻri tartib',
};
export const modeOf = (ex: QuizEx): QuizMode => ex.mode ?? 'single';
export function emptyResponse(ex: QuizEx): QuizResponse {
  return { selected: [], text: '', order: (ex.items ?? []).map((_, i) => i) };
}
const permutation = (a: number[], size: number) => a.length === size && new Set(a).size === size && a.every(i => Number.isInteger(i) && i >= 0 && i < size);
export function validResponse(ex: QuizEx, value: unknown): value is QuizResponse {
  if (!value || typeof value !== 'object') return false;
  const r = value as QuizResponse;
  const count = modeOf(ex) === 'true_false' ? 2 : ex.options.length;
  return Array.isArray(r.selected) && r.selected.every(i => Number.isInteger(i) && i >= 0 && i < count)
    && new Set(r.selected).size === r.selected.length && typeof r.text === 'string' && r.text.length <= 20000
    && Array.isArray(r.order) && permutation(r.order, ex.items?.length ?? 0);
}
export function readyToCheck(ex: QuizEx, r: QuizResponse): boolean {
  if (!validResponse(ex, r)) return false;
  const mode = modeOf(ex);
  if (mode === 'input' || mode === 'output') return r.text.length > 0;
  if (mode === 'order') return r.order.length > 1;
  return mode === 'multiple' ? r.selected.length > 0 : r.selected.length === 1;
}
// Normalize line endings, preserving every meaningful space and blank line.
export const normalizeOutput = (s: string) => s.replace(/\r\n?/g, '\n');
export function gradeQuiz(ex: QuizEx, r: QuizResponse): boolean {
  if (!readyToCheck(ex, r)) return false;
  switch (modeOf(ex)) {
    case 'multiple': return r.selected.length === ex.answers?.length && r.selected.every(i => ex.answers!.includes(i));
    case 'true_false': return r.selected[0] === (ex.truth ? 0 : 1);
    case 'input': return (ex.accepted ?? []).includes(r.text.trim());
    case 'output': return (ex.accepted ?? []).some(a => {
      const value = normalizeOutput(r.text), canonical = normalizeOutput(a);
      return value === canonical || value === canonical + '\n';
    });
    case 'order': return (ex.validOrders ?? []).some(a => a.length === r.order.length && a.every((v, i) => v === r.order[i]));
    default: return r.selected[0] === ex.answer;
  }
}
export function correctResponse(ex: QuizEx): QuizResponse {
  const r = emptyResponse(ex);
  switch (modeOf(ex)) {
    case 'multiple': r.selected = [...(ex.answers ?? [])]; break;
    case 'true_false': r.selected = [ex.truth ? 0 : 1]; break;
    case 'input': case 'output': r.text = ex.accepted?.[0] ?? ''; break;
    case 'order': r.order = [...(ex.validOrders?.[0] ?? [])]; break;
    default: r.selected = [ex.answer];
  }
  return r;
}
export function readQuizDraft(ex: QuizEx, raw?: string): QuizResponse {
  try {
    const parsed = JSON.parse(raw ?? 'null');
    if (parsed?.v === 1 && parsed.mode === modeOf(ex) && validResponse(ex, parsed.response)) return parsed.response;
  } catch { /* malformed or old local draft */ }
  return emptyResponse(ex);
}
