"""Named presets and randomization. Full presets per design doc."""
from lib.chaos import GeneratorSettings, normalize_settings, seeded_rng, pick, pick_n, DEFAULT_SECTIONS, OPTIONAL_SECTIONS, CATEGORIES, LAYOUT_IDS


PRESETS: dict[str, dict] = {
    "maximum-chaos": {
        "name": "Maximum Chaos",
        "layout_id": "brutalist",
        "sections": ["hero","features","pricing","testimonials","faq","form","gallery","footer"],
        "color_scheme_id": "acid-synthwave",
        "font_scheme_id": "classic-disaster",
        "chaos_level": 10,
        "interruptions": {k: True for k in
            ["ticker","cookie_banner","exit_popup","newsletter_popup",
             "floating_ad","purchase_toasts","urgency_bar"]},
    },
    "corporate-hell": {
        "name": "Corporate Hell",
        "layout_id": "classic-vertical",
        "sections": ["hero","features","pricing","testimonials","form","footer"],
        "color_scheme_id": "windows-95",
        "font_scheme_id": "corporate-madness",
        "chaos_level": 5,
        "interruptions": {"ticker":False,"cookie_banner":True,"exit_popup":False,
                          "newsletter_popup":False,"floating_ad":False,
                          "purchase_toasts":True,"urgency_bar":True},
    },
    "retro-90s": {
        "name": "Retro 90s",
        "layout_id": "full-width-stacked",
        "sections": ["hero","features","gallery","form","footer"],
        "color_scheme_id": "geocities-lagoon",
        "font_scheme_id": "nineties-nostalgia",
        "chaos_level": 7,
        "interruptions": {"ticker":True,"cookie_banner":False,"exit_popup":False,
                          "newsletter_popup":False,"floating_ad":True,
                          "purchase_toasts":False,"urgency_bar":False},
    },
    "subtle-disaster": {
        "name": "Subtle Disaster",
        "layout_id": "classic-vertical",
        "sections": ["hero","features","testimonials","footer"],
        "color_scheme_id": "vaporwave-haze",
        "font_scheme_id": "too-many-weights",
        "chaos_level": 2,
        "interruptions": {k: False for k in
            ["ticker","cookie_banner","exit_popup","newsletter_popup",
             "floating_ad","purchase_toasts","urgency_bar"]},
    },
    "ai-saas-parody": {
        "name": "AI SaaS Parody",
        "layout_id": "split-screen",
        "sections": ["hero","features","pricing","faq","form","footer"],
        "color_scheme_id": "cyberpunk-yellow",
        "font_scheme_id": "condensed-expanded",
        "chaos_level": 6,
        "interruptions": {"ticker":True,"cookie_banner":True,"exit_popup":False,
                          "newsletter_popup":True,"floating_ad":False,
                          "purchase_toasts":True,"urgency_bar":True},
    },
    "hacker-terminal": {
        "name": "Hacker Terminal",
        "layout_id": "full-width-stacked",
        "sections": ["hero","features","form","footer"],
        "color_scheme_id": "green-phosphor",
        "font_scheme_id": "pixel-monospace",
        "chaos_level": 8,
        "interruptions": {"ticker":True,"cookie_banner":False,"exit_popup":False,
                          "newsletter_popup":False,"floating_ad":False,
                          "purchase_toasts":False,"urgency_bar":False},
    },
    "vintage-portfolio": {
        "name": "Vintage Portfolio",
        "layout_id": "split-screen",
        "sections": ["hero","gallery","testimonials","form","footer"],
        "color_scheme_id": "miami-vice",
        "font_scheme_id": "hipster-gone-wrong",
        "chaos_level": 4,
        "interruptions": {"ticker":True,"cookie_banner":False,"exit_popup":True,
                          "newsletter_popup":False,"floating_ad":False,
                          "purchase_toasts":False,"urgency_bar":False},
    },
    "rave-event": {
        "name": "Rave Event",
        "layout_id": "full-width-stacked",
        "sections": ["hero","pricing","form","footer"],
        "color_scheme_id": "halloween",
        "font_scheme_id": "all-caps-everything",
        "chaos_level": 9,
        "interruptions": {"ticker":True,"cookie_banner":False,"exit_popup":False,
                          "newsletter_popup":True,"floating_ad":False,
                          "purchase_toasts":True,"urgency_bar":True},
    },
}


def apply_preset(preset_id: str, category: str, seed: int) -> GeneratorSettings:
    """Apply a preset to create GeneratorSettings, overriding category and seed."""
    preset = PRESETS.get(preset_id, PRESETS["maximum-chaos"])
    return normalize_settings({**preset, "category": category, "seed": seed})


def randomize_everything() -> GeneratorSettings:
    """
    Generate fully random settings. Uses Python's global random for the seed,
    then uses seeded_rng(seed) for all subsequent choices.
    """
    import random as stdlib_random

    seed = stdlib_random.randint(1, 9_999_999)
    rng = seeded_rng(seed)

    extra_count = rng.randint(0, 4)
    extras = pick_n(rng, OPTIONAL_SECTIONS, extra_count)
    mid = list(DEFAULT_SECTIONS)
    mid = [s for s in mid if s not in ('hero', 'footer')]
    mid = mid + extras
    rng.shuffle(mid)

    # Import here to avoid circular imports
    from lib.color_schemes import COLOR_SCHEMES
    from lib.font_schemes import FONT_SCHEMES

    return GeneratorSettings(
        category=pick(rng, CATEGORIES),
        layout_id=pick(rng, LAYOUT_IDS),
        sections=["hero"] + mid + ["footer"],
        color_scheme_id=pick(rng, list(COLOR_SCHEMES.keys())),
        font_scheme_id=pick(rng, list(FONT_SCHEMES.keys())),
        chaos_level=rng.randint(0, 10),
        interruptions={
            'ticker':           rng.random() < 0.5,
            'cookie_banner':    rng.random() < 0.5,
            'exit_popup':       rng.random() < 0.4,
            'newsletter_popup': rng.random() < 0.4,
            'floating_ad':       rng.random() < 0.3,
            'purchase_toasts':   rng.random() < 0.5,
            'urgency_bar':       rng.random() < 0.5,
        },
        seed=seed,
    )
