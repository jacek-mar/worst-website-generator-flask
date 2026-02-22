"""Flask view routes."""
import dataclasses
from flask import Blueprint, render_template, abort, current_app

from lib.store import get_generation
from lib.color_schemes import get_color_scheme
from lib.font_schemes import get_font_scheme
from lib.layouts import LAYOUTS
from lib.section_types import SECTION_TYPES, BONUS_SECTION_TYPES
from lib.presets import PRESETS
from lib.chaos import CATEGORIES, DEFAULT_SECTIONS


views_bp = Blueprint("views", __name__)


# Category definitions for the wizard — emojis and descriptions match the prototype
CATEGORY_DATA = [
    {"id": "portfolio",  "name": "Portfolio",         "emoji": "💼", "description": "Show off your genius. Or pretend to."},
    {"id": "startup",    "name": "Startup / SaaS",    "emoji": "🚀", "description": "Disrupt something. Anything."},
    {"id": "product",    "name": "Product",            "emoji": "📦", "description": "Sell items people may or may not need."},
    {"id": "finance",    "name": "Finance / Crypto",   "emoji": "💰", "description": "Numbers go up (or down)."},
    {"id": "local",      "name": "Local Business",     "emoji": "🏪", "description": "Best service in town. Probably."},
    {"id": "event",      "name": "Event / Conference", "emoji": "🎟️", "description": "People will definitely show up."},
    {"id": "campaign",   "name": "Campaign",           "emoji": "📢", "description": "Change the world. Maybe."},
]


@views_bp.route("/")
def index():
    """Home page."""
    return render_template("index.html")


@views_bp.route("/generator")
def generator():
    """Generator wizard with all step data. Accepts ?restore=<b64> and ?step=<n>."""
    import base64 as _b64, json as _json
    from flask import request as _req
    from lib.color_schemes import COLOR_SCHEMES
    from lib.font_schemes import FONT_SCHEMES

    restore_data = None
    start_step = 1
    restore_b64 = _req.args.get('restore', '')
    if restore_b64:
        try:
            padded = restore_b64 + '=' * ((4 - len(restore_b64) % 4) % 4)
            restore_data = _json.loads(_b64.urlsafe_b64decode(padded))
            start_step = int(_req.args.get('step', 1))
        except Exception:
            restore_data = None

    return render_template(
        "generator.html",
        categories=CATEGORY_DATA,
        layouts=list(LAYOUTS.values()),
        section_types=SECTION_TYPES,
        default_sections=DEFAULT_SECTIONS,
        color_schemes=list(COLOR_SCHEMES.values()),
        font_schemes=list(FONT_SCHEMES.values()),
        presets=PRESETS,
        restore_data=restore_data,
        start_step=start_step,
    )


@views_bp.route("/preview/<string:gen_id>")
def preview(gen_id: str):
    """Preview generated page."""
    gen = get_generation(gen_id)
    if gen is None:
        abort(404)

    # Import here to avoid circular imports
    from lib.color_schemes import COLOR_SCHEMES
    from lib.font_schemes import FONT_SCHEMES
    from lib.section_types import SECTION_TYPES, BONUS_SECTION_TYPES

    color_scheme = get_color_scheme(gen.settings.color_scheme_id)
    font_scheme = get_font_scheme(gen.settings.font_scheme_id)

    # Combine all section types for lookup
    section_type_registry = {**SECTION_TYPES, **BONUS_SECTION_TYPES}

    # Convert to dict for JSON serialization
    generation_dict = dataclasses.asdict(gen)

    return render_template(
        "preview.html",
        generation=gen,
        generation_dict=generation_dict,
        color_scheme=color_scheme,
        font_scheme=font_scheme,
        section_type_registry=section_type_registry,
    )
