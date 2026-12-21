import { guide, render } from '#lib/server/docs.js';

export function load({ params }) {
  const { markdown, ...data } = guide(params.slug);
  return { ...data, ...render(markdown) };
}
