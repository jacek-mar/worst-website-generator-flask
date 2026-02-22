// bonus_elements.js - Bonus element behaviors

document.addEventListener('DOMContentLoaded', () => {
  const bonusElement = BONUS_ELEMENT || '';
  
  switch (bonusElement) {
    case 'cursor-trail':
      initCursorTrail();
      break;
    case 'tab-title-changer':
      initTabTitleChanger();
      break;
    case 'bsod-on-cta':
      initBsodOnCta();
      break;
    case 'boot-sequence':
      initBootSequence();
      break;
    case 'retro-hit-counter':
      initRetroHitCounter();
      break;
    case 'scrollbar-invisible':
      initScrollbarInvisible();
      break;
    case 'under-construction':
      initUnderConstruction();
      break;
    case 'web-ring':
      initWebRing();
      break;
    case 'midi-player':
      initMidiPlayer();
      break;
    case 'ascii-animation':
      initAsciiAnimation();
      break;
  }
});

function initCursorTrail() {
  // Sparkle dots follow the cursor
  document.addEventListener('mousemove', (e) => {
    const dot = document.createElement('div');
    dot.style.cssText = `
      position:fixed; left:${e.clientX}px; top:${e.clientY}px;
      width:8px; height:8px; background:var(--a1,#FF00FF);
      border-radius:50%; pointer-events:none; z-index:99998;
      animation:trail-fade 0.6s forwards;
    `;
    document.body.appendChild(dot);
    setTimeout(() => dot.remove(), 600);
  });
  
  // Inject keyframes
  const style = document.createElement('style');
  style.textContent = '@keyframes trail-fade { to { opacity:0; transform:scale(0); } }';
  document.head.appendChild(style);
}

function initTabTitleChanger() {
  const messages = ['WAIT', 'COME BACK', 'ARE U THERE', '👀', 'HELLO?', 'PLEASE'];
  let i = 0;
  const originalTitle = document.title;
  
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) {
      const cycle = setInterval(() => {
        document.title = messages[i % messages.length];
        i++;
      }, 1500);
      
      // Restore on return
      const restore = () => {
        clearInterval(cycle);
        document.title = originalTitle;
        document.removeEventListener('visibilitychange', restore);
      };
      document.addEventListener('visibilitychange', restore);
    }
  });
}

function initBsodOnCta() {
  // BSOD triggers on primary CTA click
  document.querySelectorAll('.btn-primary, .hero-cta-primary, .form-submit').forEach(btn => {
    btn.addEventListener('click', (e) => {
      e.preventDefault();
      const bsod = document.createElement('div');
      bsod.style.cssText = `
        position:fixed; inset:0; background:#0000AA; color:#FFFFFF;
        font-family:'Courier New',monospace; display:flex;
        flex-direction:column; align-items:center; justify-content:center;
        z-index:999999; font-size:1rem; padding:2rem;
      `;
      bsod.innerHTML = `
        <h1 style="font-size:3rem;margin-bottom:1rem">:(</h1>
        <p>Your PC ran into a problem and needs to restart.</p>
        <p style="margin-top:1rem">STOP: 0x0000WORST_WEBSITE_ERROR</p>
        <p style="margin-top:2rem;color:#AAAAFF">0% complete</p>
        <button onclick="this.parentElement.remove()"
                style="margin-top:2rem;padding:0.5rem 1rem;background:#FFFFFF;
                       color:#0000AA;border:none;cursor:pointer;">
          Restart (Just Kidding)
        </button>
      `;
      document.body.appendChild(bsod);
    });
  });
}

function initBootSequence() {
  // Show boot sequence before revealing content
  const content = document.querySelector('.generated-page');
  if (!content) return;
  
  const boot = document.createElement('div');
  boot.id = 'boot-sequence';
  boot.style.cssText = `
    position:fixed; inset:0; background:#000; color:#00FF00;
    font-family:'Courier New',monospace; padding:2rem;
    z-index:999999; overflow-y:auto;
  `;
  
  const lines = [
    "BIOS Date 02/21/26 12:34:56 Ver: 08.00.15",
    "CPU: Quantum Processor @ 4.20GHz",
    "Memory Test: 643892K OK",
    "Detecting hardware... Found everything (some assembly required)",
    "Loading operating system... Just kidding, loading this page instead",
    "Initializing chaos engine...",
    "Generating terrible website...",
    "Applying color schemes... (so sorry)",
    "Loading fonts... Impact + Papyrus detected. Good luck.",
    "All systems nominal. Or not.",
    "",
    "Press any key to continue... (don't bother, it's already loaded)"
  ];
  
  boot.innerHTML = lines.join('<br>');
  document.body.appendChild(boot);
  
  setTimeout(() => {
    boot.style.transition = 'opacity 1s';
    boot.style.opacity = '0';
    setTimeout(() => boot.remove(), 1000);
  }, 4000);
}

function initRetroHitCounter() {
  // Add a hit counter to the page
  const hero = document.querySelector('.section-hero');
  if (!hero) return;
  
  const counter = document.createElement('div');
  counter.className = 'hit-counter';
  counter.style.cssText = `
    position:absolute; bottom:10px; right:10px;
    background:#000; color:#00FF00;
    font-family:'Courier New',monospace;
    padding:5px 10px; font-size:14px;
    border:2px solid #00FF00;
  `;
  
  const hits = Math.floor(Math.random() * 900000) + 100000;
  counter.textContent = `👁️ ${hits.toLocaleString()} visitors`;
  hero.appendChild(counter);
}

function initScrollbarInvisible() {
  // Make scrollbar match background (hard to use)
  const style = document.createElement('style');
  style.textContent = `
    ::-webkit-scrollbar { width: 8px; }
    ::-webkit-scrollbar-track { background: var(--bg); }
    ::-webkit-scrollbar-thumb { background: var(--bg); border-radius: 4px; }
    ::-webkit-scrollbar-thumb:hover { background: var(--a1); }
  `;
  document.head.appendChild(style);
}

function initUnderConstruction() {
  // Add under construction banner to nav
  const nav = document.querySelector('.bad-nav');
  if (!nav) return;
  
  const banner = document.createElement('div');
  banner.className = 'under-construction';
  banner.style.cssText = `
    background: repeating-linear-gradient(
      45deg,
      var(--a1),
      var(--a1) 10px,
      var(--bg) 10px,
      var(--bg) 20px
    );
    color: var(--text);
    text-align: center;
    padding: 5px;
    font-family: var(--font-accent);
    font-weight: bold;
  `;
  banner.textContent = '🚧 UNDER CONSTRUCTION 🚧 (Since approximately now)';
  nav.prepend(banner);
}

function initWebRing() {
  // Add web ring navigation
  const nav = document.querySelector('.bad-nav .nav-links');
  if (!nav) return;
  
  const ring = document.createElement('div');
  ring.className = 'web-ring';
  ring.style.cssText = `
    display:flex; justify-content:space-between;
    padding:10px; background:var(--surface);
    border:2px solid var(--border);
    margin-top:10px;
  `;
  ring.innerHTML = `
    <a href="#">← Previous</a>
    <span>🔗 Web Ring 🔗</span>
    <a href="#">Next →</a>
  `;
  nav.parentNode.appendChild(ring);
}

function initMidiPlayer() {
  // Add fake MIDI player bar
  const footer = document.querySelector('.section-footer');
  if (!footer) return;
  
  const player = document.createElement('div');
  player.className = 'midi-player';
  player.style.cssText = `
    position:fixed; bottom:0; left:0; right:0;
    background:linear-gradient(90deg, var(--a1), var(--a2), var(--a3));
    padding:10px 20px; display:flex;
    align-items:center; gap:15px;
    font-family:monospace; color:var(--bg);
    z-index:9999;
  `;
  
  player.innerHTML = `
    <span>⏯️</span>
    <span>Now Playing: ambient_loop.mp3</span>
    <span style="margin-left:auto">🔊 ████░░</span>
  `;
  document.body.appendChild(player);
}

function initAsciiAnimation() {
  // Add ASCII animation to hero
  const hero = document.querySelector('.section-hero');
  if (!hero) return;
  
  const ascii = document.createElement('div');
  ascii.className = 'ascii-animation';
  ascii.style.cssText = `
    font-family:monospace; font-size:12px;
    line-height:1; white-space:pre;
    color:var(--a1); text-align:center;
    margin:20px 0;
  `;
  
  const frames = [
    `
   /\\
  /  \\
 /    \\
/______\\
`,
    `
   /\\
  /  \\
 / ++\\
/______\\
`,
    `
   /\\
  /**\\
 /****\\
/______\\
`
  ];
  
  let frame = 0;
  ascii.textContent = frames[0];
  hero.appendChild(ascii);
  
  setInterval(() => {
    frame = (frame + 1) % frames.length;
    ascii.textContent = frames[frame];
  }, 500);
}
