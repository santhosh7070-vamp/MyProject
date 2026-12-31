def logo_svg(size: int = 34) -> str:
    return (
        f'<svg width="{size}" height="{size}" viewBox="0 0 64 64" '
        'xmlns="http://www.w3.org/2000/svg">'
        '<circle cx="32" cy="32" r="30" fill="#22c55e"/>'
        '<path d="M20 38c6 10 18 10 24 0" stroke="#fff" stroke-width="4" '
        'fill="none" stroke-linecap="round"/>'
        '<circle cx="24" cy="26" r="3.5" fill="#fff"/>'
        '<circle cx="40" cy="26" r="3.5" fill="#fff"/>'
        "</svg>"
    )