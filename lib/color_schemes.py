"""Color schemes registry. 10 schemes per design doc."""
from dataclasses import dataclass


@dataclass
class ColorScheme:
    id: str
    name: str
    background: str
    background_secondary: str
    surface: str
    text: str
    text_secondary: str
    text_muted: str
    accent1: str
    accent2: str
    accent3: str
    border: str
    glow: str
    danger: str
    success: str

    def to_css_vars(self) -> str:
        """Return semicolon-separated CSS variable declarations."""
        return '; '.join([
            f'--bg: {self.background}',
            f'--bg2: {self.background_secondary}',
            f'--surface: {self.surface}',
            f'--text: {self.text}',
            f'--text2: {self.text_secondary}',
            f'--muted: {self.text_muted}',
            f'--a1: {self.accent1}',
            f'--a2: {self.accent2}',
            f'--a3: {self.accent3}',
            f'--border: {self.border}',
            f'--glow: {self.glow}',
            f'--danger: {self.danger}',
            f'--success: {self.success}',
        ])


COLOR_SCHEMES: dict[str, ColorScheme] = {
    "geocities-lagoon": ColorScheme(
        id="geocities-lagoon", name="GeoCities Lagoon",
        background="#000080", background_secondary="#000066", surface="#0000AA",
        text="#00FF00", text_secondary="#FFFF00", text_muted="#00CCCC",
        accent1="#FF00FF", accent2="#00FFFF", accent3="#FF6600",
        border="#FF00FF", glow="#00FF00", danger="#FF0000", success="#00FF00",
    ),

    "miami-vice": ColorScheme(
        id="miami-vice", name="Miami Vice",
        background="#0D0D1A", background_secondary="#111122", surface="#1A1A2E",
        text="#FF006E", text_secondary="#FF6EFF", text_muted="#AA4488",
        accent1="#00E5FF", accent2="#FF006E", accent3="#FFE600",
        border="#FF006E", glow="#00E5FF", danger="#FF3333", success="#00FF99",
    ),

    "primary-assault": ColorScheme(
        id="primary-assault", name="Primary Colors Assault",
        background="#FF0000", background_secondary="#CC0000", surface="#FF3333",
        text="#FFFF00", text_secondary="#FFFFFF", text_muted="#FFCC00",
        accent1="#0000FF", accent2="#FFFF00", accent3="#00FF00",
        border="#0000FF", glow="#FFFF00", danger="#FFFFFF", success="#00FF00",
    ),

    "green-phosphor": ColorScheme(
        id="green-phosphor", name="Green Phosphor",
        background="#000000", background_secondary="#001100", surface="#001A00",
        text="#00FF00", text_secondary="#00CC00", text_muted="#007700",
        accent1="#00FF00", accent2="#00CC00", accent3="#FFFFFF",
        border="#00FF00", glow="#00FF00", danger="#FF3300", success="#00FF00",
    ),

    "windows-95": ColorScheme(
        id="windows-95", name="Windows 95 Silver",
        background="#008080", background_secondary="#007070", surface="#C0C0C0",
        text="#000000", text_secondary="#000080", text_muted="#444444",
        accent1="#000080", accent2="#0000AA", accent3="#800080",
        border="#808080", glow="#FFFFFF", danger="#FF0000", success="#008000",
    ),

    "halloween": ColorScheme(
        id="halloween", name="Halloween Forever",
        background="#0D0000", background_secondary="#1A0000", surface="#2D0000",
        text="#FF6600", text_secondary="#FF9900", text_muted="#993300",
        accent1="#FF6600", accent2="#800080", accent3="#FFFF00",
        border="#FF6600", glow="#FF6600", danger="#FF0000", success="#00FF00",
    ),

    "acid-synthwave": ColorScheme(
        id="acid-synthwave", name="Acid Synthwave",
        background="#000000", background_secondary="#050010", surface="#0A0020",
        text="#00FF41", text_secondary="#FF00FF", text_muted="#006622",
        accent1="#FF00FF", accent2="#00FF41", accent3="#FFFF00",
        border="#FF00FF", glow="#00FF41", danger="#FF0000", success="#00FF41",
    ),

    "crayon-explosion": ColorScheme(
        id="crayon-explosion", name="Crayon Box Explosion",
        background="#FF4444", background_secondary="#FF6644", surface="#FF44FF",
        text="#FFFF00", text_secondary="#00FFFF", text_muted="#FF88FF",
        accent1="#00FF00", accent2="#0000FF", accent3="#FF8800",
        border="#FFFF00", glow="#FF44FF", danger="#FFFFFF", success="#00FF00",
    ),

    "cyberpunk-yellow": ColorScheme(
        id="cyberpunk-yellow", name="Cyberpunk Yellow Knife",
        background="#0A0A00", background_secondary="#111100", surface="#1A1A00",
        text="#FFE600", text_secondary="#FFD000", text_muted="#886600",
        accent1="#FFE600", accent2="#FF0033", accent3="#00FFFF",
        border="#FFE600", glow="#FFE600", danger="#FF0033", success="#00FF00",
    ),

    "vaporwave-haze": ColorScheme(
        id="vaporwave-haze", name="Vaporwave Haze",
        background="#1A0033", background_secondary="#220044", surface="#2D0055",
        text="#FF71CE", text_secondary="#B967FF", text_muted="#7755AA",
        accent1="#01CDFE", accent2="#FF71CE", accent3="#05FFA1",
        border="#B967FF", glow="#FF71CE", danger="#FF3366", success="#05FFA1",
    ),
}


def get_color_scheme(scheme_id: str) -> ColorScheme:
    """Get color scheme by ID. Returns default if not found."""
    return COLOR_SCHEMES.get(scheme_id, next(iter(COLOR_SCHEMES.values())))
