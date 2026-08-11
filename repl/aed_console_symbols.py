import textwrap


def box(title, body, width=28):
    """Renderiza un bloque con bordes unicode."""
    lines = [str(line) for line in body if line is not None]
    if not lines:
        lines = [""]
    inner_width = max(10, width - 2)
    title_text = str(title)[:inner_width]
    top = "┌" + "─" * inner_width + "┐"
    title_line = "│" + title_text.ljust(inner_width) + "│"
    mid = "├" + "─" * inner_width + "┤"
    out = [top, title_line, mid]
    for line in lines:
        wrapped = textwrap.wrap(str(line), inner_width) or [""]
        for part in wrapped:
            out.append("│" + part.ljust(inner_width) + "│")
    out.append("└" + "─" * inner_width + "┘")
    return "\n".join(out)


def table(rows, headers=None, width=28):
    """Muestra una tabla simple con columnas alineadas."""
    data = [list(map(str, row)) for row in rows]
    if headers is not None:
        data = [list(map(str, headers))] + data
    if not data:
        return "(vacía)"
    cols = max(len(row) for row in data)
    padded = []
    for row in data:
        padded.append(row + [""] * (cols - len(row)))
    widths = []
    for i in range(cols):
        widths.append(max(len(row[i]) for row in padded))
    def fmt(row):
        return " │ ".join(cell.ljust(widths[i]) for i, cell in enumerate(row))
    lines = [fmt(padded[0]), "─┼─".join("─" * w for w in widths)]
    for row in padded[1:]:
        lines.append(fmt(row))
    return "\n".join(lines)


def tree(items, prefix=""):
    """Renderiza una estructura en árbol simple."""
    if not items:
        return "(vacío)"
    lines = []
    for index, item in enumerate(items):
        connector = "└─" if index == len(items) - 1 else "├─"
        lines.append(prefix + connector + str(item))
    return "\n".join(lines)


def bar_chart(values, labels=None, width=20):
    """Dibuja una barra horizontal simple."""
    if not values:
        return "(sin datos)"
    max_value = max(values)
    lines = []
    for idx, value in enumerate(values):
        label = labels[idx] if labels is not None and idx < len(labels) else str(idx)
        scaled = int((value / max_value) * width) if max_value else 0
        lines.append(f"{label}: {'█' * scaled or '·'} ({value})")
    return "\n".join(lines)


__all__ = ["box", "table", "tree", "bar_chart"]
