import hashlib


def get_file_hash(file_obj) -> str:
    return hashlib.md5(file_obj.getvalue()).hexdigest()


def bento(label, value, unit="", color=None, bar=None, extra_class=""):
    style = f"color:{color};" if color else ""
    bar_html = ""
    if bar is not None:
        pct = max(0, min(100, bar))
        bar_html = (
            f'<div class="bar"><div style="width:{pct:.0f}%;'
            f'background:{color or "#f08a24"};"></div></div>'
        )
    return (
        f'<div class="bento {extra_class}">'
        f'<div class="label">{label}</div>'
        f'<div class="value" style="{style}">{value}'
        f'<span class="unit"> {unit}</span></div>'
        f"{bar_html}</div>"
    )