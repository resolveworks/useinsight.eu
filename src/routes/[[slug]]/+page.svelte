<script>
  import { page } from '$app/state';
  import { ArrowLeft, ArrowRight, BookOpen, ChevronRight, FileText, FolderOpen, MessageSquareText, ShieldCheck } from '@lucide/svelte';

  let { data } = $props();
  const href = $derived(page.url.pathname);
  const canonical = $derived('https://useinsight.eu' + href);
  const guides = $derived(data.groups.flatMap(group => group.links));
  const index = $derived(guides.findIndex(link => link.href === href));
  const group = $derived(data.groups.find(section => section.links.includes(guides[index])));
  const icons = [FolderOpen, FileText, MessageSquareText, ShieldCheck];
</script>

<svelte:head>
  <title>{data.title}{page.params.slug ? ' · Insight documentation' : ''}</title>
  <meta name="description" content={data.description} />
  <link rel="canonical" href={canonical} />
  <link rel="alternate" type="text/markdown" href="{canonical}index.md" title="Markdown version" />
</svelte:head>

{#if group}
  <div class="guide">
    <article>
      <div class="crumb"><a href="/">Docs</a><ChevronRight size={14}/>{group.name}</div>
      {@html data.html}
      <nav class="turn" aria-label="Adjacent guides">
        {const previous = $derived(guides[index-1])}
        {const next = $derived(guides[index+1])}
        <a href={previous?.href ?? '/'}><ArrowLeft size={17}/>{previous?.title ?? 'Overview'}</a>
        {#if next}<a href={next.href}>{next.title}<ArrowRight size={17}/></a>{/if}
      </nav>
    </article>
    <aside>
      <nav aria-label="On this page">
        <h2>On this page</h2>
        {#each data.outline as heading}
          <a href="#{heading.id}">{heading.title}</a>
        {/each}
      </nav>
      <a class="markdown" href="{href}index.md" target="_blank"><FileText size={16}/> View Markdown</a>
    </aside>
  </div>
{:else}
  <section class="hero">
    <div>
      <h1>{data.title}</h1>
      <p>{data.description}</p>
      <div class="actions">
        <a class="primary" href="/install/">Get started <ArrowRight size={17}/></a>
        <a class="secondary" href="/first-investigation/"><BookOpen size={17}/>Your first investigation</a>
      </div>
    </div>
    <img src="/investigation.svg" alt="" width="380" height="280" />
  </section>
  <h2 class="browse">Browse by topic</h2>
  <div class="topics">
    {#each data.groups.slice(1) as topic, i}
      {const Icon = $derived(icons[i])}
      <section>
        <h3><span><Icon size={22} strokeWidth={1.85}/></span>{topic.name}</h3>
        {#each topic.links as link}
          <a href={link.href}>{link.title}<ChevronRight size={16}/></a>
        {/each}
      </section>
    {/each}
  </div>
{/if}
