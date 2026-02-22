"""ZIP Export - Creates self-contained ZIP files for offline use."""
import io
import zipfile
from lib.chaos import Generation
from lib.color_schemes import get_color_scheme
from lib.font_schemes import get_font_scheme
from lib.section_types import SECTION_TYPES, BONUS_SECTION_TYPES


def build_zip(gen: Generation) -> bytes:
    """Build and return ZIP file bytes (in memory)."""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED) as zf:
        zf.writestr('index.html', build_html(gen))
        zf.writestr('styles.css', build_css(gen))
        zf.writestr('README.txt', build_readme(gen))
    buf.seek(0)
    return buf.read()


def build_html(gen: Generation) -> str:
    """Build fully self-contained HTML - no external dependencies."""
    color = get_color_scheme(gen.settings.color_scheme_id)
    font = get_font_scheme(gen.settings.font_scheme_id)
    
    # Build CSS variables inline
    css_vars = _build_css_vars(color, font)
    
    # Build page classes
    page_classes = f'generated-page layout-{gen.settings.layout_id}'
    if gen.settings.interruptions.get('ticker'):
        page_classes += ' has-ticker'
    if gen.settings.interruptions.get('urgency_bar'):
        page_classes += ' has-urgency'
    
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{_escape_html(gen.title)}</title>
  <style>
    {build_css(gen)}
    /* Override for offline - use system fonts */
  </style>
</head>
<body>
  <div class="{page_classes}" style="{css_vars}">
    <nav class="bad-nav" id="bad-nav">
      <div class="nav-links">
        {''.join(f'<a href="#" class="nav-link">{_escape_html(label)}</a>' for label in gen.nav_labels)}
      </div>
    </nav>
'''
    
    # Add sections
    all_section_types = {**SECTION_TYPES, **BONUS_SECTION_TYPES}
    for section in gen.sections:
        if section.type in all_section_types:
            html += _build_section_html(section, gen)
    
    # Add interrupting elements
    if gen.settings.interruptions.get('ticker'):
        html += _build_ticker_html(gen)
    if gen.settings.interruptions.get('cookie_banner'):
        html += _build_cookie_banner_html()
    if gen.settings.interruptions.get('newsletter_popup'):
        html += _build_newsletter_popup_html()
    if gen.settings.interruptions.get('urgency_bar'):
        html += _build_urgency_bar_html()
    if gen.settings.interruptions.get('exit_popup'):
        html += _build_exit_popup_html()
    if gen.settings.interruptions.get('floating_ad'):
        html += _build_floating_ad_html()
    if gen.settings.interruptions.get('purchase_toasts'):
        html += _build_purchase_toast_html()
    
    html += '''
  </div>
'''
    
    # Add inline JS
    html += f'''
  <script>
    const GENERATION = {gen.to_dict()};
    const CHAOS_LEVEL = {gen.settings.chaos_level};
    const BONUS_ELEMENT = "{gen.bonus_element}";
    
    // Nav shuffle
    (function() {{
      const nav = document.getElementById('bad-nav');
      if (!nav) return;
      const links = Array.from(nav.querySelectorAll('.nav-link'));
      const labels = links.map(l => l.textContent);
      function shuffle() {{
        for (let i = labels.length - 1; i > 0; i--) {{
          const j = Math.floor(Math.random() * (i + 1));
          [labels[i], labels[j]] = [labels[j], labels[i]];
        }}
        links.forEach((l, i) => {{ l.textContent = labels[i]; }});
      }}
      shuffle();
      setInterval(shuffle, 7000);
    }})();
'''
    
    # Add interruption JS
    html += _build_interruptions_js(gen)
    
    # Add bonus elements JS
    html += _build_bonus_elements_js(gen.bonus_element)
    
    # Add bad interactions JS
    html += _build_bad_interactions_js(gen.settings.chaos_level)
    
    # Add canvas JS if chaos >= 4
    if gen.settings.chaos_level >= 4:
        html += _build_canvas_js(gen.settings.chaos_level)
    
    # Form submission handler
    html += '''
    function handleChaosFormSubmit(e) {
      e.preventDefault();
      alert('Thanks! (Not really.)');
      return false;
    }
  </script>
</body>
</html>'''
    
    return html


def build_css(gen: Generation) -> str:
    """Build standalone CSS - includes all needed styles."""
    return '''/* Generated Page Styles - Self-contained */

/* CSS Variables base - will be overridden inline */
.generated-page {
  --bg: #000080;
  --bg2: #000066;
  --surface: #0000AA;
  --text: #00FF00;
  --text2: #FFFF00;
  --muted: #00CCCC;
  --a1: #FF00FF;
  --a2: #00FFFF;
  --a3: #FF6600;
  --border: #FF00FF;
  --glow: #00FF00;
  --danger: #FF0000;
  --success: #00FF00;
  --font-heading: Impact, fantasy;
  --font-body: 'Comic Sans MS', cursive;
  --font-accent: Papyrus, fantasy;
  --font-heading-weight: 900;
  --font-body-weight: 400;
  --font-accent-weight: 400;
}

.generated-page {
  padding-top: 48px;
  min-height: calc(100vh - 48px);
  font-family: var(--font-body);
  background: var(--bg);
  color: var(--text);
}

.generated-page.has-urgency { padding-top: 84px; }
.generated-page.has-ticker  { padding-top: 80px; }
.generated-page.has-urgency.has-ticker { padding-top: 116px; }

/* Layouts */
.generated-page.layout-classic-vertical,
.generated-page.layout-coming-soon {
  max-width: 1200px;
  margin: 0 auto;
}

.generated-page.layout-full-width-stacked .section,
.generated-page.layout-brutalist .section {
  max-width: none;
  padding-left: 0;
  padding-right: 0;
}

.generated-page.layout-split-screen {
  display: grid;
  grid-template-columns: 1fr 1fr;
}

.generated-page.layout-split-screen .section-hero {
  grid-column: 1 / -1;
}

/* Nav */
.bad-nav {
  background: var(--bg2);
  border-bottom: 2px solid var(--border);
  padding: 0.75rem 1rem;
}

.bad-nav .nav-links {
  display: flex;
  gap: 1.5rem;
  flex-wrap: wrap;
  justify-content: center;
}

.bad-nav a {
  color: var(--a1);
  text-decoration: none;
  font-family: var(--font-accent);
}

.bad-nav a:hover {
  text-decoration: underline;
  color: var(--a2);
}

/* Sections */
.section {
  padding: 3rem 2rem;
  max-width: 1200px;
  margin: 0 auto;
}

.section-headline {
  font-family: var(--font-heading);
  font-weight: var(--font-heading-weight);
  font-size: 2rem;
  margin-bottom: 1.5rem;
  color: var(--text2);
}

/* Buttons */
.btn-primary {
  display: inline-block;
  background: var(--a1);
  color: var(--bg);
  padding: 0.75rem 1.5rem;
  text-decoration: none;
  font-family: var(--font-accent);
  font-weight: var(--font-accent-weight);
  border: 2px solid var(--border);
  cursor: pointer;
}

.btn-secondary {
  display: inline-block;
  background: transparent;
  color: var(--text);
  padding: 0.75rem 1.5rem;
  text-decoration: none;
  font-family: var(--font-accent);
  border: 2px solid var(--border);
}

/* Cards */
.card {
  background: var(--surface);
  border: 1px solid var(--border);
  padding: 1.5rem;
  color: var(--text2);
}

/* Hero */
.section-hero {
  text-align: center;
  padding: 4rem 2rem;
}

.hero-badge {
  display: inline-block;
  background: var(--a3);
  color: var(--bg);
  padding: 0.25rem 0.75rem;
  font-size: 0.8rem;
  margin-bottom: 1rem;
  font-family: var(--font-accent);
}

.hero-title {
  font-family: var(--font-heading);
  font-weight: var(--font-heading-weight);
  font-size: 3rem;
  color: var(--text2);
  margin-bottom: 1rem;
  text-shadow: 0 0 10px var(--glow);
}

.hero-subtitle {
  font-size: 1.25rem;
  color: var(--text);
  margin-bottom: 2rem;
  max-width: 600px;
  margin-left: auto;
  margin-right: auto;
}

.hero-ctas {
  display: flex;
  gap: 1rem;
  justify-content: center;
}

/* Features */
.features-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 1.5rem;
}

.feature-card {
  background: var(--surface);
  border: 1px solid var(--a1);
  padding: 1.5rem;
}

.feature-icon {
  font-size: 2rem;
  display: block;
  margin-bottom: 0.5rem;
}

.feature-card h3 {
  font-family: var(--font-heading);
  color: var(--text2);
  margin-bottom: 0.5rem;
}

.feature-card p {
  color: var(--muted);
  font-size: 0.9rem;
}

/* Testimonials */
.testimonials-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 1.5rem;
}

.testimonial-card {
  background: var(--surface);
  border: 1px solid var(--border);
  padding: 1.5rem;
}

.testimonial-card .quote {
  font-style: italic;
  color: var(--text);
  margin-bottom: 1rem;
}

.testimonial-card .testimonial-name {
  color: var(--a2);
  font-family: var(--font-accent);
}

.testimonial-card .star-caption {
  color: var(--a3);
  margin-top: 0.5rem;
}

/* FAQ */
.faq-list {
  max-width: 800px;
  margin: 0 auto;
}

.faq-item {
  background: var(--surface);
  border: 1px solid var(--border);
  margin-bottom: 1rem;
  padding: 1rem;
}

.faq-item h4 {
  color: var(--a1);
  font-family: var(--font-heading);
  margin-bottom: 0.5rem;
}

.faq-item p {
  color: var(--text);
}

/* Form */
.chaos-form {
  max-width: 600px;
  margin: 0 auto;
  background: var(--surface);
  padding: 2rem;
  border: 2px solid var(--border);
}

.form-field {
  margin-bottom: 1rem;
}

.form-field label {
  display: block;
  margin-bottom: 0.5rem;
  color: var(--text2);
  font-family: var(--font-accent);
}

.form-field input,
.form-field textarea,
.form-field select {
  width: 100%;
  padding: 0.75rem;
  background: var(--bg);
  border: 1px solid var(--border);
  color: var(--text);
  font-family: var(--font-body);
}

.form-field .req {
  color: var(--danger);
}

.form-field .why {
  color: var(--muted);
  font-size: 0.8rem;
  margin-left: 0.5rem;
}

.form-submit {
  width: 100%;
  padding: 1rem;
  background: var(--danger);
  color: white;
  border: none;
  font-family: var(--font-accent);
  font-size: 1.1rem;
  cursor: pointer;
  margin-top: 1rem;
}

/* Footer */
.section-footer {
  background: var(--bg2);
  border-top: 2px solid var(--border);
  text-align: center;
  padding: 2rem;
}

.footer-tagline {
  color: var(--text2);
  font-family: var(--font-accent);
  margin-bottom: 1rem;
}

.footer-legal {
  color: var(--muted);
  font-size: 0.8rem;
}

/* Ticker */
.ticker-bar {
  position: fixed;
  top: 48px;      /* adjusted to 84px by JS when urgency bar is also active */
  left: 0;
  right: 0;
  height: 32px;
  background: var(--a1);
  color: var(--bg);
  padding: 0.5rem 0;
  overflow: hidden;
  white-space: nowrap;
  z-index: 8000;
}

.ticker-track {
  display: inline-block;
  animation: ticker-scroll 30s linear infinite;
  will-change: transform;
}

.ticker-item {
  padding: 0 2rem;
  font-family: var(--font-accent);
}

/* Cookie Banner */
.cookie-banner {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  background: var(--surface);
  border-top: 2px solid var(--border);
  padding: 1rem;
  text-align: center;
  z-index: 99998;
}

.cookie-banner button {
  background: var(--a1);
  color: var(--bg);
  border: none;
  padding: 0.5rem 1rem;
  margin: 0 0.5rem;
  cursor: pointer;
}

/* Newsletter Popup */
.newsletter-popup {
  position: fixed;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  background: var(--surface);
  border: 3px solid var(--a2);
  padding: 2rem;
  z-index: 99999;
  text-align: center;
  max-width: 400px;
}

/* Exit Popup */
.exit-popup {
  position: fixed;
  top: 20%;
  left: 50%;
  transform: translateX(-50%);
  background: var(--danger);
  color: white;
  padding: 2rem;
  z-index: 99999;
  text-align: center;
}

/* Floating Ad */
.floating-ad {
  position: fixed;
  bottom: 100px;
  right: 20px;
  background: var(--a3);
  color: var(--bg);
  padding: 1rem;
  z-index: 99998;
  max-width: 200px;
}

/* Urgency Bar */
.urgency-bar {
  position: fixed;
  top: 48px;
  left: 0;
  right: 0;
  height: 36px;
  background: var(--danger);
  color: white;
  padding: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  font-family: var(--font-accent);
  font-size: 0.85rem;
  z-index: 9000;
}

/* Purchase Toast */
.purchase-toast {
  position: fixed;
  top: 80px;
  right: 20px;
  background: var(--success);
  color: var(--bg);
  padding: 1rem;
  z-index: 99998;
  animation: toast-fade 3s forwards;
}

/* Canvas */
.section-hero { position: relative; overflow: hidden; }
#hero-canvas {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
  opacity: 0.6;
  z-index: 0;
}
.hero-badge, .hero-title, .hero-subtitle, .hero-ctas { position: relative; z-index: 1; }

/* Keyframes */
@keyframes ticker-scroll {
  from { transform: translateX(100vw); }
  to   { transform: translateX(-100%); }
}

@keyframes toast-fade {
  0% { opacity: 0; transform: translateY(-20px); }
  10%, 90% { opacity: 1; transform: translateY(0); }
  100% { opacity: 0; }
}

@keyframes blink {
  0%, 100% { opacity: 1; }
  50% { opacity: 0; }
}

@keyframes pulse {
  0%, 100% { transform: scale(1); }
  50% { transform: scale(1.05); }
}

@keyframes wobble {
  0%, 100% { transform: rotate(0deg); }
  25% { transform: rotate(-2deg); }
  75% { transform: rotate(2deg); }
}

@keyframes shake {
  0%, 100% { transform: translateX(0); }
  25% { transform: translateX(-4px); }
  75% { transform: translateX(4px); }
}

@keyframes glow-pulse {
  0%, 100% { box-shadow: 0 0 5px var(--glow); }
  50%       { box-shadow: 0 0 20px var(--glow); }
}

@keyframes rainbow-hue {
  from { filter: hue-rotate(0deg); }
  to   { filter: hue-rotate(360deg); }
}

@keyframes bounce-cta {
  0%, 100% { transform: translateY(0); }
  50%      { transform: translateY(-8px); }
}

@keyframes glitch-clip-1 {
  0%, 100% { clip-path: inset(0 0 95% 0); }
  50%      { clip-path: inset(45% 0 50% 0); }
}

@keyframes zoom-blast {
  from { transform: scale(0.8); opacity: 0; }
  to   { transform: scale(1); opacity: 1; }
}

@keyframes drunk-spin {
  0%   { transform: rotate(-2deg); }
  50%  { transform: rotate(2deg); }
  100% { transform: rotate(-2deg); }
}

/* Video Section */
.section-video { padding: 3rem 2rem; text-align: center; background: var(--bg2); }
.video-container { max-width: 720px; margin: 1.5rem auto 0; }
.video-placeholder {
  border: 3px dashed var(--border); border-radius: 4px;
  padding: 4rem 2rem;
  display: flex; flex-direction: column; align-items: center; gap: 1rem;
  background: var(--surface);
}
.play-button {
  font-size: 2rem; width: 72px; height: 72px; border-radius: 50%;
  display: flex; align-items: center; justify-content: center;
  background: var(--a1); color: var(--bg); cursor: pointer;
  animation: pulse 2s ease-in-out infinite;
}

/* Map Section */
.section-map { padding: 3rem 2rem; text-align: center; }
.map-container { max-width: 720px; margin: 1.5rem auto 0; }
.map-placeholder {
  border: 3px dashed var(--border); border-radius: 4px;
  padding: 4rem 2rem;
  display: flex; flex-direction: column; align-items: center; gap: 0.75rem;
  background: var(--surface);
}
.map-pin { font-size: 2.5rem; animation: bounce-cta 1s ease-in-out infinite; }
.map-coords { font-family: var(--font-accent); color: var(--muted); font-size: 0.8rem; }
'''


def build_readme(gen: Generation) -> str:
    """Build README.txt with seed and generation info."""
    return f'''WORST WEBSITE GENERATOR — DISASTER REPORT
==========================================

Seed:      {gen.seed}
Version:   {gen.version}
Category:  {gen.settings.category}
Layout:    {gen.settings.layout_id}
Chaos:     {gen.settings.chaos_level}/10
Bonus:     {gen.bonus_element}
Generated: {gen.created_at}

HOW TO VIEW:
  Open index.html in any web browser.
  Works offline — no internet required.

HOW TO SHARE:
  Share the seed number ({gen.seed}) with someone who has the Flask app.
  Same seed always produces the same terrible page.

Generated by Worst Website Generator Flask
'''


def _build_css_vars(color, font) -> str:
    """Build inline CSS variables string."""
    return '; '.join([
        f'--bg: {color.background}',
        f'--bg2: {color.background_secondary}',
        f'--surface: {color.surface}',
        f'--text: {color.text}',
        f'--text2: {color.text_secondary}',
        f'--muted: {color.text_muted}',
        f'--a1: {color.accent1}',
        f'--a2: {color.accent2}',
        f'--a3: {color.accent3}',
        f'--border: {color.border}',
        f'--glow: {color.glow}',
        f'--danger: {color.danger}',
        f'--success: {color.success}',
        f'--font-heading: {font.heading_family}',
        f'--font-body: {font.body_family}',
        f'--font-accent: {font.accent_family}',
        f'--font-heading-weight: {font.heading_weight}',
        f'--font-body-weight: {font.body_weight}',
        f'--font-accent-weight: {font.accent_weight}',
    ])


def _escape_html(text: str) -> str:
    """Escape HTML special characters."""
    return (text
        .replace('&', '&amp;')
        .replace('<', '&lt;')
        .replace('>', '&gt;')
        .replace('"', '&quot;')
        .replace("'", '&#39;'))


def _build_section_html(section, gen) -> str:
    """Build HTML for a section."""
    if section.type == 'hero':
        canvas_html = '\n      <canvas id="hero-canvas"></canvas>' if gen.settings.chaos_level >= 4 else ''
        return f'''
    <section class="section-hero">{canvas_html}
      <span class="hero-badge">{_escape_html(section.body)}</span>
      <h1 class="hero-title">{_escape_html(gen.title)}</h1>
      <p class="hero-subtitle">{_escape_html(gen.subtitle)}</p>
      <div class="hero-ctas">
        <a href="#" class="btn-primary">{_escape_html(gen.cta_primary)}</a>
        <a href="#" class="btn-secondary">{_escape_html(gen.cta_secondary)}</a>
      </div>
    </section>
'''
    elif section.type == 'features':
        cards = ''.join(f'''
        <div class="feature-card">
          <span class="feature-icon">{_escape_html(item.icon)}</span>
          <h3>{_escape_html(item.title)}</h3>
          <p>{_escape_html(item.body)}</p>
        </div>''' for item in section.items)
        return f'''
    <section class="section">
      <h2 class="section-headline">{_escape_html(section.headline)}</h2>
      <div class="features-grid">{cards}
      </div>
    </section>
'''
    elif section.type == 'testimonials':
        cards = ''.join(f'''
        <div class="testimonial-card">
          <p class="quote">"{_escape_html(item.body)}"</p>
          <p class="testimonial-name">- {_escape_html(item.title)}</p>
          <p class="star-caption">{_escape_html(item.icon)}</p>
        </div>''' for item in section.items)
        return f'''
    <section class="section">
      <h2 class="section-headline">{_escape_html(section.headline)}</h2>
      <div class="testimonials-grid">{cards}
      </div>
    </section>
'''
    elif section.type == 'footer':
        return f'''
    <footer class="section-footer">
      <p class="footer-tagline">{_escape_html(section.body)}</p>
      <p class="footer-legal">{_escape_html(section.headline)}</p>
    </footer>
'''
    elif section.type == 'form':
        fields = ''.join(
            '<div class="form-field">' +
            '<label>' + _escape_html(fld.label) + ('<span class="req">*</span>' if fld.required else '') + '</label>' +
            '<input type="' + fld.field_type + '" placeholder="' + _escape_html(fld.placeholder) + '"' + (' required' if fld.required else '') + '>' +
            '</div>'
            for fld in section.form_fields
        )
        return f'''
    <section class="section">
      <h2 class="section-headline">{_escape_html(section.headline)}</h2>
      <form class="chaos-form" onsubmit="return handleChaosFormSubmit(event)">{fields}
        <button type="submit" class="form-submit">{_escape_html(section.body)}</button>
      </form>
    </section>
'''
    else:
        return f'''
    <section class="section">
      <h2 class="section-headline">{_escape_html(section.headline)}</h2>
      <p>{_escape_html(section.body)}</p>
    </section>
'''


def _build_ticker_html(gen) -> str:
    """Build ticker HTML with duplicate track for seamless CSS animation loop."""
    items = ''.join(
        f'<span class="ticker-item">{_escape_html(msg)} &nbsp;•&nbsp;</span>'
        for msg in gen.ticker_messages
    )
    return f'''
    <div class="ticker-bar" id="ticker-bar">
      <div class="ticker-track">{items}</div>
      <div class="ticker-track" aria-hidden="true">{items}</div>
    </div>
'''


def _build_cookie_banner_html() -> str:
    return '''
    <div class="cookie-banner" id="cookie-banner" hidden>
      <p>We use cookies, trackers, pixels, telemetry, and other technologies.</p>
      <button onclick="document.getElementById('cookie-banner').hidden=true">Accept All</button>
      <button>Manage Preferences</button>
    </div>
'''


def _build_newsletter_popup_html() -> str:
    return '''
    <div class="newsletter-popup" id="newsletter-popup" hidden>
      <h3>Subscribe to our newsletter!</h3>
      <p>Get updates on things you didn't ask for.</p>
      <form onsubmit="this.closest('[hidden]').hidden=true; return false;">
        <input type="email" placeholder="your@email.com" style="width:100%; padding:0.5rem; margin-bottom:1rem;">
        <button type="submit" class="btn-primary">Subscribe</button>
      </form>
    </div>
'''


def _build_urgency_bar_html() -> str:
    return '''
    <div class="urgency-bar" id="urgency-bar" hidden>
      <span>HURRY! </span><span id="urgency-countdown">10:00</span><span> remaining!</span>
    </div>
'''


def _build_exit_popup_html() -> str:
    return '''
    <div class="exit-popup" id="exit-popup" hidden>
      <h3>WAIT!</h3>
      <p>Don't leave yet! We have things!</p>
      <button onclick="document.getElementById('exit-popup').hidden=true">Fine, I'll stay</button>
    </div>
'''


def _build_floating_ad_html() -> str:
    return '''
    <div class="floating-ad" id="floating-ad" hidden>
      <strong>CLICK HERE!</strong>
      <p>You won't believe what happens next.</p>
    </div>
'''


def _build_purchase_toast_html() -> str:
    return '''
    <div class="purchase-toast" id="purchase-toast" hidden>
      Someone just bought something!
    </div>
'''


def _build_interruptions_js(gen) -> str:
    """Build JavaScript for interrupting elements — synced with live interruptions.js."""
    js = '''
    document.addEventListener('DOMContentLoaded', function() {
      var page = document.querySelector('.generated-page');
'''

    if gen.settings.interruptions.get('ticker'):
        js += '''
      var tickerEl = document.getElementById('ticker-bar');
      if (tickerEl) {
        tickerEl.removeAttribute('hidden');
        if (page) page.classList.add('has-ticker');
      }
'''

    if gen.settings.interruptions.get('urgency_bar'):
        js += '''
      var urgencyEl = document.getElementById('urgency-bar');
      if (urgencyEl) {
        urgencyEl.removeAttribute('hidden');
        if (page) page.classList.add('has-urgency');
        var seconds = 600 + Math.floor(Math.random() * 300);
        var display = document.getElementById('urgency-countdown');
        if (display) {
          setInterval(function() {
            seconds = seconds <= 1 ? 599 : seconds - 1;
            var m = Math.floor(seconds / 60);
            var s = seconds % 60;
            display.textContent = m + ':' + (s < 10 ? '0' : '') + s;
          }, 1000);
        }
      }
'''

    # Must run after both ticker and urgency are shown
    js += '''
      adjustTickerPosition();
'''

    if gen.settings.interruptions.get('cookie_banner'):
        js += '''
      setTimeout(function() {
        var el = document.getElementById('cookie-banner');
        if (el) el.removeAttribute('hidden');
      }, 1000);
'''

    if gen.settings.interruptions.get('newsletter_popup'):
        js += '''
      setTimeout(function() {
        var el = document.getElementById('newsletter-popup');
        if (el) el.removeAttribute('hidden');
      }, 5000);
'''

    if gen.settings.interruptions.get('exit_popup'):
        js += '''
      var exitShown = 0;
      document.addEventListener('mouseleave', function(e) {
        if (e.clientY < 5 && exitShown < 3) {
          exitShown++;
          var el = document.getElementById('exit-popup');
          if (el) el.removeAttribute('hidden');
        }
      });
'''

    if gen.settings.interruptions.get('floating_ad'):
        js += '''
      setTimeout(function() {
        var el = document.getElementById('floating-ad');
        if (el) {
          el.removeAttribute('hidden');
          setTimeout(function() { el.setAttribute('hidden', ''); }, 8000);
          setTimeout(function() {
            if (!el.hasAttribute('hidden')) return;
            el.removeAttribute('hidden');
            setTimeout(function() { el.setAttribute('hidden', ''); }, 8000);
          }, 12000);
        }
      }, 3000);
'''

    if gen.settings.interruptions.get('purchase_toasts'):
        js += '''
      var products = ['the Premium Plan', '3 months of Pro', 'the Enterprise Package',
                      'a consultation', 'the annual subscription', 'something (details TBD)'];
      function showToast() {
        var toast = document.getElementById('purchase-toast');
        if (toast) {
          toast.textContent = 'Someone just bought ' + products[Math.floor(Math.random() * products.length)] + '!';
          toast.removeAttribute('hidden');
          setTimeout(function() { toast.setAttribute('hidden', ''); }, 3500);
        }
        setTimeout(showToast, 4000 + Math.random() * 4000);
      }
      setTimeout(showToast, 6000);
'''

    js += '''
    });

    function adjustTickerPosition() {
      var ticker = document.getElementById('ticker-bar');
      var urgency = document.getElementById('urgency-bar');
      if (!ticker || ticker.hasAttribute('hidden')) return;
      if (urgency && !urgency.hasAttribute('hidden')) {
        ticker.style.top = '84px';
      }
    }
'''
    return js


def _build_bonus_elements_js(bonus_element) -> str:
    """Build JavaScript for bonus elements."""
    if bonus_element == 'cursor-trail':
        return '''
    document.addEventListener('mousemove', function(e) {
      var dot = document.createElement('div');
      dot.style.cssText = 'position:fixed;left:'+e.clientX+'px;top:'+e.clientY+'px;width:8px;height:8px;background:var(--a1,#F0F);border-radius:50%;pointer-events:none;z-index:99998;animation:trail-fade 0.6s forwards';
      document.body.appendChild(dot);
      setTimeout(function() { dot.remove(); }, 600);
    });
'''
    elif bonus_element == 'tab-title-changer':
        return '''
    var messages = ['WAIT', 'COME BACK', 'ARE U THERE', '👀', 'HELLO?'];
    var originalTitle = document.title;
    var i = 0;
    document.addEventListener('visibilitychange', function() {
      if (document.hidden) {
        document.title = messages[i++ % messages.length];
      } else {
        document.title = originalTitle;
      }
    });
'''
    elif bonus_element == 'bsod-on-cta':
        return '''
    document.querySelectorAll('.btn-primary').forEach(function(btn) {
      btn.addEventListener('click', function(e) {
        e.preventDefault();
        var bsod = document.createElement('div');
        bsod.style.cssText = 'position:fixed;inset:0;background:#0000AA;color:#FFF;font-family:monospace;display:flex;flex-direction:column;align-items:center;justify-content:center;z-index:999999;font-size:1rem;padding:2rem';
        bsod.innerHTML = '<h1 style="font-size:3rem">:(</h1><p>Your PC ran into a problem and needs to restart.</p><p style="margin-top:1rem">STOP: 0x0000WORST_WEBSITE_ERROR</p><button onclick="this.parentElement.remove()" style="margin-top:2rem;padding:0.5rem 1rem">Restart</button>';
        document.body.appendChild(bsod);
      });
    });
'''
    return ''


def _build_bad_interactions_js(chaos_level) -> str:
    """Build JavaScript for bad interactions."""
    js = ''
    
    if chaos_level >= 2:
        js += '''
    document.querySelectorAll('button, a').forEach(function(el) {
      el.addEventListener('click', function(e) {
        if (el.closest('.preview-control-bar')) return;
        e.preventDefault();
        var delay = 300 + Math.random() * 500;
        setTimeout(function() { el.dispatchEvent(new MouseEvent('click', {bubbles:true})); }, delay);
      }, {once:true});
    });
'''
    
    if chaos_level >= 4:
        js += '''
    document.querySelectorAll('.btn-primary, .form-submit').forEach(function(btn) {
      btn.addEventListener('mouseover', function() {
        if (Math.random() < 0.4) {
          var dx = (Math.random() - 0.5) * 80;
          var dy = (Math.random() - 0.5) * 40;
          btn.style.transform = 'translate(' + dx + 'px, ' + dy + 'px)';
        }
      });
      btn.addEventListener('mouseout', function() {
        btn.style.transform = '';
      });
    });
'''
    
    if chaos_level >= 7:
        js += '''
    var suppressScroll = false;
    window.addEventListener('wheel', function(e) {
      if (suppressScroll) return;
      if (Math.random() < 0.2) {
        e.preventDefault();
        suppressScroll = true;
        window.scrollBy(0, -e.deltaY * 2);
        setTimeout(function() { suppressScroll = false; }, 200);
      }
    }, {passive:false});
'''
    
    if chaos_level >= 9:
        js += '''
    var hue = 0;
    setInterval(function() {
      hue = (hue + 1) % 360;
      document.querySelector('.generated-page').style.filter = 'hue-rotate(' + hue + 'deg)';
    }, 50);
'''
    
    return js


def _build_canvas_js(chaos_level) -> str:
    """Build JavaScript for canvas graphics."""
    return '''
    (function() {
      var canvas = document.getElementById('hero-canvas');
      if (!canvas) return;
      var ctx = canvas.getContext('2d');
      canvas.width = canvas.offsetWidth || 800;
      canvas.height = canvas.offsetHeight || 300;
      
      var stars = [];
      for (var i = 0; i < 100; i++) {
        stars.push({
          x: Math.random() * canvas.width,
          y: Math.random() * canvas.height,
          r: Math.random() * 2,
          speed: 0.5 + Math.random() * 1.5
        });
      }
      
      function draw() {
        ctx.fillStyle = 'rgba(0,0,0,0.1)';
        ctx.fillRect(0, 0, canvas.width, canvas.height);
        ctx.fillStyle = '#FFF';
        stars.forEach(function(s) {
          ctx.beginPath();
          ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2);
          ctx.fill();
          s.y += s.speed;
          if (s.y > canvas.height) { s.y = 0; s.x = Math.random() * canvas.width; }
        });
        requestAnimationFrame(draw);
      }
      draw();
    })();
'''
