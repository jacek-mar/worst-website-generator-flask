"""
lib/section_types.py — Section type registry.
Adding a new section = one dict entry here + one template file.
"""
from dataclasses import dataclass


@dataclass
class SectionTypeMeta:
    id: str
    name: str
    required: bool
    template: str      # path relative to templates/partials/


SECTION_TYPES: dict[str, SectionTypeMeta] = {
    "hero":         SectionTypeMeta("hero",         "Hero Banner",       True,  "sections/hero.html"),
    "features":     SectionTypeMeta("features",     "Features",          False, "sections/features.html"),
    "testimonials": SectionTypeMeta("testimonials", "Testimonials",      False, "sections/testimonials.html"),
    "faq":          SectionTypeMeta("faq",          "FAQ",               False, "sections/faq.html"),
    "form":         SectionTypeMeta("form",         "Contact / Sign Up", False, "sections/form.html"),
    "pricing":      SectionTypeMeta("pricing",      "Pricing",           False, "sections/pricing.html"),
    "gallery":      SectionTypeMeta("gallery",      "Gallery",           False, "sections/gallery.html"),
    "video":        SectionTypeMeta("video",        "Video",             False, "sections/video.html"),
    "map":          SectionTypeMeta("map",          "Map / Location",    False, "sections/map.html"),
    "footer":       SectionTypeMeta("footer",       "Footer",            True,  "sections/footer.html"),
}

BONUS_SECTION_TYPES: dict[str, SectionTypeMeta] = {
    "stats":        SectionTypeMeta("stats",       "Stats",           False, "bonus_sections/stats.html"),
    "team":         SectionTypeMeta("team",        "Team",            False, "bonus_sections/team.html"),
    "comparison":   SectionTypeMeta("comparison",  "Comparison",      False, "bonus_sections/comparison.html"),
    "blog-preview": SectionTypeMeta("blog-preview","Blog Preview",    False, "bonus_sections/blog_preview.html"),
    "timeline":     SectionTypeMeta("timeline",    "Timeline",        False, "bonus_sections/timeline.html"),
}

ALL_SECTION_TYPES: dict[str, SectionTypeMeta] = {**SECTION_TYPES, **BONUS_SECTION_TYPES}


def get_section_type(type_id: str) -> SectionTypeMeta | None:
    return ALL_SECTION_TYPES.get(type_id)
