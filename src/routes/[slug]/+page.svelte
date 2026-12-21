<script>
  import { ArrowLeft, ArrowRight, ChevronRight, FileText } from '@lucide/svelte';

  let { data } = $props();
</script>

<svelte:head>
  <title>{data.title} · Insight documentation</title>
  <meta name="description" content={data.description} />
</svelte:head>

<div class="mx-auto grid max-w-3xl gap-12 pt-8 lg:pt-12 xl:max-w-none xl:grid-cols-[minmax(0,1fr)_12rem] 2xl:gap-20">
  <div class="min-w-0">
    <div class="flex items-center gap-2 text-sm text-neutral-600"><a href="/">Docs</a><ChevronRight size={14}/>{data.section}</div>
    <article class={{ 'has-pre-release-notice': data.slug === 'install' }}>{@html data.html}</article>
    <nav class="mt-12 flex justify-between gap-6 wrap-anywhere border-t pt-6 text-sm font-medium" aria-label="Adjacent guides">
      {#if data.previous}
        <a class="flex items-center gap-2" href="/{data.previous}/"><ArrowLeft size={16}/>{data.titles[data.previous]}</a>
      {:else}
        <a class="flex items-center gap-2" href="/"><ArrowLeft size={16}/>Overview</a>
      {/if}
      {#if data.next}
        <a class="flex items-center gap-2 text-right" href="/{data.next}/">{data.titles[data.next]}<ArrowRight size={16}/></a>
      {/if}
    </nav>
  </div>
  <aside class="self-start text-sm text-neutral-600 xl:sticky xl:top-28">
    <nav class="mb-5 hidden space-y-3 border-b pb-5 xl:block" aria-label="On this page">
      <h2 class="tracking-normal text-neutral-800">On this page</h2>
      {#each data.outline as heading}
        <a class="block" href="#{heading.id}">{heading.title}</a>
      {/each}
    </nav>
    <a class="inline-flex items-center gap-2" href="index.md" target="_blank"><FileText size={16}/> View Markdown</a>
  </aside>
</div>
