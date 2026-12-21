import { BookOpen, Files, Folder, MessagesSquare, ShieldCheck } from '@lucide/svelte';

export const topics = [
  { name: 'Collections', icon: Folder, slugs: ['collections', 'sharing', 'sync'] },
  { name: 'Files', icon: Files, slugs: ['import', 'manage-files', 'reader', 'ocr'] },
  { name: 'Research', icon: MessagesSquare, slugs: ['language-model', 'questions', 'activity', 'citations'] },
  { name: 'Privacy and storage', icon: ShieldCheck, slugs: ['local-data', 'model-privacy', 'collaborator-access'] }
];

export const sections = [
  { name: 'Getting started', icon: BookOpen, slugs: ['install', 'first-investigation'] },
  ...topics
];
