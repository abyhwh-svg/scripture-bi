"""High-contrast, warm cream-and-beige navigation; isolated from the global Streamlit theme."""
TEXT = "#3f3d39"
NORMAL = "#f2e6d0"
HOVER = "#e8d6b9"
SELECTED = "#ddc49e"
PRESSED = "#cdb18a"
BORDER = "#8e795a"
FOCUS = "#fff1d8"

NAV_CSS = f"""
<style>
.st-key-atlas_top_nav button[data-testid="stBaseButton-primary"],
.st-key-atlas_top_nav button[data-testid="stBaseButton-secondary"] {{
    background: {NORMAL} !important;
    color: {TEXT} !important;
    border: 1.5px solid {BORDER} !important;
    border-radius: 10px;
    min-height: 3rem;
    height: auto;
    padding: .65rem .5rem;
    box-shadow: inset 0 1px 0 #fffaf0b0, 0 2px 6px #09152140;
    transition: background-color .15s ease, box-shadow .15s ease;
}}
.st-key-atlas_top_nav button[data-testid="stBaseButton-primary"] p,
.st-key-atlas_top_nav button[data-testid="stBaseButton-secondary"] p {{
    color: {TEXT} !important;
    font-weight: 650;
    line-height: 1.3;
    overflow-wrap: anywhere;
    white-space: normal;
}}
.st-key-atlas_top_nav button[data-testid="stBaseButton-secondary"] {{
    background: {SELECTED} !important;
    box-shadow: inset 0 0 0 1.5px #715c3e;
}}
.st-key-atlas_top_nav button[data-testid="stBaseButton-primary"]:hover,
.st-key-atlas_top_nav button[data-testid="stBaseButton-secondary"]:hover {{
    background: {HOVER} !important;
}}
.st-key-atlas_top_nav button[data-testid="stBaseButton-secondary"]:hover {{
    background: {PRESSED} !important;
}}
.st-key-atlas_top_nav button[data-testid="stBaseButton-primary"]:active,
.st-key-atlas_top_nav button[data-testid="stBaseButton-secondary"]:active {{
    background: {PRESSED} !important;
    box-shadow: inset 0 2px 4px #664d352b;
}}
.st-key-atlas_top_nav button:focus-visible {{
    outline: 3px solid {FOCUS} !important;
    outline-offset: 3px;
    box-shadow: 0 0 0 2px #66543a !important;
}}
@media (prefers-reduced-motion: reduce) {{
    .st-key-atlas_top_nav button {{transition: none;}}
}}
</style>
"""


def contrast_ratio(a, b):
    """WCAG relative-luminance contrast ratio for the specified opaque colors."""
    def luminance(color):
        rgb = [int(color[i:i+2], 16) / 255 for i in (1, 3, 5)]
        linear = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in rgb]
        return sum(c * v for c, v in zip((.2126, .7152, .0722), linear))
    low, high = sorted((luminance(a), luminance(b)))
    return (high + .05) / (low + .05)
