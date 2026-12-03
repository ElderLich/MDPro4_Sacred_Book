<script setup lang="ts">
import { computed, onMounted, onUnmounted, ref, shallowRef, watch } from 'vue';
import { useRouter, withBase } from 'vitepress';

type SearchMode = 'all' | 'cards' | 'text' | 'code';

type ScriptRecord = {
  id: number;
  name: string;
  script: string;
  desc?: string;
  card_type_labels?: string[];
  category_labels?: string[];
  api_calls: string[];
  unresolved_methods?: string[];
  api_links?: Record<string, string>;
  script_constants?: string[];
  script_length: number;
  desc_length: number;
  missing_card_data?: boolean;
};

const resultLimit = ref(200);
const format = ref('standard');
const cardLanguage = ref('');
const router = useRouter();
const query = ref('');
const mode = ref<SearchMode>('all');
const typeFilter = ref('all');
const categoryFilter = ref('all');
const featuredOnly = ref(false);
const expanded = ref(new Set<string>());
const loading = ref(true);
const error = ref('');
// Index entries are immutable after loading; avoid proxies for tens of
// thousands of nested records, function lists and card-text fields.
const records = shallowRef<ScriptRecord[]>([]);
const featuredIds = ref(new Set<number>());

let activeRequest: AbortController | undefined;
let mounted = false;
let restoring = false;
let removeNavigationHook: (() => void) | undefined;

async function loadIndex() {
  activeRequest?.abort();
  const controller = new AbortController();
  activeRequest = controller;
  loading.value = true;
  error.value = '';
  const prefix = format.value === 'rush' ? '/data/rush' : '/data';
  try {
    const [cardsResponse, featuredResponse, constantsResponse] = await Promise.all([
      fetch(withBase(`${prefix}/card-examples.json`), { signal: controller.signal }),
      fetch(withBase(`${prefix}/featured-card-ids.json`), { signal: controller.signal }),
      fetch(withBase(`${prefix}/constant-usage.json`), { signal: controller.signal }),
    ]);
    if (!cardsResponse.ok) {
      throw new Error(`${cardsResponse.status} ${cardsResponse.statusText}`);
    }
    if (!featuredResponse.ok) {
      throw new Error(`${featuredResponse.status} ${featuredResponse.statusText}`);
    }
    if (!constantsResponse.ok) {
      throw new Error(`${constantsResponse.status} ${constantsResponse.statusText}`);
    }

    const loadedRecords: ScriptRecord[] = await cardsResponse.json();
    const recordsById = new Map(loadedRecords.map((record) => [Number(record.id), record]));
    const constantUsage: Record<string, number[]> = await constantsResponse.json();
    for (const [name, ids] of Object.entries(constantUsage)) {
      for (const id of ids) {
        const record = recordsById.get(Number(id));
        if (record) {
          (record.script_constants ||= []).push(name);
        }
      }
    }
    const ids: number[] = await featuredResponse.json();
    if (controller.signal.aborted) return;
    records.value = loadedRecords;
    featuredIds.value = new Set(ids.map(Number));
  } catch (err) {
    if (!controller.signal.aborted) {
      error.value = err instanceof Error ? err.message : String(err);
    }
  } finally {
    if (!controller.signal.aborted) loading.value = false;
  }
}

function restoreLocation() {
  const params = new URLSearchParams(window.location.search);
  const requestedFormat = params.get('format') === 'rush' ? 'rush' : 'standard';
  const needsIndex = !mounted || format.value !== requestedFormat;
  restoring = true;
  format.value = requestedFormat;
  cardLanguage.value = params.get('lang') || '';
  query.value = params.get('q') || '';
  const requestedMode = params.get('mode');
  mode.value = ['cards', 'text', 'code'].includes(requestedMode || '') ? requestedMode as SearchMode : 'all';
  typeFilter.value = params.get('type') || 'all';
  categoryFilter.value = params.get('category') || 'all';
  featuredOnly.value = params.get('featured') === '1';
  restoring = false;
  mounted = true;
  if (needsIndex) void loadIndex();
}

onMounted(() => {
  restoreLocation();
  // VitePress reuses this component for query-only links and history navigation.
  const page = router.route.data.relativePath;
  const previous = router.onAfterRouteChange;
  const priorHook = previous ?? router.onAfterRouteChanged;
  const afterNavigation = async (to: string) => {
    await priorHook?.(to);
    if (mounted && router.route.data.relativePath === page) restoreLocation();
  };
  router.onAfterRouteChange = afterNavigation;
  removeNavigationHook = () => {
    if (router.onAfterRouteChange === afterNavigation) router.onAfterRouteChange = previous;
  };
});
onUnmounted(() => {
  mounted = false;
  activeRequest?.abort();
  removeNavigationHook?.();
});

watch(format, () => {
  if (!mounted || restoring) return;
  clearFilters();
  loadIndex();
}, { flush: 'sync' });

watch([query, mode, format, typeFilter, categoryFilter, featuredOnly], () => {
  resultLimit.value = 200;
  expanded.value.clear();
  if (!mounted) return;
  const url = new URL(window.location.href);
  for (const [key, value] of [
    ['q', query.value], ['mode', mode.value === 'all' ? '' : mode.value],
    ['format', format.value === 'rush' ? 'rush' : ''], ['type', typeFilter.value === 'all' ? '' : typeFilter.value],
    ['category', categoryFilter.value === 'all' ? '' : categoryFilter.value], ['featured', featuredOnly.value ? '1' : ''],
  ]) {
    if (value) url.searchParams.set(key, value);
    else url.searchParams.delete(key);
  }
  if (url.href !== window.location.href) window.history.replaceState(window.history.state, '', url);
});

const normalizedQuery = computed(() => query.value.trim().toLowerCase());
const tokens = computed(() => normalizedQuery.value.split(/\s+/).filter(Boolean));

const functionCounts = computed(() => {
  const counts = new Map<string, number>();
  for (const record of records.value) {
    for (const name of record.api_calls || []) {
      counts.set(name, (counts.get(name) || 0) + 1);
    }
  }
  return Array.from(counts, ([name, count]) => ({ name, count })).sort(
    (a, b) => b.count - a.count || a.name.localeCompare(b.name),
  );
});

const constantCounts = computed(() => {
  const counts = new Map<string, number>();
  for (const record of records.value) {
    for (const name of record.script_constants || []) {
      counts.set(name, (counts.get(name) || 0) + 1);
    }
  }
  return Array.from(counts, ([name, count]) => ({ name, count })).sort(
    (a, b) => b.count - a.count || a.name.localeCompare(b.name),
  );
});

const matchedFunctions = computed(() => {
  const q = normalizedQuery.value;
  const list = q
    ? functionCounts.value.filter((entry) => functionSearchText(entry.name).includes(q))
    : functionCounts.value;
  return list.slice(0, q ? 60 : 30);
});

const matchedConstants = computed(() => {
  const q = normalizedQuery.value;
  if (!q) {
    return [];
  }
  return constantCounts.value
    .filter((entry) => entry.name.toLowerCase().includes(q))
    .slice(0, 60);
});

const featuredCount = computed(() => featuredIds.value.size);
const totalApiCalls = computed(() =>
  records.value.reduce((sum, record) => sum + (record.api_calls?.length || 0), 0),
);

const typeOptions = computed(() => buildOptionCounts((record) => record.card_type_labels || []));
const categoryOptions = computed(() => buildOptionCounts((record) => record.category_labels || []));
const hasActiveFilters = computed(
  () => typeFilter.value !== 'all' || categoryFilter.value !== 'all' || featuredOnly.value,
);

const filteredRecords = computed(() => {
  return records.value.filter((record) => {
    if (featuredOnly.value && !isFeatured(record)) {
      return false;
    }
    if (typeFilter.value !== 'all' && !(record.card_type_labels || []).includes(typeFilter.value)) {
      return false;
    }
    if (categoryFilter.value !== 'all' && !(record.category_labels || []).includes(categoryFilter.value)) {
      return false;
    }
    if (
      mode.value === 'code'
      && !tokens.value.length
      && !(record.api_calls?.length || record.script_constants?.length || 0)
    ) {
      return false;
    }
    return !tokens.value.length || tokens.value.every((token) => recordMatchesToken(record, token));
  });
});

const results = computed(() => {
  const q = normalizedQuery.value;
  return filteredRecords.value.map(record => ({ record, score: recordScore(record, q) }))
    .sort((a, b) => b.score - a.score || a.record.name.localeCompare(b.record.name))
    .slice(0, resultLimit.value)
    .map(hit => hit.record);
});

function setMode(nextMode: SearchMode) {
  mode.value = nextMode;
}

function searchFunction(name: string) {
  query.value = name;
  mode.value = 'code';
}

function searchConstant(name: string) {
  query.value = name;
  mode.value = 'code';
}

function setTypeFilter(label: string) {
  typeFilter.value = label;
}

function setCategoryFilter(label: string) {
  categoryFilter.value = label;
}

function clearFilters() {
  typeFilter.value = 'all';
  categoryFilter.value = 'all';
  featuredOnly.value = false;
}

function recordMatchesToken(record: ScriptRecord, token: string) {
  const cardHaystack = [
    record.id,
    record.name,
    record.script,
    ...(record.card_type_labels || []),
    ...(record.category_labels || []),
  ]
    .join(' ')
    .toLowerCase();
  const textHaystack = (record.desc || '').toLowerCase();
  const functionHaystack = [
    ...(record.api_calls || []).map(functionSearchText),
    ...(record.unresolved_methods || []).map(name => `:${name.toLowerCase()}`),
  ].join(' ');
  const constantHaystack = (record.script_constants || []).join(' ').toLowerCase();

  if (mode.value === 'cards') {
    return cardHaystack.includes(token);
  }
  if (mode.value === 'text') {
    return textHaystack.includes(token);
  }
  if (mode.value === 'code') {
    return functionHaystack.includes(token) || constantHaystack.includes(token);
  }
  return (
    cardHaystack.includes(token)
    || textHaystack.includes(token)
    || functionHaystack.includes(token)
    || constantHaystack.includes(token)
  );
}

function functionSearchText(name: string) {
  return `${name} ${name.replace(/^RushDuel\./, 'RD.').replace(/^Auxiliary\./, 'aux.')}`.toLowerCase();
}

function recordScore(record: ScriptRecord, q: string) {
  if (!q) {
    return record.api_calls?.length || 0;
  }

  const exactFunction = (record.api_calls || []).some((name) => functionSearchText(name).split(' ').includes(q));
  const exactConstant = (record.script_constants || []).some((name) => name.toLowerCase() === q);
  const exactId = String(record.id) === q;
  const exactName = record.name.toLowerCase() === q;
  const nameStarts = record.name.toLowerCase().startsWith(q);
  const textMatch = q && (record.desc || '').toLowerCase().includes(q);
  const typeMatch = (record.card_type_labels || []).some((label) => label.toLowerCase() === q);
  const categoryMatch = (record.category_labels || []).some((label) => label.toLowerCase() === q);

  return (
    (exactId ? 8000 : 0) +
    (exactName ? 6000 : 0) +
    (nameStarts ? 3000 : 0) +
    (exactFunction ? 5000 : 0) +
    (exactConstant ? 4500 : 0) +
    (categoryMatch ? 1800 : 0) +
    (typeMatch ? 1200 : 0) +
    (textMatch ? 500 : 0) +
    (isFeatured(record) ? 80 : 0) +
    (record.api_calls?.length || 0)
  );
}

function matchingConstants(record: ScriptRecord) {
  const q = normalizedQuery.value;
  if (!q) {
    return [];
  }
  return (record.script_constants || []).filter((name) => name.toLowerCase().includes(q));
}

function visibleConstants(record: ScriptRecord) {
  const found = matchingConstants(record);
  return expanded.value.has(`constants-${record.id}`) ? found : found.slice(0, 10);
}

function hiddenConstantCount(record: ScriptRecord) {
  return Math.max(0, matchingConstants(record).length - visibleConstants(record).length);
}

function visibleCalls(record: ScriptRecord) {
  const calls = record.api_calls || [];
  if (expanded.value.has(`calls-${record.id}`)) return calls;
  const q = normalizedQuery.value;
  const directMatches = q ? calls.filter((name) => functionSearchText(name).includes(q)) : calls;
  return (directMatches.length ? directMatches : calls).slice(0, 10);
}

function hiddenCallCount(record: ScriptRecord) {
  return Math.max(0, (record.api_calls?.length || 0) - visibleCalls(record).length);
}

function toggleList(key: string) {
  if (expanded.value.has(key)) expanded.value.delete(key);
  else expanded.value.add(key);
}

function visibleTags(values: string[] | undefined, limit = 6) {
  return (values || []).slice(0, limit);
}

function textSnippet(record: ScriptRecord) {
  const text = (record.desc || '').replace(/\s+/g, ' ').trim();
  if (!text) {
    return '';
  }
  const q = normalizedQuery.value;
  if (!q) {
    return truncateText(text, 220);
  }
  const index = text.toLowerCase().indexOf(q);
  if (index === -1) {
    return truncateText(text, 220);
  }
  const start = Math.max(0, index - 80);
  const end = Math.min(text.length, index + q.length + 140);
  const prefix = start > 0 ? '...' : '';
  const suffix = end < text.length ? '...' : '';
  return `${prefix}${text.slice(start, end)}${suffix}`;
}

function truncateText(text: string, limit: number) {
  if (text.length <= limit) {
    return text;
  }
  return `${text.slice(0, limit).trim()}...`;
}

function buildOptionCounts(getLabels: (record: ScriptRecord) => string[]) {
  const counts = new Map<string, number>();
  for (const record of records.value) {
    for (const label of getLabels(record)) {
      counts.set(label, (counts.get(label) || 0) + 1);
    }
  }
  return Array.from(counts, ([label, count]) => ({ label, count })).sort(
    (a, b) => b.count - a.count || a.label.localeCompare(b.label),
  );
}

function apiHref(name: string, record?: ScriptRecord) {
  if (record?.api_links?.[name]) return withBase(record.api_links[name]);
  const index = name.lastIndexOf('.');
  if (index === -1) {
    return withBase(`/api/functions/Global/${safeSegment(name)}`);
  }
  const namespace = safeSegment(name.slice(0, index));
  const short = safeSegment(name.slice(index + 1));
  return withBase(`/api/functions/${namespace}/${short}`);
}

function isFeatured(record: ScriptRecord) {
  return featuredIds.value.has(Number(record.id));
}

function cardHref(record: ScriptRecord) {
  return withBase(`/examples/${format.value === 'rush' ? 'rush-cards' : 'cards'}/${record.id}`);
}

function cardDetailsHref(record: ScriptRecord) {
  const params = new URLSearchParams({ format: format.value, id: String(record.id) });
  if (cardLanguage.value) params.set('lang', cardLanguage.value);
  return withBase(`/tools/card-explorer?${params}`);
}

function scriptHref(record: ScriptRecord) {
  return `https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/${record.script}`;
}

function safeSegment(value: string) {
  return value.replace(/[^A-Za-z0-9_.-]+/g, '_');
}
</script>

<template>
  <div class="script-explorer">
    <div class="explorer-toolbar">
      <label class="explorer-search">
        <span>Search scripts</span>
        <input
          v-model="query"
          type="search"
          placeholder="Card name, text, 62091148, Duel.SpecialSummon, EVENT_ADJUST"
        />
      </label>

      <div class="explorer-modes" aria-label="Search mode">
        <button type="button" :aria-pressed="mode === 'all'" :class="{ active: mode === 'all' }" @click="setMode('all')">All</button>
        <button type="button" :aria-pressed="mode === 'cards'" :class="{ active: mode === 'cards' }" @click="setMode('cards')">Cards</button>
        <button type="button" :aria-pressed="mode === 'text'" :class="{ active: mode === 'text' }" @click="setMode('text')">Text</button>
        <button type="button" :aria-pressed="mode === 'code'" :class="{ active: mode === 'code' }" @click="setMode('code')">Code</button>
      </div>
    </div>

    <div class="explorer-filters" aria-label="Script filters">
      <label>
        <span id="script-format-label">Format</span>
        <select v-model="format" aria-labelledby="script-format-label">
          <option value="standard">Standard</option>
          <option value="rush">Rush Duel</option>
        </select>
      </label>
      <label>
        <span id="script-type-label">Card type</span>
        <select v-model="typeFilter" aria-labelledby="script-type-label">
          <option value="all">All card types</option>
          <option v-for="option in typeOptions" :key="option.label" :value="option.label">
            {{ option.label }} ({{ option.count.toLocaleString() }})
          </option>
        </select>
      </label>

      <label>
        <span id="script-category-label">Category</span>
        <select v-model="categoryFilter" aria-labelledby="script-category-label">
          <option value="all">All categories</option>
          <option v-for="option in categoryOptions" :key="option.label" :value="option.label">
            {{ option.label }} ({{ option.count.toLocaleString() }})
          </option>
        </select>
      </label>

      <label class="explorer-check">
        <input v-model="featuredOnly" type="checkbox" />
        <span>Featured pages only</span>
      </label>

      <button v-if="hasActiveFilters" class="filter-clear" type="button" @click="clearFilters">
        Clear filters
      </button>
    </div>

    <p v-if="loading" class="explorer-state" role="status">Loading script index...</p>
    <p v-else-if="error" class="explorer-state" role="alert">
      Could not load the script index: {{ error }}
      <button type="button" class="filter-clear" @click="loadIndex">Retry</button>
    </p>

    <template v-else>
      <details class="explorer-browse">
        <summary>Browse indexed functions and constants</summary>
        <div class="explorer-stats" aria-label="Script index statistics">
          <div>
            <strong>{{ records.length.toLocaleString() }}</strong>
            <span>scripts indexed</span>
          </div>
          <div>
            <strong>{{ functionCounts.length.toLocaleString() }}</strong>
            <span>functions detected</span>
          </div>
          <div>
            <strong>{{ constantCounts.length.toLocaleString() }}</strong>
            <span>constants detected</span>
          </div>
          <div>
            <strong>{{ totalApiCalls.toLocaleString() }}</strong>
            <span>script/function links</span>
          </div>
          <div>
            <strong>{{ featuredCount.toLocaleString() }}</strong>
            <span>featured pages</span>
          </div>
        </div>

        <section
          v-if="matchedFunctions.length"
          class="explorer-section"
          aria-labelledby="function-matches-heading"
        >
          <div class="explorer-section-head">
            <h2 id="function-matches-heading">Function Matches</h2>
            <span>{{ matchedFunctions.length.toLocaleString() }} shown</span>
          </div>
          <div class="function-chip-list">
            <button
              v-for="entry in matchedFunctions"
              :key="entry.name"
              class="api-chip button-chip"
              type="button"
              @click="searchFunction(entry.name)"
            >
              <span>{{ entry.name }}</span>
              <small>{{ entry.count.toLocaleString() }}</small>
            </button>
          </div>
        </section>

        <section
          v-if="matchedConstants.length"
          class="explorer-section"
          aria-labelledby="constant-matches-heading"
        >
          <div class="explorer-section-head">
            <h2 id="constant-matches-heading">Constant Matches</h2>
            <span>{{ matchedConstants.length.toLocaleString() }} shown</span>
          </div>
          <div class="function-chip-list">
            <button
              v-for="entry in matchedConstants"
              :key="entry.name"
              class="api-chip button-chip"
              type="button"
              @click="searchConstant(entry.name)"
            >
              <span>{{ entry.name }}</span>
              <small>{{ entry.count.toLocaleString() }}</small>
            </button>
          </div>
        </section>

      </details>

      <section class="explorer-section" aria-labelledby="cards-heading">
        <div class="explorer-section-head">
          <h2 id="cards-heading">Cards</h2>
          <span role="status" aria-live="polite">
            Showing {{ results.length.toLocaleString() }} of
            {{ filteredRecords.length.toLocaleString() }} matches
          </span>
        </div>

        <div class="explorer-results">
          <p v-if="!results.length" class="explorer-state">
            No scripts match. Try fewer search words or clear the filters.
          </p>
          <article v-for="record in results" :key="record.id" class="explorer-result">
            <div class="result-main">
              <a v-if="isFeatured(record)" :href="cardHref(record)">{{ record.name }}</a>
              <strong v-else>{{ record.name }}</strong>
              <code>{{ record.id }}</code>
            </div>

            <div class="result-meta">
              <span>{{ record.script }}</span>
              <span>{{ (record.api_calls?.length || 0).toLocaleString() }} indexed functions</span>
            </div>

            <div class="result-tags" v-if="record.card_type_labels?.length || record.category_labels?.length">
              <button
                v-for="label in visibleTags(record.card_type_labels, 5)"
                :key="`type-${record.id}-${label}`"
                class="tag-chip type-tag"
                type="button"
                @click="setTypeFilter(label)"
              >
                {{ label }}
              </button>
              <button
                v-for="label in visibleTags(record.category_labels, 7)"
                :key="`category-${record.id}-${label}`"
                class="tag-chip category-tag"
                type="button"
                @click="setCategoryFilter(label)"
              >
                {{ label }}
              </button>
            </div>

            <p v-if="textSnippet(record)" class="result-text">
              {{ textSnippet(record) }}
            </p>

            <div class="result-links">
              <a :href="scriptHref(record)" target="_blank" rel="noreferrer">Lua source</a>
              <a v-if="!record.missing_card_data" :href="cardDetailsHref(record)">Card details</a>
              <a v-if="isFeatured(record)" :href="cardHref(record)">Worked example</a>
            </div>

            <div class="matched-call-list" v-if="record.api_calls?.length">
              <a v-for="name in visibleCalls(record)" :key="name" class="api-chip" :href="apiHref(name, record)">
                {{ name }}
              </a>
              <button v-if="expanded.has(`calls-${record.id}`) || hiddenCallCount(record)" type="button" class="more-chip" :aria-expanded="expanded.has(`calls-${record.id}`)" @click="toggleList(`calls-${record.id}`)">
                {{ expanded.has(`calls-${record.id}`) ? 'Show fewer functions' : `Show ${hiddenCallCount(record)} more functions` }}
              </button>
            </div>

            <div class="matched-call-list" v-if="visibleConstants(record).length">
              <button
                v-for="name in visibleConstants(record)"
                :key="name"
                class="api-chip button-chip"
                type="button"
                @click="searchConstant(name)"
              >
                {{ name }}
              </button>
              <button v-if="expanded.has(`constants-${record.id}`) || hiddenConstantCount(record)" type="button" class="more-chip" :aria-expanded="expanded.has(`constants-${record.id}`)" @click="toggleList(`constants-${record.id}`)">
                {{ expanded.has(`constants-${record.id}`) ? 'Show fewer constants' : `Show ${hiddenConstantCount(record)} more matching constants` }}
              </button>
            </div>
          </article>
        </div>
        <button v-if="results.length < filteredRecords.length" type="button" class="filter-clear" @click="resultLimit += 200">
          Show 200 more results
        </button>
      </section>
    </template>
  </div>
</template>

<style scoped>
.explorer-browse {
  border-block: 1px solid var(--vp-c-divider);
}

.explorer-browse > summary {
  padding: 11px 2px;
  cursor: pointer;
  font-weight: 600;
}

.more-chip:hover,
.explorer-browse > summary:hover {
  color: var(--vp-c-brand-1);
}
</style>
