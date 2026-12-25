"""Build the profile: the artwork in assets/ and the README that shows it.

    python tools/build.py          needs: pip install fonttools brotli uharfbuzz

The cards, lists, buttons and links live in content.py; the page's own paragraphs are in readme() below. Nothing is
fetched from anywhere: the page uses no badge service, counter or stats card, so it loads the same for everyone
and tells no third party who looked.
"""

from __future__ import annotations

from pathlib import Path

import cards
import content as c
import river

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"


def themed(name: str, alt: str, width: int | None = None, height: int | None = None) -> str:
    """An image that follows the reader's light or dark theme."""
    size = (f' width="{width}"' if width else "") + (f' height="{height}"' if height else "")
    return (
        f'<picture><source media="(prefers-color-scheme: dark)" srcset="{c.ART}{name}-dark.svg">'
        f'<img src="{c.ART}{name}-light.svg"{size} alt="{alt}"></picture>'
    )


def readme() -> str:
    work = []
    for item in c.WORK:
        alt = f"{item['name']}. {item['question']} {item['figure']} {item['result']} Built with {item['stack']}."
        work.append(f'  <a href="{item["link"]}">{themed("work-" + item["key"], alt, cards.CARD_W // 2)}</a>')
    buttons = []
    for item in c.BUTTONS:
        height = cards.BUTTON_H // 2
        if item["primary"]:
            image = f'<img src="{c.ART}button-{item["key"]}.svg" height="{height}" alt="{item["label"]}">'
        else:
            image = themed("button-" + item["key"], item["label"], height=height)
        buttons.append(f'  <a href="{item["link"]}">{image}</a>')
    more = "\n".join(f"- **[{name}]({link}).** {result}" for name, link, result in c.MORE)
    roles = "\n\n".join(f"### {title}\n\n*{dates}*\n\n" + "\n".join(f"- {point}" for point in points) for title, dates, points in c.EXPERIENCE)
    tools = "\n".join(f"  <tr><td><b>{name}</b></td><td>{items}</td></tr>" for name, items in c.TOOLS)
    certificates = "\n".join(f"- {name}" for name in c.CERTIFICATES)
    degrees = "\n".join(f"- {name}" for name in c.DEGREES)
    return f"""<!-- Built by tools/build.py. To change it, edit tools/content.py (cards, lists, links) or the page text in tools/build.py, then run the build. -->

<a href="{c.ASK}"><img src="{c.ART}river.svg" width="100%" alt="{c.NAME}. {c.LINE} A capybara rests chin-deep in a river at night under a leaning tree. Fireflies in the tree blink out of step, then fall into rhythm and flash together."></a>

I'm WenJun, an AI System Engineer at Lenovo in Malaysia. I led the development of the Customer Master Data Assistant, which lets teams query 720+ fields across 60+ tables in plain English and covers 13M+ customer records. I also maintain 60+ production data pipelines on Kafka, Flink, PostgreSQL and Apache Doris.

Outside work I build my own projects and measure them. The ones below come with something to try, and every figure is stated with what it was measured on. If you would rather not read, ask Capy, the capybara in the banner: it answers questions about my work from my own notes.

<p>
{chr(10).join(buttons)}
</p>

## Selected work

<p>
{chr(10).join(work)}
</p>

### More projects

{more}

The [portfolio]({c.SITE}) has all 22 projects, including product analytics, forecasting and A/B tests, and four [dashboard case studies]({c.SITE}dashboards.html) from earlier roles.

## Experience

{roles}

## Research

**Predicting academic performance through machine learning: integrating demographic, psychological, and behavioral predictors using explainable AI.** Wen Jun Lau and Hanif Abdul Rahman. *Asia Pacific Education Review*, 2026. [doi.org/10.1007/s12564-026-10124-y](https://doi.org/10.1007/s12564-026-10124-y)

I led the machine learning analysis of 3,639 undergraduate records. XGBoost with oversampling reached 73.1% F1 and 94.6% ROC-AUC, and SHAP showed which predictors carried the most weight.

## Tools

<table>
{tools}
</table>

### Certifications

{certificates}

Also {c.ALSO_CERTIFIED}.

### Education

{degrees}

## Get in touch

I'm open to conversations about AI engineering, machine learning and applied research. [LinkedIn]({c.LINKEDIN}) is the best place to reach me.

<a href="{c.ASK}"><img src="{c.ART}ask-capy.svg" width="100%" alt="{' '.join(river.STRIP_WORDS)} The same river at night, with the capybara resting chin-deep and a few fireflies around it."></a>

<sub>The banner and the strip above are drawn in code for this page. The fireflies start out of step and fall into rhythm, the way they do along Malaysia's rivers.</sub>
"""


def main() -> None:
    ASSETS.mkdir(exist_ok=True)
    written = {"river.svg": river.build(), "ask-capy.svg": river.strip()}
    for item in c.WORK:
        for theme in cards.THEMES:
            written[f"work-{item['key']}-{theme}.svg"] = cards.card(item, theme)
    for item in c.BUTTONS:
        for theme in cards.THEMES:
            svg, _ = cards.button(item, theme)
            written[f"button-{item['key']}.svg" if item["primary"] else f"button-{item['key']}-{theme}.svg"] = svg
    for stale in ASSETS.glob("*.svg"):
        if stale.name not in written:
            stale.unlink()
    for name, svg in written.items():
        (ASSETS / name).write_text(svg, encoding="utf-8")
    (ROOT / "README.md").write_text(readme(), encoding="utf-8")
    total = sum(len(svg) for svg in written.values())
    print(f"{len(written)} images, {total / 1024:.0f} KB in all; river.svg {len(written['river.svg']) / 1024:.0f} KB; README.md written")


if __name__ == "__main__":
    main()
