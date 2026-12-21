import { directory } from '#lib/server/docs.js';

export const prerender = true;
export const GET = ({ url }) => new Response(directory(url.origin, 'index.md'));
