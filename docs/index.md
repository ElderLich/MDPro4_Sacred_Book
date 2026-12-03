---
title: MDPro4 Sacred Book
aside: false
pageClass: book-home
---

<div class="home-console">
  <header class="home-console-main">
    <h1>MDPro4<br><em>Sacred Book</em></h1>
    <p>A field guide to writing Yu-Gi-Oh! card effects in Lua for MDPro4 and YGOPro. Follow a card from its printed text to the script that makes it work.</p>
    <div class="home-actions">
      <a class="home-primary" href="learn/first-custom-card">Write your first card <span aria-hidden="true">→</span></a>
      <a class="home-secondary" href="learn/rush-duel">Learn Rush Duel</a>
    </div>
  </header>
  <section class="home-console-code" aria-labelledby="sample-card-name">
    <div class="home-code-top"><h2 id="sample-card-name">Pot of Greed</h2><a href="tools/card-explorer?format=standard&amp;id=55144522">55144522</a></div>
    <blockquote>“Draw 2 cards.”</blockquote>
    <dl class="home-code-steps">
      <dt>At activation</dt>
      <dd><code>Duel.SetTargetPlayer(tp)<br>Duel.SetTargetParam(<b>2</b>)</code></dd>
      <dt>At resolution</dt>
      <dd><code><a href="api/functions/Duel/Draw">Duel.Draw</a>(p,d,REASON_EFFECT)</code></dd>
    </dl>
    <a class="home-code-link" href="tools/script-explorer?q=55144522&amp;mode=cards">Read the card script <span aria-hidden="true">→</span></a>
  </section>
</div>

## Reference

<div class="home-choice-grid">
  <a class="home-choice" href="tools/card-explorer"><strong>Card Explorer</strong><span>Find card text, stats and archetype names across 11 languages.</span></a>
  <a class="home-choice" href="tools/script-explorer"><strong>Script Explorer</strong><span>Find Standard or Rush cards that use a function, constant or effect.</span></a>
  <a class="home-choice" href="api/"><strong>Lua API</strong><span>Check a function’s arguments, return values and examples.</span></a>
</div>

<a class="home-updates" href="changelog"><strong>Changelog</strong><span>See what changed in the core and how card scripts use it.</span><span aria-hidden="true">→</span></a>

## Learn to write a card {#beginner-curve}

Start with [Lua essentials](learn/lua-essentials) if you’re new to programming.
The [full learning path](learn/) walks through each step in order.

<div class="home-stepper">
  <a href="learn/first-scripts"><b>Read a working script</b><span>Follow an effect from activation to resolution.</span></a>
  <a href="learn/beginner-script-ladder"><b>Build an effect</b><span>Work through draw, targeting and trigger examples.</span></a>
  <a href="guides/test-a-custom-card"><b>Test it in MDPro4</b><span>Connect the database and Lua file, then try the card in a duel.</span></a>
</div>

## Explore a scripting topic {#choose-your-branch}

<div class="home-branch-grid">
  <a href="learn/effect-callbacks">Activation and callbacks</a>
  <a href="learn/chain-timing-and-activation-windows">Chains and timing</a>
  <a href="learn/filters-and-groups">Filters and Groups</a>
  <a href="learn/targeting-flow">Targeting and selection</a>
  <a href="learn/#lesson-library">Summon procedures</a>
  <a href="learn/common-script-errors-and-debugging">Debug a card</a>
</div>

Browse [worked card examples](examples/), [Rush examples](examples/rush), or the
[lesson library](learn/#lesson-library) for more patterns.

## Credits & Support

<div class="home-credit-panel">
  <div>
    <strong>Created and documented by Senator John.</strong>
    <p>If Sacred Book helped you learn scripting, build a card, or find the right local pattern faster, consider supporting the work on <a href="https://ko-fi.com/senatorjohn1">Ko-fi</a>.</p>
  </div>
  <div>
    <strong>Documentation inspiration</strong>
    <p>Credit to the <a href="https://ygoproscripting.miraheze.org/wiki/Main_Page">YGOPro Scripting Wiki</a> and <a href="https://ygoproscripting.miraheze.org/wiki/User:XGlitchy30">Glitchy</a> for wiki notes and scripting explanations that helped inspire this learning reference.</p>
  </div>
  <div>
    <strong>Upstream YGOPro projects</strong>
    <p>MDPro4 builds on the YGOPro ecosystem, including <a href="https://github.com/Fluorohydride/ygopro">Fluorohydride/ygopro</a>, <a href="https://github.com/Fluorohydride/ygopro-core">Fluorohydride/ygopro-core</a>, and <a href="https://github.com/Fluorohydride/ygopro-scripts">Fluorohydride/ygopro-scripts</a>.</p>
  </div>
</div>
