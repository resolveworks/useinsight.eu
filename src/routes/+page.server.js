import { overview, render } from '#lib/server/docs.js';

export function load() {
  const { title, description, markdown } = overview;
  const body = markdown.split('\n\n').slice(2).join('\n\n');
  return { title, description, html: render(body).html };
}
