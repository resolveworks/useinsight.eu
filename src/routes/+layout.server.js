import { titles } from '#lib/server/docs.js';

export const prerender = true;
export const trailingSlash = 'always';
export const load = () => ({ titles });
