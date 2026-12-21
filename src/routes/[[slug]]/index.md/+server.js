import { article, directory, entries } from '#lib/server/docs.js';

export { entries };
export const prerender = true;

export function GET({ params }) {
  const body = params.slug ? article(params.slug).markdown : directory();
  return new Response(body, { headers: { 'Content-Type': 'text/markdown; charset=utf-8' } });
}
