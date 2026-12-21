<script>
  import '@fontsource-variable/inter';
  import './style.css';
  import { page } from '$app/state';
  import { afterNavigate } from '$app/navigation';
  import { ArrowUpRight, BookOpen, Download, Files, Folder, House, Menu, MessagesSquare, ShieldCheck, X } from '@lucide/svelte';

  let { data, children } = $props();
  const icons = [BookOpen, Folder, Files, MessagesSquare, ShieldCheck];
  let open = $state(false);
  afterNavigate(() => { open = false; });
</script>

<a class="skip" href="#content">Skip to content</a>
<header class="bar">
  <div class="bar-inner">
    <button class="mobile" aria-label="Toggle navigation" aria-controls="sidebar" aria-expanded={open} onclick={() => open = !open}>
      {#if open}<X />{:else}<Menu />{/if}
    </button>
    <a class="brand" href="/"><img src="/insight.svg" width="37" height="37" alt="" />Insight</a>
    <span class="brand-label">Docs</span>
    <a class="github" aria-label="Insight on GitHub" href="https://github.com/resolveworks/insight">
      <svg width="19" height="19" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 .5a12 12 0 0 0-3.79 23.39c.6.11.82-.26.82-.58v-2.23c-3.34.72-4.04-1.42-4.04-1.42-.55-1.39-1.34-1.76-1.34-1.76-1.09-.75.08-.73.08-.73 1.21.09 1.84 1.24 1.84 1.24 1.07 1.84 2.81 1.31 3.49 1 .11-.78.42-1.31.76-1.61-2.67-.3-5.48-1.34-5.48-5.94 0-1.32.47-2.39 1.24-3.23-.13-.3-.54-1.52.11-3.18 0 0 1.01-.32 3.3 1.23a11.49 11.49 0 0 1 6 0c2.29-1.55 3.3-1.23 3.3-1.23.65 1.66.24 2.88.12 3.18.77.84 1.23 1.91 1.23 3.23 0 4.62-2.81 5.63-5.49 5.93.43.38.82 1.11.82 2.24v3.28c0 .32.22.7.83.58A12 12 0 0 0 12 .5Z"/></svg>
      <span>GitHub</span><ArrowUpRight size={14}/>
    </a>
    <a class="primary download" href="https://github.com/resolveworks/insight/releases/latest"><Download size={17}/> Download<span>Insight</span></a>
  </div>
</header>
<div class="shell">
  <nav id="sidebar" class={{open}} aria-label="Documentation">
    <a class="overview" href="/" aria-current={!page.params.slug ? 'page' : undefined}><House size={17}/> Overview</a>
    {#each data.groups as group, i}
      {const Icon = $derived(icons[i])}
      <section>
        <h2><Icon size={17}/>{group.name}</h2>
        {#each group.links as link}
          <a href={link.href} aria-current={page.url.pathname === link.href ? 'page' : undefined}>{link.title}</a>
        {/each}
      </section>
    {/each}
  </nav>
  <main id="content">
    {@render children()}
    <footer>
      <span>Insight <a href="https://github.com/resolveworks/insight/releases/tag/v0.7.0">v0.7.0</a> · A research project by <a href="https://resolve.works/">Resolve.</a></span>
      <a href="/llms.txt" target="_blank">llms.txt <ArrowUpRight size={14}/></a>
    </footer>
  </main>
</div>
