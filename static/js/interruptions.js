// interruptions.js - Popup/toast/ticker behaviors

document.addEventListener('DOMContentLoaded', () => {
  const interruptions = GENERATION?.settings?.interruptions ?? {};
  const page = document.querySelector('.generated-page');

  // Ticker - show immediately
  if (interruptions.ticker) {
    const el = document.getElementById('ticker-bar');
    if (el) {
      el.removeAttribute('hidden');
      page?.classList.add('has-ticker');
    }
  }

  // Urgency bar - show immediately
  if (interruptions.urgency_bar) {
    const el = document.getElementById('urgency-bar');
    if (el) {
      el.removeAttribute('hidden');
      page?.classList.add('has-urgency');
      startFakeCountdown();
    }
  }

  // Adjust ticker position when urgency bar is also active
  adjustTickerPosition();

  // Cookie banner - show after 1 second
  if (interruptions.cookie_banner) {
    setTimeout(() => {
      document.getElementById('cookie-banner')?.removeAttribute('hidden');
    }, 1000);
  }

  // Newsletter popup - show after 5 seconds
  if (interruptions.newsletter_popup) {
    setTimeout(() => {
      document.getElementById('newsletter-popup')?.removeAttribute('hidden');
    }, 5000);
  }

  // Exit intent popup - mouse leaves top of window
  if (interruptions.exit_popup) {
    let shown = 0;
    document.addEventListener('mouseleave', (e) => {
      if (e.clientY < 5 && shown < 3) {
        shown++;
        document.getElementById('exit-popup')?.removeAttribute('hidden');
      }
    });
  }

  // Floating ad - show after 3 seconds
  if (interruptions.floating_ad) {
    setTimeout(() => {
      const ad = document.getElementById('floating-ad');
      if (ad) {
        ad.removeAttribute('hidden');
        // Auto-dismiss and reappear
        setTimeout(() => ad.setAttribute('hidden', ''), 8000);
        setTimeout(() => {
          if (!ad.hasAttribute('hidden')) return;
          ad.removeAttribute('hidden');
          setTimeout(() => ad.setAttribute('hidden', ''), 8000);
        }, 12000);
      }
    }, 3000);
  }

  // Purchase toasts - cycle every 4-8 seconds
  if (interruptions.purchase_toasts) {
    const showToast = () => {
      const toast = document.getElementById('purchase-toast');
      if (toast) {
        const products = [
          "the Premium Plan", "3 months of Pro", "the Enterprise Package",
          "a consultation", "the annual subscription", "something (details TBD)"
        ];
        const product = products[Math.floor(Math.random() * products.length)];
        toast.querySelector('.toast-message').textContent = `Someone just bought ${product}!`;
        toast.removeAttribute('hidden');
        setTimeout(() => toast.setAttribute('hidden', ''), 3500);
      }
      const delay = 4000 + Math.random() * 4000;
      setTimeout(showToast, delay);
    };
    setTimeout(showToast, 6000);
  }
});

// Move ticker below urgency bar when both are active
function adjustTickerPosition() {
  const ticker = document.getElementById('ticker-bar');
  const urgency = document.getElementById('urgency-bar');
  if (!ticker || ticker.hasAttribute('hidden')) return;
  if (urgency && !urgency.hasAttribute('hidden')) {
    ticker.style.top = '84px'; // 48px control bar + 36px urgency bar
  }
}

function startFakeCountdown() {
  // Countdown timer that never reaches zero (resets at 0:01)
  let seconds = 600 + Math.floor(Math.random() * 300);
  const display = document.getElementById('urgency-countdown');
  if (!display) return;

  const tick = () => {
    seconds = seconds <= 1 ? 599 : seconds - 1;
    const m = Math.floor(seconds / 60);
    const s = seconds % 60;
    display.textContent = `${m}:${s.toString().padStart(2, '0')}`;
  };
  tick();
  setInterval(tick, 1000);
}
