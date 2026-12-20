#!/usr/bin/env python3
"""Apply QA fixes to index.html (EN source page)."""
from pathlib import Path

P = Path("/Users/andrew/Projects/brain-selector/index.html")
h = P.read_text(encoding="utf-8")


def rep(old, new, count=1):
    global h
    assert old in h, "NOT FOUND: " + old[:120]
    h = h.replace(old, new, count)


# ---------------- CSS ----------------
rep("header { position:sticky; top:0; z-index:5; background:var(--surface);",
    "header { position:static; background:var(--surface);")
rep(".grid { display:grid; grid-template-columns:repeat(auto-fill,minmax(360px,1fr)); gap:10px; }",
    ".grid { display:grid; grid-template-columns:repeat(auto-fill,minmax(min(360px,100%),1fr)); gap:10px; }")
rep(".themebtn { flex:none; width:36px; height:36px;",
    ".themebtn { flex:none; width:40px; height:40px;")
rep(".step button { width:24px; height:24px; border-radius:50%; background:var(--raised); color:var(--muted); font-size:17px; line-height:22px;",
    ".step button { width:30px; height:30px; border-radius:50%; background:var(--raised); color:var(--muted); font-size:17px; line-height:28px;")
rep(".goal { font-size:12px; padding:5px 12px; border-radius:16px; background:var(--control); color:var(--muted); font-weight:600; }",
    ".goal { font-size:12px; padding:7px 12px; border-radius:16px; background:var(--control); color:#5f6475; font-weight:600; }")
rep("label.tech input { margin-top:2px; width:17px; height:17px;",
    "label.tech input { margin-top:2px; width:19px; height:19px;")
rep("</style>", """
  @media (max-width: 600px) {
    .hwrap { padding:0 14px; }
    main { padding:14px 14px 48px; }
    h1 { font-size:20px; }
    .glabel { min-width:0; }
    #copy { margin-left:0; width:100%; }
    .step button { width:34px; height:34px; line-height:32px; }
    .goal { padding:9px 13px; }
    .chip { padding:6px 12px; }
    label.tech { padding:12px; }
  }
</style>""")

# ---------------- head meta ----------------
rep('<meta name="viewport" content="width=device-width, initial-scale=1">',
    '''<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Brainstorming technique selector: 108 techniques in 13 categories. Compose a session, copy the prompt, paste it into your AI chat.">
<meta property="og:title" content="BMad Method Brainstorming Selection">
<meta property="og:description" content="108 brainstorming techniques in 13 categories — pick techniques, copy the prompt, paste it into your chat.">
<meta property="og:type" content="website">
<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>&#129504;</text></svg>">''')

# ---------------- header a11y ----------------
for step, d, label in [
    ("rand", "-1", "Random: decrease"), ("rand", "1", "Random: increase"),
    ("inv", "-1", "Invent: decrease"), ("inv", "1", "Invent: increase"),
    ("ai", "-1", "AI picks: decrease"), ("ai", "1", "AI picks: increase"),
]:
    old = '<button type="button" data-step="%s" data-d="%s">' % (step, d)
    rep(old, old[:-1] + ' aria-label="%s">' % label)

rep('<div class="modes" id="modes">', '<div class="modes" id="modes" role="group" aria-label="Facilitation mode">')
rep('data-mode="Facilitator">Facilitator</button>', 'data-mode="Facilitator" aria-pressed="true">Facilitator</button>')
rep('data-mode="Creative Partner">Creative Partner</button>', 'data-mode="Creative Partner" aria-pressed="false">Creative Partner</button>')
rep('data-mode="Ideate for me">Ideate for me</button>', 'data-mode="Ideate for me" aria-pressed="false">Ideate for me</button>')
rep('<div class="goals" id="goals">', '<div class="goals" id="goals" role="group" aria-label="Great for">')
h = h.replace('class="goal" data-goal=', 'class="goal" aria-pressed="false" data-goal=')
rep('<div class="banner" id="banner">', '<div class="banner" id="banner" role="status" aria-live="polite">')

# ---------------- chips contrast (white text on chip bg >= 4.5) ----------------
chip_colors = {
    "#1f9d6b": "#1a855b", "#c75b39": "#bd5636", "#0fb5c9": "#0b818f", "#2b86d9": "#2677c1",
    "#e2562f": "#c94d2a", "#e0529c": "#c34788", "#cf4d6f": "#c54969", "#d9882b": "#a36620",
    "#b15ad6": "#a152c3", "#15a3a3": "#118484",
}
for old, new in chip_colors.items():
    assert h.count(old) > 0, old
    h = h.replace(old, new)

# ---------------- JS ----------------
rep("""  all.call(document.querySelectorAll('.mode')).forEach(function(b){
    b.addEventListener('click', function(){
      all.call(document.querySelectorAll('.mode')).forEach(function(m){ m.classList.remove('on'); });
      b.classList.add('on');
      state.mode = b.dataset.mode;
      setHint();
    });
  });""",
"""  all.call(document.querySelectorAll('.mode')).forEach(function(b){
    b.addEventListener('click', function(){
      all.call(document.querySelectorAll('.mode')).forEach(function(m){ m.classList.remove('on'); m.setAttribute('aria-pressed', 'false'); });
      b.classList.add('on');
      b.setAttribute('aria-pressed', 'true');
      state.mode = b.dataset.mode;
      setHint();
    });
  });""")

rep("""      var top = sec.getBoundingClientRect().top + window.pageYOffset - header.offsetHeight - 8;""",
"""      var off = getComputedStyle(header).position === 'sticky' ? header.offsetHeight : 0;
      var top = sec.getBoundingClientRect().top + window.pageYOffset - off - 8;""")

rep("""  boxes.forEach(function(b){ b.addEventListener('change', update); });""",
"""  boxes.forEach(function(b){ b.addEventListener('change', function(){
    // keep duplicated "classic" cards (lead section + home category) in sync
    if (b.dataset.name){
      techBoxes.forEach(function(o){ if (o !== b && o.dataset.name === b.dataset.name) { o.checked = b.checked; } });
    }
    update();
  }); });""")

rep("""  function update(){
    $('pickN').textContent = checkedTech().length;
    $('randN').textContent = state.rand;
    $('invN').textContent = state.inv;
    $('aiN').textContent = state.ai;
    var total = checkedTech().length + state.rand + state.inv + checkedInvent().length + state.ai;
    var t = $('total');
    t.textContent = 'Total ' + total + ' · 3–4 is the sweet spot';
    t.classList.toggle('warn', total > 5);
  }""",
"""  var MAX_EXTRA = 10; // cap for invent / AI-picks counters
  function update(){
    var cards = checkedInvent().length;
    var pool = randomPool().length;
    if (state.rand > pool) { state.rand = pool; }
    if (state.inv > MAX_EXTRA) { state.inv = MAX_EXTRA; }
    if (state.ai > MAX_EXTRA) { state.ai = MAX_EXTRA; }
    $('pickN').textContent = checkedTech().length;
    $('randN').textContent = state.rand;
    $('invN').textContent = state.inv + cards;
    $('aiN').textContent = state.ai;
    var total = checkedTech().length + state.rand + state.inv + cards + state.ai;
    var t = $('total');
    t.textContent = 'Total ' + total + ' · 3–4 is the sweet spot';
    t.classList.toggle('warn', total > 5);
  }""")

rep("""      var show = !act.length || act.some(function(g){ return good.indexOf(g) >= 0; });
      lab.classList.toggle('hidden', !show);
    });
  }
  goalBtns.forEach(function(b){ b.addEventListener('click', function(){ b.classList.toggle('on'); applyFilter(); }); });""",
"""      // keep checked cards visible even when they don't match the active filter
      var show = !act.length || inp.checked || act.some(function(g){ return good.indexOf(g) >= 0; });
      lab.classList.toggle('hidden', !show);
    });
    update();
  }
  goalBtns.forEach(function(b){ b.addEventListener('click', function(){
    b.classList.toggle('on');
    b.setAttribute('aria-pressed', b.classList.contains('on') ? 'true' : 'false');
    applyFilter();
  }); });""")

rep("""  function randomPool(){
    var picked = {};
    checkedTech().forEach(function(b){ picked[b.dataset.name] = 1; });
    // draw from unchecked, non-lead copies, skipping anything already picked
    return techBoxes.filter(function(b){ return !b.checked && !b.dataset.lead && !picked[b.dataset.name]; });
  }""",
"""  function randomPool(){
    var picked = {};
    checkedTech().forEach(function(b){ picked[b.dataset.name] = 1; });
    var act = activeGoals();
    // draw from unchecked, non-lead copies, skipping anything already picked
    // and honouring the active "Great for" filter
    return techBoxes.filter(function(b){
      if (b.checked || b.dataset.lead || picked[b.dataset.name]) { return false; }
      if (act.length){
        var good = (b.dataset.good || '').split('|');
        if (!act.some(function(g){ return good.indexOf(g) >= 0; })) { return false; }
      }
      return true;
    });
  }""")

# function hoisting: update() now calls randomPool() and applyFilter calls update() — both are function declarations, fine.

P.write_text(h, encoding="utf-8")
print("ok", len(h))
