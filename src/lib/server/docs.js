import { error } from '@sveltejs/kit';
import { Marked, Renderer } from 'marked';
import { sections } from '#lib/navigation.js';

const files = import.meta.glob('/docs/*.md', { eager: true, query: '?raw', import: 'default' });

/** @param {string} slug */
function article(slug) {
  const markdown = files[`/docs/${slug}.md`];
  const [heading, description] = markdown.split('\n\n');
  return { title: heading.slice(2), description, markdown };
}

export const overview = article('index');
const guides = sections.flatMap(({ name, slugs }) =>
  slugs.map(slug => ({ slug, section: name, ...article(slug) }))
);
export const titles = Object.fromEntries(guides.map(({ slug, title }) => [slug, title]));

/** @param {string} slug */
export function guide(slug) {
  const index = guides.findIndex(item => item.slug === slug);
  if (index === -1) error(404, 'Guide not found');
  return { ...guides[index], previous: guides[index - 1]?.slug, next: guides[index + 1]?.slug };
}

/** @param {string} origin */
export function directory(origin, suffix = '') {
  let markdown = overview.markdown;
  for (const { name, slugs } of sections) {
    markdown += `\n## ${name}\n\n`;
    for (const slug of slugs) markdown += `- [${titles[slug]}](${origin}/${slug}/${suffix})\n`;
  }
  return markdown;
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
