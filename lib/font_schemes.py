"""Font schemes registry. 10 schemes per design doc."""
from dataclasses import dataclass


@dataclass
class FontScheme:
    id: str
    name: str
    heading_family: str
    body_family: str
    accent_family: str
    heading_weight: str
    body_weight: str
    accent_weight: str
    google_fonts_url: str = ""   # empty = no Google Fonts needed (system fonts only)

    def to_css_vars(self) -> str:
        return '; '.join([
            f'--font-heading: {self.heading_family}',
            f'--font-body: {self.body_family}',
            f'--font-accent: {self.accent_family}',
            f'--font-heading-weight: {self.heading_weight}',
            f'--font-body-weight: {self.body_weight}',
            f'--font-accent-weight: {self.accent_weight}',
        ])


FONT_SCHEMES: dict[str, FontScheme] = {

    "classic-disaster": FontScheme(
        id="classic-disaster", name="Classic Disaster",
        heading_family="Impact, fantasy",
        body_family="'Comic Sans MS', cursive",
        accent_family="Papyrus, fantasy",
        heading_weight="900", body_weight="400", accent_weight="400",
        google_fonts_url="",  # all system fonts
    ),

    "corporate-madness": FontScheme(
        id="corporate-madness", name="Corporate Madness",
        heading_family="'Arial Black', sans-serif",
        body_family="'Times New Roman', serif",
        accent_family="'Courier New', monospace",
        heading_weight="900", body_weight="400", accent_weight="400",
        google_fonts_url="",
    ),

    "hipster-gone-wrong": FontScheme(
        id="hipster-gone-wrong", name="Hipster Gone Wrong",
        heading_family="Lobster, cursive",
        body_family="Verdana, sans-serif",
        accent_family="Oswald, sans-serif",
        heading_weight="400", body_weight="400", accent_weight="600",
        google_fonts_url="https://fonts.googleapis.com/css2?family=Lobster&family=Oswald:wght@600&display=swap",
    ),

    "nineties-nostalgia": FontScheme(
        id="nineties-nostalgia", name="90s Nostalgia",
        heading_family="'Trebuchet MS', sans-serif",
        body_family="Georgia, serif",
        accent_family="'Comic Sans MS', cursive",
        heading_weight="700", body_weight="400", accent_weight="400",
        google_fonts_url="",
    ),

    "all-caps-everything": FontScheme(
        id="all-caps-everything", name="All Caps Everything",
        heading_family="Impact, fantasy",
        body_family="Impact, fantasy",
        accent_family="Impact, fantasy",
        heading_weight="900", body_weight="900", accent_weight="900",
        google_fonts_url="",
    ),

    "too-many-weights": FontScheme(
        id="too-many-weights", name="Too Many Weights",
        heading_family="'Roboto', sans-serif",
        body_family="'Roboto', sans-serif",
        accent_family="'Roboto', sans-serif",
        heading_weight="900", body_weight="100", accent_weight="500",
        google_fonts_url="https://fonts.googleapis.com/css2?family=Roboto:wght@100;500;900&display=swap",
    ),

    "script-overload": FontScheme(
        id="script-overload", name="Script Overload",
        heading_family="'Dancing Script', cursive",
        body_family="Pacifico, cursive",
        accent_family="Satisfy, cursive",
        heading_weight="700", body_weight="400", accent_weight="400",
        google_fonts_url="https://fonts.googleapis.com/css2?family=Dancing+Script:wght@700&family=Pacifico&family=Satisfy&display=swap",
    ),

    "serif-sans-chaos": FontScheme(
        id="serif-sans-chaos", name="Serif + Sans Chaos",
        heading_family="'Playfair Display', serif",
        body_family="Helvetica, sans-serif",
        accent_family="Georgia, serif",
        heading_weight="700", body_weight="400", accent_weight="400",
        google_fonts_url="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&display=swap",
    ),

    "condensed-expanded": FontScheme(
        id="condensed-expanded", name="Condensed + Expanded",
        heading_family="'Barlow Condensed', sans-serif",
        body_family="'Barlow Condensed', sans-serif",
        accent_family="'Barlow', sans-serif",
        heading_weight="900", body_weight="400", accent_weight="800",
        google_fonts_url="https://fonts.googleapis.com/css2?family=Barlow:wght@800&family=Barlow+Condensed:wght@400;900&display=swap",
    ),

    "pixel-monospace": FontScheme(
        id="pixel-monospace", name="Pixel / Monospace",
        heading_family="'Press Start 2P', cursive",
        body_family="'Courier New', monospace",
        accent_family="Consolas, monospace",
        heading_weight="400", body_weight="400", accent_weight="400",
        google_fonts_url="https://fonts.googleapis.com/css2?family=Press+Start+2P&display=swap",
    ),
}


def get_font_scheme(scheme_id: str) -> FontScheme:
    """Get font scheme by ID. Returns default if not found."""
    return FONT_SCHEMES.get(scheme_id, next(iter(FONT_SCHEMES.values())))
