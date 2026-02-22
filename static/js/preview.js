// preview.js - Preview page JavaScript

// Handle form submission with fake success message
function handleChaosFormSubmit(event) {
  event.preventDefault();
  
  const messages = [
    "Thanks! (Not really.)",
    "Your submission has been received. We're doing nothing with it.",
    "Success! We'll definitely follow up. Eventually.",
    "Done! Don't expect a confirmation email. Or any email.",
    "Received! Our team is... somewhere."
  ];
  
  const message = messages[Math.floor(Math.random() * messages.length)];
  alert(message);
  
  // Reset form
  event.target.reset();
  
  return false;
}

// Nav shuffle on load
document.addEventListener('DOMContentLoaded', () => {
  const nav = document.getElementById('bad-nav');
  if (!nav) return;
  
  const links = Array.from(nav.querySelectorAll('.nav-link'));
  // Shuffle link text labels
  const labels = links.map(l => l.textContent);
  for (let i = labels.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [labels[i], labels[j]] = [labels[j], labels[i]];
  }
  links.forEach((l, i) => { l.textContent = labels[i]; });

  // Re-shuffle every 7 seconds
  setInterval(() => {
    for (let i = labels.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [labels[i], labels[j]] = [labels[j], labels[i]];
    }
    links.forEach((l, i) => { l.textContent = labels[i]; });
  }, 7000);
});
