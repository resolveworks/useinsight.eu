import { article, entries, render } from '#lib/server/docs.js';

export { entries };

export function load({ params }) {
  const { title, description, markdown } = article(params.slug);
  return { title, description, ...render(markdown) };
}
