<script>
  import { ArrowRight, BookOpen, ChevronRight } from '@lucide/svelte';
  import { topics } from '#lib/navigation.js';

  let { data } = $props();
  const screenshot = '/screenshots/overview.png';
</script>

<svelte:head>
  <title>{data.title}</title>
  <meta name="description" content={data.description} />
</svelte:head>

<section class="flex items-center gap-12 border-b py-8 2xl:gap-15 @4xl:py-12">
  <div class="max-w-152 @4xl:w-2/5 @4xl:min-w-96 @4xl:shrink-0">
    <h1 class="text-3xl text-balance xl:text-4xl">{data.title}</h1>
    <p class="mt-4 mb-6 text-pretty text-neutral-600 sm:text-lg">{data.description}</p>
    <div class="flex flex-wrap gap-2">
      <a class="button primary" href="/install/">Get started <ArrowRight size={16}/></a>
      <a class="button" href="/first-investigation/"><BookOpen class="max-sm:hidden" size={16}/>Your first investigation</a>
    </div>
  </div>
  <a class="-mr-2 hidden min-w-0 cursor-zoom-in xl:-mr-4 2xl:-mr-[clamp(1.5rem,25vw-22.5rem,5.5rem)] @4xl:block" href={screenshot} target="_blank" title="Open full-size screenshot">
    <img class="w-full rounded-t-lg border mask-b-from-84%"
      src={screenshot} loading="lazy" width="1680" height="756"
      alt="Insight’s answer about the Riverside Bridge contract beside the council minutes highlighting the €4.8 million award." />
  </a>
</section>
<article class="has-pre-release-notice">{@html data.html}</article>
<h2 class="mt-8 mb-5 text-2xl">Browse by topic</h2>
<div class="grid gap-4 md:grid-cols-2">
  {#each topics as topic}
    <section class="rounded-lg border bg-white p-5 xl:p-6">
      <h3 class="mb-2 flex items-center gap-2 text-lg"><topic.icon size={18}/>{topic.name}</h3>
      {#each topic.slugs as slug}
        <a class="flex items-center justify-between gap-2 py-2 text-neutral-600" href="/{slug}/">{data.titles[slug]}<ChevronRight class="text-neutral-400" size={16}/></a>
      {/each}
    </section>
  {/each}
</div>
