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
  const screenshot = '/screenshots/overview.png';
</script>

<svelte:head>
  <title>{data.title}{page.params.slug ? ' · Insight documentation' : ''}</title>
  <meta name="description" content={data.description} />
  <link rel="canonical" href={canonical} />
  <link rel="alternate" type="text/markdown" href="{canonical}index.md" title="Markdown version" />
</svelte:head>

{#if group}
  <div class="mx-auto grid max-w-3xl gap-12 pt-8 lg:pt-12 xl:max-w-none xl:grid-cols-[minmax(0,1fr)_12rem] 2xl:gap-20">
    <div class="min-w-0">
      <div class="flex items-center gap-2 text-sm text-neutral-600"><a href="/">Docs</a><ChevronRight size={14}/>{group.name}</div>
      <article>{@html data.html}</article>
      <nav class="mt-12 flex justify-between gap-6 wrap-anywhere border-t pt-6 text-sm font-medium" aria-label="Adjacent guides">
        {const previous = $derived(guides[index-1])}
        {const next = $derived(guides[index+1])}
        <a class="flex items-center gap-2" href={previous?.href ?? '/'}><ArrowLeft size={16}/>{previous?.title ?? 'Overview'}</a>
        {#if next}<a class="flex items-center gap-2 text-right" href={next.href}>{next.title}<ArrowRight size={16}/></a>{/if}
      </nav>
    </div>
    <aside class="self-start text-sm text-neutral-600 xl:sticky xl:top-28">
      <nav class="mb-5 hidden space-y-3 border-b pb-5 xl:block" aria-label="On this page">
        <h2 class="tracking-normal text-neutral-800">On this page</h2>
        {#each data.outline as heading}
          <a class="block" href="#{heading.id}">{heading.title}</a>
        {/each}
      </nav>
      <a class="inline-flex items-center gap-2" href="{href}index.md" target="_blank"><FileText size={16}/> View Markdown</a>
    </aside>
  </div>
{:else}
  <section class="flex flex-col items-center gap-6 border-b py-8 text-center md:flex-row md:text-left">
    <div class="md:w-2/5 md:min-w-90 md:shrink-0 xl:min-w-96">
      <h1 class="text-3xl text-balance xl:text-4xl">{data.title}</h1>
      <p class="mt-4 mb-6 max-w-lg text-pretty text-neutral-600 sm:text-lg">{data.description}</p>
      <div class="flex flex-wrap justify-center gap-2 md:justify-start">
        <a class="button primary" href="/install/">Get started <ArrowRight size={16}/></a>
        <a class="button" href="/first-investigation/"><BookOpen class="max-sm:hidden" size={16}/>Your first investigation</a>
      </div>
    </div>
    <a class="min-w-0 cursor-zoom-in" href={screenshot} target="_blank" title="Open full-size screenshot">
      <img class="w-full rounded-t-lg border mask-b-from-84%"
        src={screenshot} width="1680" height="756"
        alt="Insight’s answer about the Riverside Bridge contract beside the council minutes highlighting the €4.8 million award." />
    </a>
  </section>
  <h2 class="mt-8 mb-5 text-2xl">Browse by topic</h2>
  <div class="grid gap-4 md:grid-cols-2">
    {#each data.groups.slice(1) as topic, i}
      {const Icon = $derived(icons[i])}
      <section class="rounded-lg border bg-white p-5 xl:p-6">
        <h3 class="mb-2 flex items-center gap-2 text-lg"><Icon size={18}/>{topic.name}</h3>
        {#each topic.links as link}
          <a class="flex items-center justify-between gap-2 py-2 text-neutral-600" href={link.href}>{link.title}<ChevronRight class="text-neutral-400" size={16}/></a>
        {/each}
      </section>
    {/each}
  </div>
{/if}
