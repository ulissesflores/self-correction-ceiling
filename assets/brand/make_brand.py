# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Draw the README banner, finding cards and a bar chart from a spec, in five languages.

Purpose
-------
Draws the README banners, cards and charts; the shares, ranges and correlations come from
``data/linkedin_ablation.json`` and ``output/results.json``. Claim map ("no picture without a claim"):
cards 1 and 2 and the chart are the published ablation as printed (without and with the query
fixer, B.2 and B.3); card 3 is the range of the silent error implied by the published totals
(``max(0, C - Q) <= S <= min(C, 100 - Q)``), a bound and not a measurement; card 4 is the
correlation across the 13 configurations between the compile share and the share rated 4+, next to
that of table recall; the banner states cards 1 and 2. One run, one LLM judge, no intervals.

Inputs
------
``SPEC`` (see ``KIT.md``): per-language texts, a ``facts()`` callable, four cards, one chart.

Outputs
-------
``banner-<lang>-<theme>.svg``, ``cards-<lang>-<theme>.svg``, ``chart-<lang>-<theme>.svg`` for the
languages en, pt-BR, es, it, he and the themes light, dark.

How to run
----------
``python3 assets/brand/make_brand.py`` from the repository root (standard library only).

Status
------
Presentation of results already registered; nothing here is an analysis.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765. https://github.com/ulissesflores/self-correction-ceiling
"""

# ruff: noqa: E501

from __future__ import annotations

from html import escape
from pathlib import Path

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
LANGS = ("en", "pt-BR", "es", "it", "he")
MARKS = {
    "en": dict(rtl=False, thousands=",", decimal="."),
    "pt-BR": dict(rtl=False, thousands=".", decimal=","),
    "es": dict(rtl=False, thousands=".", decimal=","),
    "it": dict(rtl=False, thousands=".", decimal=","),
    "he": dict(rtl=True, thousands=",", decimal="."),
}
THEMES = {
    "dark": dict(
        bg="#0f1115",
        panel="#171a21",
        line="#343b47",
        ink="#e6e8ec",
        mute="#a3acb9",
        acc="#fb923c",
        on_acc="#2a1203",
        neg="#60a5fa",
        flat="#7b8696",
    ),
    "light": dict(
        bg="#ffffff",
        panel="#f3f5f8",
        line="#c6ccd6",
        ink="#1b1f27",
        mute="#4d5766",
        acc="#c2410c",
        on_acc="#ffffff",
        neg="#1d4ed8",
        flat="#8b95a5",
    ),
}


def fmt(value: float, lang: str, decimals: int = 0, sign: bool = False) -> str:
    """Format a number with the separators of the language (true minus sign, LRM in Hebrew)."""
    t = MARKS[lang]
    s = (
        f"{abs(value):,.{decimals}f}".replace(",", "\0")
        .replace(".", t["decimal"])
        .replace("\0", t["thousands"])
    )
    mark = "\u200e" if t["rtl"] else ""
    if value < 0:
        return mark + "\u2212" + s
    return mark + (("+" + s) if sign and value > 0 else s)


def wrap(s: str, width: int) -> list[str]:
    """Split text into lines of at most ``width`` characters, breaking only between words."""
    lines, cur = [], ""
    for w in s.split():
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    return lines + [cur]


def fit(s: str, width: int, most: int) -> list[str]:
    """Wrap ``s`` and refuse a text that needs more than ``most`` lines, instead of cutting it."""
    lines = wrap(s, width)
    if len(lines) > most:
        raise ValueError(f"{len(lines)} lines, at most {most}: {s}")
    return lines


def text(x, y, s, fill, size, weight=400, anchor="start", rtl=False, mono=False) -> str:
    """Return an SVG text element; ``anchor`` is visual (``start`` = left edge, also in RTL)."""
    d = ' direction="rtl" unicode-bidi="plaintext"' if rtl else ""
    if rtl and anchor in ("start", "end"):
        anchor = "end" if anchor == "start" else "start"
    fam = MONO if mono else FONT
    return (
        f'<text x="{x}" y="{y}" text-anchor="{anchor}"{d} font-family="{fam}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}">{escape(s)}</text>'
    )


def svg(w: int, h: int, alt: str, body: list[str]) -> str:
    """Wrap drawing elements in an accessible SVG document."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{escape(alt)}"><title>{escape(alt)}</title>{"".join(body)}</svg>\n'
    )


def mark_bars(x: int, y: int, c: dict) -> str:
    """Default mark: a panel with three horizontal bars, the first one in the accent colour."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    for i in range(3):
        ry = y + 26 + i * 38
        fill = c["acc"] if i == 0 else c["flat"]
        g.append(f'<rect x="{x + 26}" y="{ry}" width="98" height="28" rx="7" fill="{fill}"/>')
        g.append(
            f'<rect x="{x + 40}" y="{ry + 11}" width="{54 if i == 0 else 38}" height="6" rx="3" '
            f'fill="{c["on_acc"] if i == 0 else c["bg"]}" opacity="0.85"/>'
        )
    return "".join(g)


def mark_wave(x: int, y: int, c: dict) -> str:
    """Mark for noise and signal: a flat line with one accent spike inside a panel."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    pts = [
        (24, 80),
        (44, 74),
        (58, 86),
        (72, 70),
        (82, 92),
        (94, 60),
        (104, 98),
        (114, 76),
        (126, 82),
    ]
    path = " ".join(f"{'M' if i == 0 else 'L'}{x + px} {y + py}" for i, (px, py) in enumerate(pts))
    g.append(
        f'<path d="{path}" fill="none" stroke="{c["flat"]}" stroke-width="5" stroke-linecap="round" '
        f'stroke-linejoin="round"/>'
    )
    g.append(f'<circle cx="{x + 94}" cy="{y + 60}" r="9" fill="{c["acc"]}"/>')
    g.append(
        f'<line x1="{x + 24}" y1="{y + 118}" x2="{x + 126}" y2="{y + 118}" stroke="{c["line"]}" stroke-width="3"/>'
    )
    return "".join(g)


def mark_gap(x: int, y: int, c: dict) -> str:
    """Mark for an estimate against a measurement: a tall outlined bar beside a short accent bar."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    g.append(
        f'<rect x="{x + 28}" y="{y + 26}" width="38" height="98" rx="8" fill="none" '
        f'stroke="{c["flat"]}" stroke-width="5" stroke-dasharray="9 7"/>'
    )
    g.append(f'<rect x="{x + 84}" y="{y + 100}" width="38" height="24" rx="8" fill="{c["acc"]}"/>')
    g.append(
        f'<line x1="{x + 24}" y1="{y + 126}" x2="{x + 126}" y2="{y + 126}" stroke="{c["line"]}" stroke-width="3"/>'
    )
    return "".join(g)


MARK_FUNCS = {"bars": mark_bars, "wave": mark_wave, "gap": mark_gap}


def banner(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the README banner for one language and theme (``{name}`` fields of the tag are filled from ``spec["vars"]``)."""
    c, T = THEMES[theme], spec["text"][lang]
    tag = T["tag"].format(**spec["vars"](facts, lang)) if "vars" in spec else T["tag"]
    rtl = MARKS[lang]["rtl"]
    w, h = 1280, 300
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    mark = MARK_FUNCS[spec.get("mark", "bars")]
    if rtl:
        body.append(mark(w - 70 - 150, 75, c))
        ax = w - 70 - 150 - 36
    else:
        body.append(mark(70, 75, c))
        ax = 70 + 150 + 36
    side = "end" if rtl else "start"
    body.append(text(ax, 110, spec["repo"], c["acc"], 20, 600, side, mono=True))
    body.append(
        text(
            ax,
            168,
            T["title"],
            c["ink"],
            min(56, int(930 / (len(T["title"]) * 0.52))),
            700,
            side,
            rtl,
        )
    )
    for k, line in enumerate(fit(tag, 78 if not rtl else 66, 2)):
        body.append(text(ax, 212 + k * 30, line, c["ink"], 22, 400, side, rtl))
    body.append(text(ax, 276, T["chips"], c["mute"], 16, 400, side, rtl))
    return svg(w, h, f"{spec['repo']}: {tag}", body)


def cards(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the four finding cards; ``spec["cards"]`` gives value callables and tones."""
    c, T = THEMES[theme], spec["text"][lang]
    rtl = MARKS[lang]["rtl"]
    shown = [card["value"](facts, lang) for card in spec["cards"]]
    w, h, cw, gap = 1280, 220, 292, 20
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    order = list(range(4))
    if rtl:
        order.reverse()
    for pos, i in enumerate(order):
        x = 30 + pos * (cw + gap)
        body.append(
            f'<rect x="{x}" y="24" width="{cw}" height="172" rx="14" fill="{c["panel"]}" '
            f'stroke="{c["line"]}" stroke-width="1.5"/>'
        )
        cx = x + cw - 24 if rtl else x + 24
        anchor = "end" if rtl else "start"
        fill = c.get(spec["cards"][i].get("tone", "ink"), c["ink"])
        size = 50 if len(shown[i]) <= 8 else 38
        body.append(text(cx, 90, shown[i], fill, size, 700, anchor))
        label = (
            T["cards"][i].format(**spec["vars"](facts, lang)) if "vars" in spec else T["cards"][i]
        )
        for k, line in enumerate(fit(label, 30 if not rtl else 26, 3)):
            body.append(text(cx, 124 + k * 21, line, c["ink"], 15, 400, anchor, rtl))
    v = spec["vars"](facts, lang) if "vars" in spec else {}
    alt = "; ".join(f"{n} {lbl.format(**v)}" for n, lbl in zip(shown, T["cards"], strict=True))
    return svg(w, h, alt, body)


def chart(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return a horizontal bar chart: one bar per row of ``spec["chart"]["rows"]``, common scale."""
    c, T = THEMES[theme], spec["text"][lang]
    ch = spec["chart"]
    rtl = MARKS[lang]["rtl"]
    rows = [(r["label"][lang], r["value"](facts), r.get("tone", "flat")) for r in ch["rows"]]
    dec = ch.get("decimals", 0)
    w = 1280
    top, rh = 96, 52
    h = top + rh * len(rows) + 70
    vmax = max(abs(v) for _, v, _ in rows)
    lab_w, val_w = 420, 150
    x0 = w - 40 - lab_w if rtl else 40 + lab_w
    span = w - 80 - lab_w - val_w
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    body.append(
        text(
            w - 40 if rtl else 40,
            52,
            T["chart_title"],
            c["ink"],
            min(26, int(1160 / (len(T["chart_title"]) * 0.56))),
            700,
            "end" if rtl else "start",
            rtl,
        )
    )
    for i, (label, v, tone) in enumerate(rows):
        y = top + i * rh
        n = max(2, round(span * abs(v) / vmax)) if vmax else 2
        bare = v == 0 and not ch.get("zero_stub", True)  # a zero draws no bar when the spec says so
        n = 0 if bare else n
        fill = c.get(tone, c["flat"])
        if rtl:
            bx = x0 - n
            if not bare:
                body.append(
                    f'<rect x="{bx}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>'
                )
            body.append(text(w - 40, y + 21, label, c["ink"], 18, 500, "end", True))
            body.append(text(bx - 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "end"))
        else:
            if not bare:
                body.append(
                    f'<rect x="{x0}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>'
                )
            body.append(text(40, y + 21, label, c["ink"], 18, 500, "start"))
            body.append(text(x0 + n + 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "start"))
    foot = ch.get("note", {}).get(lang, "")
    if foot:
        body.append(
            text(
                w - 40 if rtl else 40,
                h - 24,
                foot,
                c["mute"],
                15,
                400,
                "end" if rtl else "start",
                rtl,
            )
        )
    alt = f"{T['chart_title']}: " + "; ".join(f"{a} {fmt(v, lang, dec)}" for a, v, _ in rows)
    return svg(w, h, alt, body)


def write_all(spec: dict, out: Path, facts: dict) -> list[str]:
    """Write every SVG and return the file names."""
    names = []
    for lang in LANGS:
        for theme in THEMES:
            drawn = {
                "banner": banner(spec, lang, theme, facts),
                "cards": cards(spec, lang, theme, facts),
                "chart": chart(spec, lang, theme, facts),
            }
            for kind, source in drawn.items():
                name = f"{kind}-{lang}-{theme}.svg"
                (out / name).write_text(source, encoding="utf-8")
                names.append(name)
    return names


# --------------------------------------------------------------------------------------------
# Repository-specific part: where each number comes from, and the five-language texts.
# --------------------------------------------------------------------------------------------

import json  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent


def measure() -> dict:
    """Read every number the pictures show from the frozen files.

    Returns
    -------
    dict
        Compile and rated-4+ shares of steps B.2 (without the query fixer) and B.3 (with it) of
        the published ablation, their differences, the identified ranges of the silent error,
        and the two correlations over the 13 configurations; also written to ``facts.json`` and
        locked by ``test_brand_numbers.py``.
    """
    table = json.loads((ROOT / "data" / "linkedin_ablation.json").read_text(encoding="utf-8"))
    cols = table["columns"]
    cmp_i, q_i = cols.index("compile"), cols.index("score_4plus")
    out = {}
    for tag, step in (("no", "B.2"), ("yes", "B.3")):
        c, q = table["rows"][step]["values"][cmp_i], table["rows"][step]["values"][q_i]
        out[f"compile_{tag}"], out[f"rated_{tag}"] = c, q
        out[f"silent_lo_{tag}"], out[f"silent_hi_{tag}"] = max(0, c - q), min(c, 100 - q)
    out["d_compile"] = out["compile_yes"] - out["compile_no"]
    out["d_rated"] = out["rated_yes"] - out["rated_no"]
    results = json.loads((ROOT / "output" / "results.json").read_text(encoding="utf-8"))
    corr = results["linkedin"]["correlations_13_configs"]
    out["corr_compile"], out["corr_recall"] = (
        corr["compile_vs_score"],
        corr["table_recall_vs_score"],
    )
    out["n_configs"] = len(table["rows"])
    return out


def _range(lo: int, hi: int, lang: str) -> str:
    """Return ``lo-hi`` with the number marks of ``lang``."""
    return f"{fmt(lo, lang, 0)}-{fmt(hi, lang, 0)}"


def _vars(f: dict, lang: str) -> dict:
    """Return the numbers substituted into the texts of ``lang``; isolated left to right in Hebrew."""
    v = {
        "d_c": fmt(f["d_compile"], lang, 0),
        "d_q": fmt(f["d_rated"], lang, 0),
        "c_no": fmt(f["compile_no"], lang, 0) + "%",
        "c_yes": fmt(f["compile_yes"], lang, 0) + "%",
        "q_no": fmt(f["rated_no"], lang, 0) + "%",
        "q_yes": fmt(f["rated_yes"], lang, 0) + "%",
        "s_no": _range(f["silent_lo_no"], f["silent_hi_no"], lang) + "%",
        "s_yes": _range(f["silent_lo_yes"], f["silent_hi_yes"], lang) + "%",
        "g": "4+",
        "r_c": fmt(f["corr_compile"], lang, 2),
        "r_t": fmt(f["corr_recall"], lang, 2),
        "n": fmt(f["n_configs"], lang, 0),
    }
    if MARKS[lang]["rtl"]:
        v = {k: "\u2066" + x + "\u2069" for k, x in v.items()}
        v["g"] = "4 ומעלה"
    return v


def _row(en, pt, es, it, he):
    """Return one label per language."""
    return {"en": en, "pt-BR": pt, "es": es, "it": it, "he": he}


def _iso(lang: str, s: str) -> str:
    """Wrap ``s`` as a left-to-right isolate when ``lang`` is written right to left."""
    return "\u2066" + s + "\u2069" if MARKS[lang]["rtl"] else s


SPEC = {
    "repo": "self-correction-ceiling",
    "mark": "gap",
    "vars": _vars,
    "text": {
        "en": dict(
            title="The self-correction ceiling",
            tag="In the public ablation of a text-to-SQL bot, the share that compiles is {d_c} points higher with the query fixer; the share rated 4+ differs by {d_q}.",
            chips="ceiling 1 - U  ·  Monte Carlo known-answer test  ·  one public ablation  ·  sealed SHA-256 chain",
            cards=[
                "points in the share that compiles: {c_yes} with the query fixer, {c_no} without",
                "points in the share rated 4+: {q_yes} with the query fixer, {q_no} without",
                "silent error with the fixer: a bound, not a measurement ({s_no} without it)",
                "correlation of compiling with the 4+ share; of table recall with it: {r_t}",
            ],
            chart_title="Share of queries (%) without and with the query fixer",
            note="Table 2 of Chen et al. (2025): one run, one LLM judge, no intervals. The gap between the bars is the lower bound on the silent error.",
            rows=(
                "B.2 without the fixer: compiles",
                "B.2 without the fixer: rated 4+",
                "B.3 with the fixer: compiles",
                "B.3 with the fixer: rated 4+",
            ),
        ),
        "pt-BR": dict(
            title="O teto da autocorreção",
            tag="Na ablação pública de um bot de texto para SQL, a parcela que compila é {d_c} pontos maior com o corretor de consultas; a com nota 4+ difere em {d_q}.",
            chips="teto 1 - U  ·  teste de resposta conhecida por Monte Carlo  ·  uma ablação pública  ·  cadeia SHA-256 selada",
            cards=[
                "pontos na parcela que compila: {c_yes} com o corretor, {c_no} sem ele",
                "pontos na parcela com nota 4+: {q_yes} com o corretor, {q_no} sem ele",
                "erro silencioso com o corretor: limite, não medida ({s_no} sem ele)",
                "correlação de compilar com a parcela 4+; do recall de tabelas com ela: {r_t}",
            ],
            chart_title="Parcela das consultas (%) sem e com o corretor de consultas",
            note="Tabela 2 de Chen et al. (2025): uma execução, um juiz LLM, sem intervalos. A diferença entre as barras é o limite inferior do erro silencioso.",
            rows=(
                "B.2 sem o corretor: compila",
                "B.2 sem o corretor: nota 4+",
                "B.3 com o corretor: compila",
                "B.3 com o corretor: nota 4+",
            ),
        ),
        "es": dict(
            title="El techo de la autocorrección",
            tag="En la ablación pública de un bot de texto a SQL, la parte que compila es {d_c} puntos mayor con el corrector; la parte con nota 4+ difiere en {d_q}.",
            chips="techo 1 - U  ·  prueba de respuesta conocida con Monte Carlo  ·  una ablación pública  ·  cadena SHA-256 sellada",
            cards=[
                "puntos en la parte que compila: {c_yes} con el corrector, {c_no} sin él",
                "puntos en la parte con nota 4+: {q_yes} con el corrector, {q_no} sin él",
                "error silencioso con el corrector: cota, no medida ({s_no} sin él)",
                "correlación de compilar con la parte 4+; del recall de tablas con ella: {r_t}",
            ],
            chart_title="Parte de las consultas (%) sin y con el corrector de consultas",
            note="Tabla 2 de Chen et al. (2025): una ejecución, un juez LLM, sin intervalos. La diferencia entre las barras es el límite inferior del error silencioso.",
            rows=(
                "B.2 sin el corrector: compila",
                "B.2 sin el corrector: nota 4+",
                "B.3 con el corrector: compila",
                "B.3 con el corrector: nota 4+",
            ),
        ),
        "it": dict(
            title="Il tetto dell'autocorrezione",
            tag="Nell'ablazione pubblica di un bot da testo a SQL, la quota che compila è di {d_c} punti più alta con il correttore; quella con voto 4+ differisce di {d_q}.",
            chips="tetto 1 - U  ·  test a risposta nota con Monte Carlo  ·  un'ablazione pubblica  ·  catena SHA-256 sigillata",
            cards=[
                "punti nella quota che compila: {c_yes} con il correttore, {c_no} senza",
                "punti nella quota con voto 4+: {q_yes} con il correttore, {q_no} senza",
                "errore silenzioso con il correttore: un limite, non una misura ({s_no} senza)",
                "correlazione del compilare con la quota 4+; del recall tabelle con essa: {r_t}",
            ],
            chart_title="Quota delle query (%) senza e con il correttore di query",
            note="Tabella 2 di Chen et al. (2025): un'esecuzione, un giudice LLM, senza intervalli. Il divario tra le barre è il limite inferiore dell'errore silenzioso.",
            rows=(
                "B.2 senza il correttore: compila",
                "B.2 senza il correttore: voto 4+",
                "B.3 con il correttore: compila",
                "B.3 con il correttore: voto 4+",
            ),
        ),
        "he": dict(
            title="תקרת התיקון העצמי",
            tag="באבלציה הציבורית של בוט טקסט ל-SQL, שיעור הקומפילציה גבוה ב-{d_c} נקודות עם מתקן השאילתות; שיעור הציון {g} שונה ב-{d_q}.",
            chips="תקרה 1 - U  ·  בדיקת תשובה ידועה במונטה קרלו  ·  אבלציה ציבורית אחת  ·  שרשרת SHA-256 חתומה",
            cards=[
                "נקודות בשיעור הקומפילציה: {c_yes} עם המתקן, {c_no} בלעדיו",
                "נקודות בשיעור הציון {g}: {q_yes} עם המתקן, {q_no} בלעדיו",
                "שגיאה שקטה עם המתקן: חסם, לא מדידה ({s_no} בלעדיו)",
                "מתאם בין קומפילציה לציון {g}; בין אחזור טבלאות לציון זה: {r_t}",
            ],
            chart_title="שיעור השאילתות (%) בלי המתקן ועם המתקן",
            note="טבלה 2 אצל Chen ואחרים (2025): הרצה אחת, שופט LLM אחד, בלי רווחי סמך. הפער בין העמודות הוא החסם התחתון של השגיאה השקטה.",
            rows=(
                "B.2 בלי המתקן: מתקמפלות",
                "B.2 בלי המתקן: ציון 4 ומעלה",
                "B.3 עם המתקן: מתקמפלות",
                "B.3 עם המתקן: ציון 4 ומעלה",
            ),
        ),
    },
    "cards": [
        {"value": lambda f, lang: _iso(lang, "+" + fmt(f["d_compile"], lang, 0)), "tone": "acc"},
        {"value": lambda f, lang: _iso(lang, fmt(f["d_rated"], lang, 0)), "tone": "ink"},
        {
            "value": lambda f, lang: _iso(
                lang, _range(f["silent_lo_yes"], f["silent_hi_yes"], lang) + "%"
            ),
            "tone": "neg",
        },
        {"value": lambda f, lang: fmt(f["corr_compile"], lang, 2), "tone": "acc"},
    ],
    "chart": {"decimals": 0, "rows": []},
}

for _i, (_key, _tone) in enumerate(
    (("compile_no", "flat"), ("rated_no", "acc"), ("compile_yes", "flat"), ("rated_yes", "acc"))
):
    SPEC["chart"]["rows"].append(
        {
            "label": {lang: t["rows"][_i] for lang, t in SPEC["text"].items()},
            "value": (lambda key: lambda f: f[key])(_key),
            "tone": _tone,
        }
    )


def fill_notes(facts: dict) -> None:
    """Put the chart note of each language into the chart spec."""
    for lang, t in SPEC["text"].items():
        SPEC["chart"].setdefault("note", {})[lang] = t["note"].format(**_vars(facts, lang))


def main() -> None:
    """Write ``facts.json`` and every SVG next to this file."""
    facts = measure()
    fill_notes(facts)
    (OUT / "facts.json").write_text(json.dumps(facts, indent=2) + "\n", encoding="utf-8")
    names = write_all(SPEC, OUT, facts)
    print(f"{len(names)} images + facts.json")


if __name__ == "__main__":
    main()
