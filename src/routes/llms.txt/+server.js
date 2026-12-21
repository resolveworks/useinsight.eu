import { directory } from '#lib/server/docs.js';

export const prerender = true;
export const GET = () => new Response(directory('index.md'));
