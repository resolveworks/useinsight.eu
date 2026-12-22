<script>
  import './style.css';
  import { page } from '$app/state';
  import { afterNavigate } from '$app/navigation';
  import { ArrowUpRight, Download, House, Menu, X } from '@lucide/svelte';
  import { sections } from '#lib/navigation.js';

  let { data, children } = $props();
  const canonical = $derived(page.url.origin + page.url.pathname);
  let open = $state(false);
  afterNavigate(() => { open = false; });
</script>

<svelte:head>
  <link rel="canonical" href={canonical} />
  <link rel="alternate" type="text/markdown" href="{canonical}index.md" title="Markdown version" />
</svelte:head>

<a href="#content" class="fixed -top-16 left-2 z-40 bg-white p-3 focus:top-2">Skip to content</a>
<header class="sticky top-0 z-30 h-16 border-b bg-white">
  <div class="page-gutters mx-auto flex h-full max-w-screen-2xl items-center gap-2 text-sm font-medium sm:gap-4 md:gap-6 lg:pl-6 xl:pl-7">
    <button class="cursor-pointer lg:hidden" aria-label="Toggle navigation" aria-controls="sidebar" aria-expanded={open} onclick={() => open = !open}>
      {#if open}<X />{:else}<Menu />{/if}
    </button>
    <a class="mr-auto flex items-center gap-2 sm:gap-3" href="/">
      <span class="text-xl font-semibold tracking-tight">Insight</span>
      <span class="rounded-md bg-amber-50 px-2 py-1 text-xs whitespace-nowrap text-amber-900">Pre-release</span>
      <span class="border-l border-neutral-300 pl-3 text-base font-normal text-neutral-600 max-sm:hidden">Docs</span>
    </a>
    <a class="flex shrink-0 items-center gap-2 text-neutral-600 hover:text-neutral-900 max-sm:p-2 max-[400px]:hidden" aria-label="Insight on GitHub" href="https://github.com/resolveworks/insight">
      <img src="/github.svg" width="19" height="19" alt="" />
      <span class="hidden sm:inline">GitHub</span><ArrowUpRight class="-ml-1 hidden sm:block" size={14}/>
    </a>
    <a class="button primary px-3 py-1.5" href="https://github.com/resolveworks/insight/releases/latest">
      <Download size={16}/> <span class="max-[360px]:sr-only">Download <span class="max-sm:hidden">Insight</span></span>
    </a>
  </div>
</header>
<div class="mx-auto flex max-w-screen-2xl">
  <nav id="sidebar" class={{open}} aria-label="Documentation">
    <a class="flex items-center gap-2" href="/" aria-current={!page.params.slug ? 'page' : undefined}><House size={16}/> Overview</a>
    {#each sections as section}
      <section class="mt-3">
        <h2 class="flex items-center gap-2 px-2 py-1.5 tracking-normal"><section.icon size={16}/>{section.name}</h2>
        {#each section.slugs as slug}
          <a href="/{slug}/" aria-current={page.params.slug === slug ? 'page' : undefined}>{data.titles[slug]}</a>
        {/each}
      </section>
    {/each}
  </nav>
  <main id="content" class="page-gutters @container min-w-0 flex-1">
    {@render children()}
    <footer class="mt-12 flex flex-wrap justify-between gap-3 border-t pt-6 pb-8 text-sm text-neutral-600">
      <span>Insight <a href="https://github.com/resolveworks/insight/releases/tag/v0.8.0">v0.8.0</a> · A research project by <a href="https://resolve.works/">Resolve.</a></span>
      <a class="inline-flex items-center gap-1" href="/llms.txt" target="_blank">llms.txt <ArrowUpRight size={14}/></a>
    </footer>
  </main>
</div>
