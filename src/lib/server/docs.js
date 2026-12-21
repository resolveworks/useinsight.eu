import { error } from '@sveltejs/kit';
import { Marked, Renderer } from 'marked';

const files = import.meta.glob('/docs/*.md', { eager: true, query: '?raw', import: 'default' });
const sections = {
  'Getting started': ['install', 'first-investigation'],
  Collections: ['collections', 'sharing', 'sync'],
  Files: ['import', 'manage-files', 'reader', 'ocr'],
  Research: ['language-model', 'questions', 'activity', 'citations'],
  'Privacy and storage': ['local-data', 'model-privacy', 'collaborator-access']
};

export const entries = () => ['', ...Object.values(sections).flat()].map(slug => ({ slug }));

export function article(slug = '') {
  const markdown = files[`/docs/${slug || 'index'}.md`];
  if (!markdown || slug === 'index') error(404, 'Guide not found');
  const [heading, description] = markdown.split('\n\n');
  return { title: heading.slice(2), description, markdown };
}

export const groups = Object.entries(sections).map(([name, slugs]) => ({
  name,
  links: slugs.map(slug => ({ title: article(slug).title, href: `/${slug}/` }))
}));

export function directory(suffix = '') {
  return article().markdown + groups.map(({ name, links }) =>
    `\n## ${name}\n\n` + links.map(({ title, href }) =>
      `- [${title}](https://useinsight.eu${href}${suffix})\n`).join('')
  ).join('');
}

/** @param {string} markdown */
export function render(markdown) {
  /** @type {{ id: string, title: string }[]} */
  const outline = [];
  const parser = new Marked({ renderer: {
    heading(token) {
      if (token.depth !== 2) return false;
      const id = token.text.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/-$/, '');
      outline.push({ id, title: token.text });
      return `<h2 id="${id}">${this.parser.parseInline(token.tokens)}</h2>`;
    },
    image(token) {
      const image = Renderer.prototype.image.call(this, token)
        .replace('<img ', '<img loading="lazy" width="2400" height="1600" ');
      return `<a class="screenshot" href="${token.href}" target="_blank" title="Open full-size screenshot">${image}</a>`;
    }
  }});
  return { html: parser.parse(markdown, { async: false }), outline };
}
