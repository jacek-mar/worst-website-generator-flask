"""
lib/chaos.py — Core types, RNG engine, generation logic.
All randomness flows through random.Random(seed) — deterministic per seed.
"""
from __future__ import annotations

import time
import datetime
import random as stdlib_random
from dataclasses import dataclass, field


# ── Canonical ID lists ────────────────────────────────────────────────────────

CATEGORIES: list[str] = [
    "portfolio", "startup", "product", "finance", "local", "event", "campaign"
]

LAYOUT_IDS: list[str] = [
    "classic-vertical", "full-width-stacked", "split-screen", "brutalist", "coming-soon"
]

SECTION_TYPES_LIST: list[str] = [
    "hero", "features", "pricing", "testimonials", "faq",
    "form", "gallery", "video", "map", "footer",
]

BONUS_SECTION_TYPES_LIST: list[str] = [
    "stats", "team", "comparison", "blog-preview", "timeline"
]

BONUS_ELEMENTS: list[str] = [
    "ascii-animation", "retro-hit-counter", "bsod-on-cta", "boot-sequence",
    "cursor-trail", "tab-title-changer", "scrollbar-invisible",
    "under-construction", "web-ring", "midi-player",
]

DEFAULT_SECTIONS: list[str] = ["hero", "features", "testimonials", "form", "footer"]
OPTIONAL_SECTIONS: list[str] = ["pricing", "faq", "gallery", "video", "map"]

SECTION_ITEM_RANGES: dict[str, tuple[int, int]] = {
    "features":     (2, 6),
    "testimonials": (2, 4),
    "pricing":      (2, 4),
    "faq":          (3, 7),
    "form":         (3, 12),
    "gallery":      (4, 9),
    "stats":        (3, 5),
    "team":         (3, 5),
    "comparison":   (4, 8),
    "blog-preview": (2, 4),
    "timeline":     (4, 7),
}

# ── Dataclasses ───────────────────────────────────────────────────────────────

@dataclass
class GeneratorSettings:
    category: str
    layout_id: str
    sections: list[str]
    color_scheme_id: str
    font_scheme_id: str
    chaos_level: int          # 0–10
    interruptions: dict       # keys: ticker, cookie_banner, exit_popup,
                              #        newsletter_popup, floating_ad,
                              #        purchase_toasts, urgency_bar
    seed: int


@dataclass
class GeneratedItem:
    title: str
    body: str
    icon: str = ""


@dataclass
class FormField:
    label: str
    field_type: str           # text | email | number | select | checkbox | textarea
    required: bool
    placeholder: str = ""
    why_required: str = ""


@dataclass
class GeneratedSection:
    type: str
    headline: str
    body: str
    item_count: int
    items: list[GeneratedItem] = field(default_factory=list)
    form_fields: list[FormField] = field(default_factory=list)


@dataclass
class Generation:
    id: str
    seed: int
    version: int
    created_at: str
    settings: GeneratorSettings
    bonus_element: str
    bonus_section_types: list[str]
    title: str
    subtitle: str
    cta_primary: str
    cta_secondary: str
    sections: list[GeneratedSection]
    nav_labels: list[str]
    ticker_messages: list[str]

    def to_dict(self) -> dict:
        import dataclasses
        return dataclasses.asdict(self)


# ── RNG helpers ───────────────────────────────────────────────────────────────

def seeded_rng(seed: int) -> stdlib_random.Random:
    """Return a seeded Random instance. Same seed → same sequence."""
    return stdlib_random.Random(seed)


def pick(rng: stdlib_random.Random, lst: list):
    """Pick one random element from a list."""
    if not lst:
        raise ValueError("Cannot pick from empty list")
    return rng.choice(lst)


def pick_n(rng: stdlib_random.Random, lst: list, n: int) -> list:
    """Pick N unique elements (no repetition)."""
    return rng.sample(lst, min(n, len(lst)))


def rand_between(rng: stdlib_random.Random, min_val: int, max_val: int) -> int:
    """Random integer in [min_val, max_val] inclusive."""
    return rng.randint(min_val, max_val)


def shuffle_copy(rng: stdlib_random.Random, lst: list) -> list:
    """Return a shuffled copy without mutating original."""
    copy = list(lst)
    rng.shuffle(copy)
    return copy


# ── Content helpers ───────────────────────────────────────────────────────────

def weird_caps(rng: stdlib_random.Random, text: str) -> str:
    """
    Randomly capitalize some words in text, seeded for determinism.
    12% chance ALL CAPS, 10% chance Title Case, rest unchanged.
    Never use random.random() — always use the provided rng.
    """
    words = text.split(" ")
    result = []
    for word in words:
        if not word:
            result.append(word)
            continue
        r = rng.random()
        if r < 0.12:
            result.append(word.upper())
        elif r < 0.22:
            result.append(word.capitalize())
        else:
            result.append(word)
    return " ".join(result)


# ── Settings helpers ──────────────────────────────────────────────────────────

_DEFAULT_INTERRUPTIONS: dict = {
    "ticker": False,
    "cookie_banner": False,
    "exit_popup": False,
    "newsletter_popup": False,
    "floating_ad": False,
    "purchase_toasts": False,
    "urgency_bar": False,
}


def normalize_settings(s: dict) -> GeneratorSettings:
    """Apply defaults to a partial settings dict."""
    return GeneratorSettings(
        category=s.get("category", "portfolio"),
        layout_id=s.get("layout_id", "classic-vertical"),
        sections=s.get("sections", list(DEFAULT_SECTIONS)),
        color_scheme_id=s.get("color_scheme_id", "geocities-lagoon"),
        font_scheme_id=s.get("font_scheme_id", "classic-disaster"),
        chaos_level=int(s.get("chaos_level", 5)),
        interruptions={**_DEFAULT_INTERRUPTIONS, **s.get("interruptions", {})},
        seed=int(s.get("seed", 12345)),
    )


def worsen_settings(settings: GeneratorSettings) -> GeneratorSettings:
    """
    Increment chaos_level by 1 (max 10) and auto-enable interruptions
    at each threshold. Returns a new GeneratorSettings — does not mutate.
    """
    import dataclasses
    next_chaos = min(10, settings.chaos_level + 1)
    interruptions = dict(settings.interruptions)
    if next_chaos >= 2:  interruptions["ticker"]           = True
    if next_chaos >= 3:  interruptions["purchase_toasts"]  = True
    if next_chaos >= 4:  interruptions["urgency_bar"]      = True
    if next_chaos >= 5:  interruptions["newsletter_popup"] = True
    if next_chaos >= 6:  interruptions["cookie_banner"]    = True
    if next_chaos >= 7:  interruptions["exit_popup"]       = True
    if next_chaos >= 8:  interruptions["floating_ad"]      = True
    return dataclasses.replace(
        settings, chaos_level=next_chaos, interruptions=interruptions
    )


# ── Section builder (internal) ────────────────────────────────────────────────

def _build_section(
    rng: stdlib_random.Random,
    section_type: str,
    item_count: int,
    pools,           # ContentPool — imported lazily to avoid circular import
) -> GeneratedSection:
    """Build a GeneratedSection for the given type using the content pools."""

    items: list[GeneratedItem] = []
    form_fields: list[FormField] = []
    headline = ""
    body = ""

    if section_type == "features":
        headline = pick(rng, pools.features.section_titles)
        items = [
            GeneratedItem(
                title=pools.features.card_headlines[i % len(pools.features.card_headlines)],
                body=pools.features.card_bodies[i % len(pools.features.card_bodies)],
                icon=["🚀", "⚡", "🔒", "📊", "🎯", "💎"][i % 6],
            )
            for i in range(item_count)
        ]

    elif section_type == "testimonials":
        headline = pick(rng, pools.testimonials.section_titles)
        items = [
            GeneratedItem(
                title=pools.testimonials.names[i % len(pools.testimonials.names)],
                body=pools.testimonials.quotes[i % len(pools.testimonials.quotes)],
                icon=pools.testimonials.star_captions[i % len(pools.testimonials.star_captions)],
            )
            for i in range(item_count)
        ]

    elif section_type == "faq":
        headline = pick(rng, pools.faq.section_titles)
        items = [
            GeneratedItem(
                title=pools.faq.questions[i % len(pools.faq.questions)],
                body=pools.faq.answers[i % len(pools.faq.answers)],
            )
            for i in range(item_count)
        ]

    elif section_type == "form":
        headline = pick(rng, pools.form.section_titles)
        field_types = ["text", "email", "text", "number", "text", "textarea"]
        form_fields = [
            FormField(
                label=pools.form.field_labels[i % len(pools.form.field_labels)],
                field_type=field_types[i % len(field_types)],
                required=i < 3,
                placeholder=pools.form.placeholders[i % len(pools.form.placeholders)],
                why_required="Required for legal reasons we cannot disclose." if i < 2 else "",
            )
            for i in range(item_count)
        ]

    elif section_type == "stats":
        items = [
            GeneratedItem(
                title=pick(rng, pools.stats.labels),
                body=pick(rng, pools.stats.values),
                icon=pick(rng, pools.stats.captions),
            )
            for _ in range(item_count)
        ]

    elif section_type == "team":
        # All team members are named Alex — intentional joke
        titles = [
            "Chief Executive Alex", "Lead Developer (Also Named Alex)",
            "Director of Alexness", "Head of Alex Operations",
            "Senior Alex Strategist",
        ]
        items = [
            GeneratedItem(
                title=f"Alex — {titles[i % len(titles)]}",
                body="Alex joined us from a previous role where Alex also worked with Alex.",
                icon="👤",
            )
            for i in range(item_count)
        ]

    elif section_type == "comparison":
        rows = [
            "Does The Thing", "Fast (We Measured)", "GDPR Probably",
            "Award-Winning (Self-Awarded)", "Supports Synergy",
            "Has A Mobile App", "AI-Powered", "24/7 Support",
        ]
        items = [
            GeneratedItem(
                title=rows[i % len(rows)],
                body="✅",   # "Us" column — always yes
                icon="❌",   # "Them" column — always no
            )
            for i in range(item_count)
        ]

    elif section_type == "blog-preview":
        blog_titles = [
            "10 Things That Will Change [INDUSTRY] Forever",
            "We Asked An AI To Write This. It Did.",
            "The Future Of [THING] Is Here (And It's Us)",
            "Why Everyone Is Wrong About [TOPIC] (Except Us)",
        ]
        items = [
            GeneratedItem(
                title=blog_titles[i % len(blog_titles)],
                body="Yesterday",
                icon="📝",
            )
            for i in range(item_count)
        ]

    elif section_type == "timeline":
        events = [
            "Founded Company (By Accident)",
            "First Customer (Counted Twice)",
            "Reached Break-Even (Definition Revised)",
            "Series A (Still Closing)",
            "Pivoted (For Unrelated Reasons)",
            "World Domination (Q3, Revised)",
            "IPO (Planned)",
        ]
        items = [
            GeneratedItem(
                title=events[i % len(events)],
                body="✅ Completed" if i % 3 != 0 else "🔜 Upcoming",
                icon=f"202{5 + i}",
            )
            for i in range(item_count)
        ]

    elif section_type == "footer":
        body = pick(rng, pools.footer.taglines)

    elif section_type == "hero":
        pass  # Hero content comes from Generation top-level fields

    return GeneratedSection(
        type=section_type,
        headline=headline,
        body=body,
        item_count=item_count,
        items=items,
        form_fields=form_fields,
    )


# ── Main page generator ───────────────────────────────────────────────────────

def generate_page(seed: int, settings: GeneratorSettings) -> Generation:
    """
    Generate a complete bad page from seed + settings.
    Fully deterministic — same seed + settings → same Generation.
    """
    from lib.page_types import get_content_pools
    from lib.ticker_messages import TICKER_MESSAGES

    rng = seeded_rng(seed)
    pools = get_content_pools(settings.category)

    # Top-level content
    title = weird_caps(rng, pick(rng, pools.hero.headlines))
    subtitle = pick(rng, pools.hero.subheadlines)
    cta_primary = pick(rng, pools.hero.cta_primary)
    cta_secondary = pick(rng, pools.hero.cta_secondary)

    # Bonus element (1 of 10)
    bonus_element = pick(rng, BONUS_ELEMENTS)

    # Bonus sections (1 or 2 of 5)
    bonus_count = 1 if rng.random() < 0.4 else 2
    bonus_section_types = pick_n(rng, BONUS_SECTION_TYPES_LIST, bonus_count)

    # Nav labels (shuffled)
    nav_labels = shuffle_copy(rng, pools.nav.link_labels)

    # Ticker messages
    ticker_msgs = TICKER_MESSAGES.get(settings.category, TICKER_MESSAGES.get("startup", []))

    # Build interleaved section list
    user_mids = [s for s in settings.sections if s not in ("hero", "footer")]
    insert_at = rand_between(rng, 1, max(1, len(user_mids) - 1)) if user_mids else 1
    mid = user_mids[:insert_at] + bonus_section_types + user_mids[insert_at:]
    all_sections = ["hero"] + mid + ["footer"]

    # Generate each section
    sections: list[GeneratedSection] = []
    for stype in all_sections:
        item_range = SECTION_ITEM_RANGES.get(stype)
        item_count = rand_between(rng, *item_range) if item_range else 3
        sections.append(_build_section(rng, stype, item_count, pools))

    ts_ms = int(time.time() * 1000)
    return Generation(
        id=f"{seed}-{ts_ms}",
        seed=seed,
        version=1,
        created_at=datetime.datetime.utcnow().isoformat() + "Z",
        settings=settings,
        bonus_element=bonus_element,
        bonus_section_types=bonus_section_types,
        title=title,
        subtitle=subtitle,
        cta_primary=cta_primary,
        cta_secondary=cta_secondary,
        sections=sections,
        nav_labels=nav_labels,
        ticker_messages=ticker_msgs,
    )
