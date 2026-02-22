// Wizard JS - Step navigation, chaos preview, preset application

(function () {
  const TOTAL_STEPS = 5;
  let currentStep = 1;

  const steps = document.querySelectorAll('.wizard-step');
  const bubbles = document.querySelectorAll('.step-bubble');
  const prevBtn = document.getElementById('prev-btn');
  const nextBtn = document.getElementById('next-btn');
  const form = document.getElementById('generator-form');
  const generateBtn = document.querySelector('.generate-btn');

  // ── Step navigation ──────────────────────────────────────────────────────

  function showStep(n) {
    steps.forEach((el, i) => { el.hidden = (i + 1 !== n); });
    bubbles.forEach((el, i) => {
      el.classList.toggle('active', i + 1 === n);
      el.classList.toggle('done', i + 1 < n);
    });
    prevBtn.disabled = (n === 1);
    nextBtn.hidden = (n === TOTAL_STEPS);
    if (generateBtn) {
      generateBtn.style.display = (n === TOTAL_STEPS) ? 'block' : 'none';
    }
    currentStep = n;
  }

  prevBtn.addEventListener('click', () => {
    if (currentStep > 1) showStep(currentStep - 1);
  });

  nextBtn.addEventListener('click', () => {
    if (validateStep(currentStep) && currentStep < TOTAL_STEPS) {
      showStep(currentStep + 1);
    }
  });

  function validateStep(step) {
    if (step === 1) {
      const checked = form.querySelector('input[name="category"]:checked');
      if (!checked) { alert('Please select a category.'); return false; }
    }
    if (step === 2) {
      const checked = form.querySelector('input[name="layout_id"]:checked');
      if (!checked) { alert('Please select a layout.'); return false; }
    }
    return true;
  }

  // ── Chaos level live display ──────────────────────────────────────────────

  const CHAOS_LEVELS = [
    { name: 'Perfectly Fine',       emoji: '😊' },  // 0
    { name: 'Mild Inconvenience',   emoji: '🙁' },  // 1
    { name: 'Slightly Annoying',    emoji: '😤' },  // 2
    { name: 'Genuinely Annoying',   emoji: '😠' },  // 3
    { name: 'Actively Hostile',     emoji: '😡' },  // 4
    { name: 'Actively Hostile',     emoji: '🤬' },  // 5
    { name: 'Corporate Nightmare',  emoji: '😱' },  // 6
    { name: 'Wizard Gets Infected', emoji: '🤢' },  // 7
    { name: 'Pure Suffering',       emoji: '💀' },  // 8
    { name: 'Near-Total Chaos',     emoji: '☠️'  },  // 9
    { name: 'Pure Chaos',           emoji: '👹' },  // 10
  ];

  // Interruptions auto-enabled at each chaos level
  const CHAOS_UNLOCKS = [
    [],                                                                                           // 0
    [],                                                                                           // 1
    ['📢 Ticker Bar'],                                                                            // 2
    ['📢 Ticker', '🛍️ Purchase Toasts'],                                                         // 3
    ['📢 Ticker', '🛍️ Toasts', '⏰ Urgency Bar'],                                               // 4
    ['📢 Ticker', '🛍️ Toasts', '⏰ Urgency', '📧 Newsletter'],                                 // 5
    ['📢 Ticker', '🛍️ Toasts', '⏰ Urgency', '📧 Newsletter', '🍪 Cookie'],                    // 6
    ['📢 Ticker', '🛍️ Toasts', '⏰ Urgency', '📧 Newsletter', '🍪 Cookie', '🚪 Exit Popup'],   // 7
    ['📢 Ticker', '🛍️ Toasts', '⏰ Urgency', '📧 Newsletter', '🍪 Cookie', '🚪 Exit', '💸 Floating Ad'], // 8
    ['All interruptions', '+ Canvas graphics'],                                                   // 9
    ['All interruptions', '+ Confetti cannon', '+ Maximum suffering'],                            // 10
  ];

  const slider = document.getElementById('chaos-slider');
  const chaosDisplay = document.getElementById('chaos-display');
  const chaosEmoji = document.getElementById('chaos-emoji');
  const chaosName = document.getElementById('chaos-name');
  const chaosPreview = document.getElementById('chaos-preview');
  const chaosCard = document.getElementById('chaos-card');

  function updateChaosUI(level) {
    const lvl = parseInt(level, 10);
    const info = CHAOS_LEVELS[lvl] || CHAOS_LEVELS[5];
    if (chaosDisplay) chaosDisplay.textContent = lvl;
    if (chaosEmoji)   chaosEmoji.textContent   = info.emoji;
    if (chaosName)    chaosName.textContent     = info.name;

    // Update active interruptions preview
    if (chaosPreview) {
      const unlocks = CHAOS_UNLOCKS[lvl] || [];
      if (unlocks.length === 0) {
        chaosPreview.innerHTML = '<span class="preview-label">No interruptions at this level</span>';
      } else {
        chaosPreview.innerHTML = '<span class="preview-label">Auto-enabled:</span> '
          + unlocks.map(u => `<span class="preview-tag">${u}</span>`).join('');
      }
    }

    // Wobble the chaos card at high chaos levels
    if (chaosCard) {
      chaosCard.style.transform = lvl >= 7
        ? `rotate(${(lvl - 7) * -0.8}deg)`
        : '';
    }
  }

  if (slider) {
    slider.addEventListener('input', () => updateChaosUI(slider.value));
    updateChaosUI(slider.value); // initialize
  }

  // ── Randomize Everything ──────────────────────────────────────────────────

  document.getElementById('randomize-btn')?.addEventListener('click', () => {
    const seed = Math.floor(Math.random() * 9_999_999) + 1;
    const seedInput = document.getElementById('seed-input');
    if (seedInput) seedInput.value = seed;

    const cats    = form.querySelectorAll('input[name="category"]');
    const layouts = form.querySelectorAll('input[name="layout_id"]');
    const colors  = form.querySelector('select[name="color_scheme_id"]');
    const fonts   = form.querySelector('select[name="font_scheme_id"]');

    if (cats.length)    cats[Math.floor(Math.random() * cats.length)].checked = true;
    if (layouts.length) layouts[Math.floor(Math.random() * layouts.length)].checked = true;
    if (colors) colors.selectedIndex = Math.floor(Math.random() * colors.options.length);
    if (fonts)  fonts.selectedIndex  = Math.floor(Math.random() * fonts.options.length);

    if (slider) {
      const randomChaos = Math.floor(Math.random() * 11);
      slider.value = randomChaos;
      updateChaosUI(randomChaos);
    }

    // Randomize section checkboxes (but respect required ones)
    form.querySelectorAll('input[name="sections"]').forEach(cb => {
      if (!cb.dataset.required) cb.checked = Math.random() > 0.4;
    });

    // Randomize interruption checkboxes
    const INTERRUPTION_NAMES = [
      'ticker', 'cookie_banner', 'exit_popup', 'newsletter_popup',
      'floating_ad', 'purchase_toasts', 'urgency_bar'
    ];
    form.querySelectorAll('input[type="checkbox"]').forEach(cb => {
      if (INTERRUPTION_NAMES.includes(cb.name)) {
        cb.checked = Math.random() > 0.5;
      }
    });

    // Update previews after randomize
    updatePreviews();
  });

  // ── Preset application ────────────────────────────────────────────────────

  document.querySelectorAll('.preset-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      const settings = JSON.parse(btn.dataset.settings);
      applyPreset(settings);
    });
  });

  function applyPreset(settings) {
    // Layout
    form.querySelectorAll('input[name="layout_id"]').forEach(r => {
      r.checked = (r.value === settings.layout_id);
    });
    // Sections
    form.querySelectorAll('input[name="sections"]').forEach(cb => {
      if (!cb.dataset.required) {
        cb.checked = Array.isArray(settings.sections) && settings.sections.includes(cb.value);
      }
    });
    // Color / font
    const col = form.querySelector('select[name="color_scheme_id"]');
    const fnt = form.querySelector('select[name="font_scheme_id"]');
    if (col && settings.color_scheme_id) col.value = settings.color_scheme_id;
    if (fnt && settings.font_scheme_id)  fnt.value = settings.font_scheme_id;
    // Chaos
    if (slider && settings.chaos_level != null) {
      slider.value = settings.chaos_level;
      updateChaosUI(settings.chaos_level);
    }
    // Interruptions
    if (settings.interruptions) {
      Object.entries(settings.interruptions).forEach(([key, val]) => {
        const cb = form.querySelector(`input[name="${key}"]`);
        if (cb) cb.checked = Boolean(val);
      });
    }
    // Update previews
    updatePreviews();
  }

  // ── Color / Font preview ──────────────────────────────────────────────────

  const colorSelect = form.querySelector('select[name="color_scheme_id"]');
  const fontSelect  = form.querySelector('select[name="font_scheme_id"]');

  function updatePreviews() {
    // Color swatches
    const colorPreview = document.getElementById('color-preview');
    if (colorPreview && colorSelect) {
      const schemes = colorPreview.dataset.schemes ? JSON.parse(colorPreview.dataset.schemes) : {};
      const selected = schemes[colorSelect.value];
      if (selected) {
        const swatches = colorPreview.querySelectorAll('.preview-swatch');
        if (swatches[0]) swatches[0].style.background = selected.background || '#000';
        if (swatches[1]) swatches[1].style.background = selected.accent1    || '#f00';
        if (swatches[2]) swatches[2].style.background = selected.accent2    || '#0f0';
        if (swatches[3]) swatches[3].style.background = selected.text       || '#fff';
      }
    }

    // Font samples
    const fontPreview = document.getElementById('font-preview');
    if (fontPreview && fontSelect) {
      const fonts = fontPreview.dataset.fonts ? JSON.parse(fontPreview.dataset.fonts) : {};
      const selected = fonts[fontSelect.value];
      if (selected) {
        const heading = fontPreview.querySelector('.font-heading-sample');
        const body    = fontPreview.querySelector('.font-body-sample');
        if (heading) heading.style.fontFamily = selected.heading || 'inherit';
        if (body)    body.style.fontFamily    = selected.body    || 'inherit';
      }
    }
  }

  // Build preview data maps from option data-* attributes
  if (colorSelect) {
    const colorSchemes = {};
    Array.from(colorSelect.options).forEach(opt => {
      colorSchemes[opt.value] = {
        background: opt.dataset.bg   || '#000',
        accent1:    opt.dataset.a1   || '#f00',
        accent2:    opt.dataset.a2   || '#0f0',
        text:       opt.dataset.text || '#fff',
      };
    });
    const colorPreview = document.getElementById('color-preview');
    if (colorPreview) colorPreview.dataset.schemes = JSON.stringify(colorSchemes);
    colorSelect.addEventListener('change', updatePreviews);
  }

  if (fontSelect) {
    const fontSchemes = {};
    Array.from(fontSelect.options).forEach(opt => {
      fontSchemes[opt.value] = {
        heading: opt.dataset.heading || 'inherit',
        body:    opt.dataset.body    || 'inherit',
      };
    });
    const fontPreview = document.getElementById('font-preview');
    if (fontPreview) fontPreview.dataset.fonts = JSON.stringify(fontSchemes);
    fontSelect.addEventListener('change', updatePreviews);
  }

  // ── Initialize ────────────────────────────────────────────────────────────

  showStep(1);
  updatePreviews();

  // Restore settings from "Make it Worse" redirect (?restore=<b64>&step=5)
  const restoreEl = document.getElementById('wizard-restore');
  if (restoreEl) {
    const raw = restoreEl.dataset.restore;
    const startStep = parseInt(restoreEl.dataset.startStep, 10) || 1;
    if (raw) {
      try { applyPreset(JSON.parse(raw)); } catch (e) {}
    }
    if (startStep > 1) showStep(startStep);
  }

})();
