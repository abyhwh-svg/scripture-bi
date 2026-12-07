"""Local artwork-backed prophecy buttons; no external image requests."""
import base64

ICONS = {
    "Babylon": "♜", "Alexander": "⚔", "1914": "♛",
    "Future": "✿", "Woman": "✦", "Geopolitics": "◎", "Messiah": "✧",
}

def entrance_style(root):
    rules = ["""
    div[class*="st-key-subject_"] button {
        position:relative; isolation:isolate; overflow:hidden;
        border-radius:50%; aspect-ratio:1; width:min(100%,180px);
        min-height:100px; margin:auto; border:2px solid #c9a568;
        background:#152b3d; color:#fff1cf; white-space:normal;
        display:flex; align-items:flex-end; justify-content:center;
        padding:0 12px 18px; box-shadow:0 0 18px #b78c4733;
        transition:transform .25s, box-shadow .25s;
    }
    div[class*="st-key-subject_"] button::before {
        content:""; position:absolute; inset:0; z-index:-1;
        background:linear-gradient(transparent 25%,#081522df 95%),var(--art,radial-gradient(#47647b,#081522));
        background-size:cover; background-position:center;
        transition:transform .5s;
    }
    div[class*="st-key-subject_"] button::after {
        position:absolute; top:14%; left:0; right:0;
        font-size:clamp(25px,4vw,46px); color:#ffe0a0;
        text-shadow:0 2px 8px #000,0 0 12px #b78c47;
        pointer-events:none;
    }
    div[class*="st-key-subject_"] button:hover::before {transform:scale(1.09);}
    div[class*="st-key-subject_"] button:hover,
    div[class*="st-key-subject_"] button:focus-visible {box-shadow:0 0 24px #e9bc76;transform:scale(1.035);}
    div[class*="st-key-subject_"] button p {font-weight:650;text-shadow:0 2px 4px #000;}
    div[class*="st-key-subject_"] {text-align:center;}
    @media(prefers-reduced-motion:reduce) {
        div[class*="st-key-subject_"] button,div[class*="st-key-subject_"] button::before {transition:none;}
    }
    """]
    for key, icon in ICONS.items():
        path = root / "assets" / "prophecy" / (key + ".jpg")
        art = ""
        if path.is_file():
            encoded = base64.b64encode(path.read_bytes()).decode("ascii")
            art = f'--art:url("data:image/jpeg;base64,{encoded}");'
        selector = f".st-key-subject_{key} button"
        rules.append(f'{selector} {{{art}}} {selector}::after {{content:"{icon}";}}')
    return "<style>" + "\n".join(rules) + "</style>"
