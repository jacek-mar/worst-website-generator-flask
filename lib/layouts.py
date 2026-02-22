"""
lib/layouts.py — Layout registry.
Adding a new layout = one dict entry here + one CSS class in templates.
"""
from dataclasses import dataclass


@dataclass
class Layout:
    id: str
    name: str
    description: str
    ascii_mockup: str


LAYOUTS: dict[str, Layout] = {
    "classic-vertical": Layout(
        id="classic-vertical",
        name="Classic Vertical",
        description="Header, stacked sections, footer. The reliable disaster.",
        ascii_mockup=(
            "┌──────────────┐\n"
            "│    HEADER    │\n"
            "│   SECTION    │\n"
            "│   SECTION    │\n"
            "│    FOOTER    │\n"
            "└──────────────┘"
        ),
    ),
    "full-width-stacked": Layout(
        id="full-width-stacked",
        name="Full Width Stacked",
        description="Edge-to-edge sections bleeding off screen.",
        ascii_mockup=(
            "━━━━━━━━━━━━━━━━\n"
            "   HERO BANNER\n"
            "━━━━━━━━━━━━━━━━\n"
            "  BIG SECTION\n"
            "━━━━━━━━━━━━━━━━"
        ),
    ),
    "split-screen": Layout(
        id="split-screen",
        name="Split Screen",
        description="Left and right halves fighting for attention.",
        ascii_mockup=(
            "┌───────┬───────┐\n"
            "│ LEFT  │ RIGHT │\n"
            "│ TEXT  │ IMAGE │\n"
            "│       │       │\n"
            "└───────┴───────┘"
        ),
    ),
    "brutalist": Layout(
        id="brutalist",
        name="Brutalist",
        description="Centered everything, big text, raw borders. Maximum impact.",
        ascii_mockup=(
            "┏━━━━━━━━━━━━━━━┓\n"
            "┃  ███ TEXT ███  ┃\n"
            "┃═══════════════┃\n"
            "┃  CONTENT HERE  ┃\n"
            "┗━━━━━━━━━━━━━━━┛"
        ),
    ),
    "coming-soon": Layout(
        id="coming-soon",
        name="Coming Soon",
        description="Single hero. Everything else is 'coming soon'.",
        ascii_mockup=(
            "╔═══════════════╗\n"
            "║               ║\n"
            "║  COMING SOON  ║\n"
            "║   subscribe   ║\n"
            "║               ║\n"
            "╚═══════════════╝"
        ),
    ),
}


def get_layout(layout_id: str) -> Layout:
    return LAYOUTS.get(layout_id, LAYOUTS["classic-vertical"])
