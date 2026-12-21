import { directory, guide } from '#lib/server/docs.js';

export const prerender = true;

export function GET({ params, url }) {
  const body = params.slug ? guide(params.slug).markdown : directory(url.origin);
  return new Response(body, { headers: { 'Content-Type': 'text/markdown; charset=utf-8' } });
}
