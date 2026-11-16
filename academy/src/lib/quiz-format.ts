export function hasWhitespaceChoices(options: string[]) {
  return new Set(options.map(option => option.trim())).size < options.length;
}

export function quizOption(value: string, options: string[]) {
  if (!value.length) return '(boʻsh natija)';
  if (!hasWhitespaceChoices(options)) return value;
  return value.replace(/ /g, '␠').replace(/\n/g, '↵').replace(/\t/g, '⇥');
}
