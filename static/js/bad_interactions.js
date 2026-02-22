// bad_interactions.js - Chaos behaviors scaled by CHAOS_LEVEL

document.addEventListener('DOMContentLoaded', () => {
  const chaos = CHAOS_LEVEL ?? 0;

  if (chaos >= 2) addClickDelay();
  if (chaos >= 4) addButtonDodge();
  if (chaos >= 5) addCursorMismatch();
  if (chaos >= 6) addTextShake();
  if (chaos >= 7) addScrollChaos();
  if (chaos >= 9) addHueRotation();
});

function addClickDelay() {
  document.querySelectorAll('button:not(.preview-control-bar *), a').forEach(el => {
    if (el.closest('.preview-control-bar')) return;
    
    el.addEventListener('click', (e) => {
      if (el.closest('.preview-control-bar')) return;
      e.preventDefault();
      e.stopPropagation();
      const delay = 300 + Math.random() * 500;
      setTimeout(() => el.dispatchEvent(new MouseEvent('click', {bubbles:true})), delay);
    }, {once: true});
  });
}

function addButtonDodge() {
  document.querySelectorAll('.btn-primary, .form-submit, .hero-cta, .cta-button').forEach(btn => {
    if (btn.closest('.preview-control-bar')) return;
    
    btn.addEventListener('mouseover', () => {
      if (Math.random() < 0.4) {
        const dx = (Math.random() - 0.5) * 80;
        const dy = (Math.random() - 0.5) * 40;
        btn.style.transform = `translate(${dx}px, ${dy}px)`;
        btn.style.transition = 'transform 0.1s';
      }
    });
    
    btn.addEventListener('mouseout', () => {
      btn.style.transform = '';
    });
  });
}

function addCursorMismatch() {
  // Buttons get not-allowed cursor
  document.querySelectorAll('button, .btn-primary, .form-submit').forEach(el => {
    if (el.closest('.preview-control-bar')) return;
    el.style.cursor = 'not-allowed';
  });
  
  // Regular text gets pointer cursor
  document.querySelectorAll('p, h1, h2, h3, h4, h5, h6, li').forEach(el => {
    if (el.closest('.preview-control-bar')) return;
    el.style.cursor = 'pointer';
  });
}

function addTextShake() {
  document.querySelectorAll('h1, h2, h3, h4').forEach(el => {
    if (el.closest('.preview-control-bar')) return;
    
    el.addEventListener('mouseover', () => {
      el.style.animation = 'shake 0.5s infinite';
    });
    
    el.addEventListener('mouseout', () => {
      el.style.animation = '';
    });
  });
  
  // Inject shake keyframes
  const style = document.createElement('style');
  style.textContent = `
    @keyframes shake {
      0%, 100% { transform: translateX(0); }
      25% { transform: translateX(-4px) rotate(-1deg); }
      75% { transform: translateX(4px) rotate(1deg); }
    }
  `;
  document.head.appendChild(style);
}

function addScrollChaos() {
  // Occasionally reverse scroll direction
  let suppress = false;
  
  window.addEventListener('wheel', (e) => {
    if (suppress) return;
    if (Math.random() < 0.2) {
      e.preventDefault();
      suppress = true;
      window.scrollBy(0, -e.deltaY * 2);
      setTimeout(() => { suppress = false; }, 200);
    }
  }, { passive: false });
}

function addHueRotation() {
  const page = document.querySelector('.generated-page');
  if (!page) return;
  
  let hue = 0;
  setInterval(() => {
    hue = (hue + 1) % 360;
    page.style.filter = `hue-rotate(${hue}deg)`;
  }, 50);
}
