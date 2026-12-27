"""Render report.json (+ translations) with raw.json and optional metrics.json -> report.html + report.md."""
from __future__ import annotations

import json
import re
from datetime import date as _date
from html import escape as e
from pathlib import Path

UI_DIR = Path(__file__).resolve().parent.parent / "ui"


def load_ui(lang: str) -> dict:
    """Built-in labels (ui/<lang>.json), French as the fallback for other languages."""
    p = UI_DIR / f"{lang}.json"
    return json.loads((p if p.exists() else UI_DIR / "fr.json").read_text(encoding="utf-8"))


def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower().replace("é", "e").replace("&", "")).strip("-")


def fmt_date(iso: str, weekday: str, months: list[str]) -> str:
    y, m, d = iso.split("-")
    return f"{weekday} {int(d)} {months[int(m) - 1]} {y}"


def n(x: int) -> str:
    return f"{x:,}".replace(",", " ")


def dur(s: float) -> str:
    s = int(round(s))
    return f"{s // 60} min {s % 60:02d} s" if s >= 60 else f"{s} s"


def srcs_html(srcs: list) -> str:
    return " · ".join(f'<a href="{e(u)}">{e(name)}</a>' for name, u in srcs)


def srcs_md(srcs: list) -> str:
    return " · ".join(f"[{name}]({u})" for name, u in srcs)


def ckey(c: dict) -> str:
    return c["key"]


def build(report: dict, raw: dict, met: dict | None, langs: list[str] | None = None, share: bool = True) -> tuple[str, str]:
    """share=True (default): no language switcher, no translation note, no cost section."""
    lang = report.get("lang", (langs or ["fr"])[0])
    ui = {**load_ui(lang), **report.get("ui", {})}
    if not met:
        share = True
        met = {}
    langs = langs or [lang]
    fetched = {ckey(c): 0 for c in report["categories"]}
    for s in raw["sources"]:
        fetched[s["category"]] = fetched.get(s["category"], 0) + len(s["items"])
    names = {ckey(c): c["name"] for c in report["categories"]}
    kept = {ckey(c): sum(len(sb["items"]) for sb in c["subs"]) for c in report["categories"]}
    for t in report["top"]:
        kept[t["cat_key"]] = kept.get(t["cat_key"], 0) + 1
    if "ai" in kept:
        kept["ai"] += len(report.get("models", []))
    n_src = len(raw["sources"])
    n_ok = sum(1 for s in raw["sources"] if s["ok"])
    n_items = sum(fetched.values())
    n_kept = sum(kept.values())
    weekday = report.get("weekday") or ui["weekdays"][_date.fromisoformat(report["date"]).weekday()]
    title_date = fmt_date(report["date"], weekday, ui["months"])
    w = {"hours": raw["hours"], "reason": ui["window_std"].format(hours=raw["hours"]),
         "since": raw["since"][:16] + "Z", "until": raw["generated_at"][:16] + "Z", **report.get("window", {})}
    fmax = max(fetched.values()) or 1
    p = met.get("plan", {})

    # ---------- HTML ----------
    bars = "".join(
        f'<div class="bar"><span class="bl">{e(names[k])}</span>'
        f'<span class="track"><i style="width:{fetched[k] / fmax * 100:.1f}%"></i>'
        f'<b style="width:{kept.get(k, 0) / fmax * 100:.1f}%"></b></span>'
        f'<span class="bn">{kept.get(k, 0)} / {fetched[k]}</span></div>'
        for k in names)
    top = "".join(
        f'<article class="lead" id="{e(t.get("id", ""))}"><p class="tag">{e(t["cat"])}</p><h3>{e(t["title"])}</h3>'
        f'<p>{e(t["text"])}</p><p class="src">{srcs_html(t["sources"])}</p></article>'
        for t in report["top"])
    nav = "".join(f'<a href="#{ckey(c)}">{e(c["name"])}</a>' for c in report["categories"])

    def item(it: dict) -> str:
        vid = f'<span class="vid">{e(ui["video"])}</span> ' if it.get("video") else ""
        txt = f'<p>{e(it["text"])}</p>' if it["text"] else ""
        return f'<li id="{e(it.get("id", ""))}">{vid}<strong>{e(it["title"])}</strong>{txt}<p class="src">{srcs_html(it["sources"])}</p></li>'

    def fmt(v):
        if v is None: return "—"
        return v if isinstance(v, str) else (f"{v:,.1f}".replace(",", " ").replace(".", ",") if isinstance(v, float) else n(v))

    def model(m: dict) -> str:
        tbl = ""
        if m["bench"]:
            head = "".join(f"<th>{e(c)}</th>" for c in m["cols"])
            rows = ""
            for name, vals, sname, url in m["bench"]:
                nums = [v for v in vals if isinstance(v, (int, float))]
                best = max(nums) if nums and len(m["cols"]) > 3 else None
                rows += (f'<tr><td>{e(name)} <a class="s" href="{e(url)}">{e(sname)}</a></td>'
                         + "".join(f'<td class="{"best" if v == best else ""}">{e(str(fmt(v)))}</td>' for v in vals) + "</tr>")
            tbl = f'<div class="scroll"><table class="bench"><thead><tr><th>Benchmark</th>{head}</tr></thead><tbody>{rows}</tbody></table></div>'
        notes = "".join(f'<li>{e(t)} <a class="s" href="{e(u)}">{e(sn)}</a></li>' for t, sn, u in m["notes"])
        notes = f'<ul class="mnotes">{notes}</ul>' if notes else ""
        revs = "".join(f'<li><span class="tone t{ {"+": "p", "−": "n"}.get(tone, "m") }">{e(tone)}</span> <strong>{e(who)}</strong> : {e(txt)} <a class="s" href="{e(u)}">{e(ui["source"])}</a></li>'
                       for tone, who, txt, u in m["reviews"])
        revs = f'<h5>{e(ui["reviews"])}</h5><ul class="revs">{revs}</ul>' if revs else ""
        day = m.get("day", 0)
        badge = f' <span class="day">{e(ui["day_n"].format(n=day) if day else ui["day_0"])}</span>'
        return (f'<article class="model" id="{e(m["id"])}"><p class="tag">{e(m["maker"])}{badge}</p><h3>{e(m["name"])}</h3>'
                f'<p>{e(m["summary"])}</p>{tbl}{notes}{revs}</article>')

    models_html = "".join(model(m) for m in report.get("models", []))
    brief = "".join(f'<li><a href="#{e(a)}">{e(t)}</a></li>' for t, a in report.get("brief", []))
    by_cat = {}
    for s_ in raw["sources"]:
        by_cat.setdefault(s_["category"], []).append(s_)
    inv = names
    chips = "".join(
        f'<div class="srow"><b>{e(inv.get(c, ui["unsorted"]))}</b> ' + " ".join(
            (f'<span class="chip{" user" if s_.get("user") else ""}">{"★ " if s_.get("user") else ""}{e(s_["source"])} <i>{len(s_["items"])}</i></span>' if s_["ok"]
             else f'<span class="chip bad" title="{e(s_.get("error") or "")}">{e(s_["source"])} ✕</span>')
            for s_ in sorted(lst, key=lambda x: -len(x["items"]))) + "</div>"
        for c, lst in by_cat.items())
    if raw.get("removed") and not share:
        chips += f'<div class="srow"><b>{e(ui["removed"])}</b> ' + " ".join(f'<span class="chip bad">{e(x)}</span>' for x in raw["removed"]) + "</div>"
    focus = "".join(
        f'<div class="ftopic"><h3>{e(t["topic"])}</h3>' +
        (f'<ul>{"".join(item(i) for i in t["items"])}</ul>' if t["items"] else f'<p class="src">{e(ui["nothing"])}</p>') + "</div>"
        for t in report.get("focus", []))
    focus_sec = f'<section class="band focus" id="focus"><div class="wrap"><h2>{e(ui["focus_title"])}</h2><div class="fcols">{focus}</div></div></section>' if focus else ""

    cats = "".join(
        f'<section class="cat" id="{ckey(c)}"><h2>{e(c["name"])}'
        f'<small>{e(ui["kept_of"].format(kept=kept[ckey(c)], total=fetched[ckey(c)]))}</small></h2><div class="subs">'
        + "".join((f'<div class="sub models"><h4>{e(sb["name"])}</h4>{models_html}</div>' if sb.get("models") else
                   f'<div class="sub"><h4>{e(sb["name"])}</h4><ul>{"".join(item(i) for i in sb["items"])}</ul></div>')
                  for sb in c["subs"])
        + "</div></section>"
        for c in report["categories"])
    health = "".join(f"<li><strong>{e(a)}</strong> : {e(b)}</li>" for a, b in report.get("health", []))
    plan_row = (f'<div class="k"><b>{p["week_after"] - p["week_before"]:+.0f} pt</b><span>{e(ui["k_plan"])} '
                f'({p["week_before"]:.0f} % → {p["week_after"]:.0f} %)</span></div>') if p else ""
    cost = "" if share else f"""
<div class="kpis">
 <div class="k big"><b>{met['cost_usd']:.2f} $</b><span>{e(ui['k_cost'])}</span></div>
 <div class="k"><b>{dur(met['seconds'])}</b><span>{e(ui['k_dur'])}</span></div>
 <div class="k"><b>{n(met['input_total'])}</b><span>{e(ui['k_in'])}</span></div>
 <div class="k"><b>{n(met['output'])}</b><span>{e(ui['k_out'])}</span></div>
 {plan_row}
</div>
<div class="scroll"><table>
 <thead><tr><th>{e(ui['t_step'])}</th><th>{e(ui['t_dur'])}</th><th>{e(ui['t_detail'])}</th></tr></thead>
 <tbody>
  <tr><td>{e(ui['t_fetch'])}</td><td>{dur(raw['fetch_seconds'])}</td><td>{e(ui['t_fetch_d'].format(src=n_src, ok=n_ok, items=n(n_items)))}</td></tr>
  <tr><td>{e(ui['t_llm'])}</td><td>{dur(met['seconds'] - raw['fetch_seconds'])}</td><td>{e(ui['t_llm_d'].format(calls=met['calls'], models=', '.join(met['models'])))}</td></tr>
 </tbody></table></div>
<div class="scroll"><table>
 <thead><tr><th>{e(ui['t_tokens'])}</th><th>{e(ui['t_count'])}</th></tr></thead>
 <tbody>
  <tr><td>{e(ui['t_unc'])}</td><td>{n(met['input'])}</td></tr>
  <tr><td>{e(ui['t_cw'])}</td><td>{n(met['cache_write_5m'])} / {n(met['cache_write_1h'])}</td></tr>
  <tr><td>{e(ui['t_cr'])}</td><td>{n(met['cache_read'])}</td></tr>
  <tr><td>{e(ui['t_out'])}</td><td>{n(met['output'])}</td></tr>
 </tbody></table></div>
<p class="note">{e(ui['note'])}</p>"""
    def fname(l: str, ext: str) -> str:
        return f"report.{ext}" if l == langs[0] else f"report.{l}.{ext}"
    def cur(l: str) -> str:
        return ' aria-current="page"' if l == lang else ""
    switch = ("".join(f'<a href="{fname(l, "html")}"{cur(l)}>{l.upper()}</a>' for l in langs)
              if len(langs) > 1 and not share else "")
    switch = f'<span class="langs" aria-label="{e(ui["langs"])}">{switch}</span>' if switch else ""
    tnote = f'<p class="meta">{e(ui["translated"].format(src=langs[0].upper()))}</p>' if lang != langs[0] and not share else ""
    M = dict(reason=w['reason'], hours=w['hours'], kept=n_kept, items=n(n_items), src=n_src, ok=n_ok)

    cost_sec = "" if share else f'''<section class="band cost" id="cout"><div class="wrap">
<h2>{e(ui['cost_title'].format(cost=f"{met['cost_usd']:.2f}", dur=dur(met['seconds'])))}</h2>
<div class="cols"><div>{cost}</div>
<div class="health"><h3>{e(ui['health'])}</h3><ul>{health}</ul></div></div>
</div></section>
<footer class="band"><div class="wrap">{e(ui['footer'].format(since=w['since'], until=w['until']))}</div></footer>'''
    html = f"""<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(ui["tab"].format(date=title_date))}</title>
<meta name="claude:search" content="{e(ui['desc'])}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Libre+Franklin:wght@400;600;800&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#ffe3dc,#1c1512);--ink:light-dark(#1a1817,#f3e9e4);--mute:light-dark(#5d524e,#b9aaa3);--teal:light-dark(#0d7680,#4fb3bc);--claret:light-dark(#990f3d,#ff7a9c);--line:light-dark(#e9c3b8,#3a2c26);--card:light-dark(#fff3ef,#241b17)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 "Libre Franklin",system-ui,sans-serif;overflow-x:clip}}
a{{color:var(--teal)}}a:focus-visible{{outline:2px solid var(--claret);outline-offset:2px}}
.band{{padding-block:clamp(24px,4vw,56px);padding-inline:max(5vw,16px)}}
.wrap{{max-width:1240px;margin:0 auto}}
header .meta{{color:var(--mute);margin:0 0 8px}}
h1{{font-size:clamp(32px,5vw,52px);line-height:1.05;font-weight:800;margin:0 0 6px}}
.hero{{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:clamp(20px,4vw,48px);margin-top:28px}}
.lead{{border-top:3px solid var(--ink);padding-top:12px;margin-bottom:22px}}
.lead:first-child h3{{font-size:clamp(24px,3vw,32px)}}
.lead h3{{font-size:21px;line-height:1.15;margin:4px 0 8px;font-weight:800}}
.lead p{{margin:0 0 6px;max-width:68ch}}
.tag{{color:var(--claret);font-weight:600;font-size:14px}}
.src{{font-size:14px;color:var(--mute)}}
.chart{{background:var(--card);padding:18px;border-radius:4px}}
.chart h3{{margin:0 0 4px;font-size:19px;line-height:1.2}}
.chart p{{margin:0 0 14px;color:var(--mute);font-size:14px}}
.bar{{display:grid;grid-template-columns:8.5em minmax(0,1fr) 4.5em;gap:8px;align-items:center;font-size:14px;margin:7px 0}}
.track{{position:relative;height:18px}}
.track i,.track b{{position:absolute;left:0;top:0;bottom:0;border-radius:2px}}
.track i{{background:var(--line)}}.track b{{background:var(--teal)}}
.bn{{text-align:right;font-variant-numeric:tabular-nums}}
.legend{{display:flex;gap:16px;font-size:13px;color:var(--mute);margin-top:10px}}
.legend span::before{{content:"";display:inline-block;width:12px;height:12px;margin-right:6px;vertical-align:-1px;background:var(--line)}}
.legend span:first-child::before{{background:var(--teal)}}
nav.scroll{{display:flex;gap:18px;white-space:nowrap;border-block:1px solid var(--line);padding:12px max(5vw,16px);font-weight:600}}
nav a{{color:var(--ink);text-decoration:none}}nav a:hover{{color:var(--claret)}}
@media(min-width:900px){{nav.scroll{{position:sticky;top:0;background:var(--bg);z-index:2}}}}
.cat{{border-top:3px solid var(--ink);padding-top:14px;margin-bottom:40px}}
.cat h2{{font-size:clamp(26px,3vw,34px);line-height:1.05;margin:0 0 16px;font-weight:800;display:flex;flex-wrap:wrap;gap:6px 16px;align-items:baseline}}
.cat h2 small{{font-size:14px;font-weight:400;color:var(--mute)}}
.subs{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,340px),1fr));gap:8px 36px}}
.sub h4{{margin:0 0 6px;color:var(--claret);font-size:15px}}
.sub ul{{list-style:none;margin:0 0 18px;padding:0}}
.sub li{{padding:10px 0;border-bottom:1px solid var(--line)}}
.sub li p{{margin:4px 0 0}}
.vid{{background:var(--claret);color:#fff;font-size:13px;padding:1px 6px;border-radius:2px;margin-right:4px}}
.intro{{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:clamp(20px,4vw,48px);margin-top:22px}}
.intro h2,.focus h2{{font-size:15px;text-transform:uppercase;letter-spacing:.06em;color:var(--claret);margin:0 0 8px}}
.brief ul{{margin:0;padding-left:18px}}.brief li{{margin:3px 0}}.brief a{{color:var(--ink);text-decoration-color:var(--teal)}}
.srcview p{{margin:0 0 8px;font-size:15px}}
.srow{{font-size:13px;margin:4px 0;line-height:1.9}}.srow b{{display:inline-block;min-width:8.5em}}
.chip{{display:inline-block;background:var(--card);border:1px solid var(--line);border-radius:3px;padding:0 6px;margin:0 2px 2px 0;white-space:nowrap}}
.chip i{{font-style:normal;color:var(--teal);font-weight:600}}.chip.user{{border-color:var(--teal)}}.chip.bad{{color:var(--claret);text-decoration:line-through}}
.focus{{background:var(--card);border-block:3px solid var(--teal)}}
.focus h2{{font-size:clamp(26px,3vw,34px);text-transform:none;letter-spacing:0;color:var(--ink)}}
.fcols{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:8px 40px}}
.ftopic h3{{color:var(--teal);margin:0 0 4px}}.ftopic ul{{list-style:none;padding:0;margin:0}}.ftopic li{{padding:10px 0;border-bottom:1px solid var(--line)}}.ftopic li p{{margin:4px 0 0}}
.sub.models{{grid-column:1/-1}}
.model{{border:1px solid var(--line);background:var(--card);padding:16px 18px;margin-bottom:16px;border-radius:4px}}
.model h3{{margin:2px 0 6px;font-size:22px}}.model h5{{margin:12px 0 4px;font-size:14px;text-transform:uppercase;letter-spacing:.05em}}
.bench{{border-collapse:collapse;width:100%;font-size:14px;margin:10px 0;font-variant-numeric:tabular-nums}}
.bench th,.bench td{{text-align:right;padding:5px 8px;border-bottom:1px solid var(--line)}}
.bench th:first-child,.bench td:first-child{{text-align:left}}
.bench td.best{{font-weight:800;color:var(--teal)}}
a.s{{font-size:12px;color:var(--mute)}}
.mnotes,.revs{{margin:6px 0;padding-left:18px;font-size:15px}}.revs{{list-style:none;padding:0}}.revs li{{margin:5px 0}}
.day{{background:var(--teal);color:#fff;font-size:12px;padding:1px 6px;border-radius:2px;margin-left:6px}}
.tone{{display:inline-block;width:1.4em;text-align:center;border-radius:2px;color:#fff;font-weight:800}}
.tp{{background:var(--teal)}}.tn{{background:var(--claret)}}.tm{{background:var(--mute)}}
@media(max-width:760px){{.intro{{grid-template-columns:minmax(0,1fr)}}}}
.cost{{background:var(--ink);color:var(--bg)}}
.cost h2{{font-size:clamp(26px,3vw,34px);margin:0 0 18px;line-height:1.05}}
.kpis{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,170px),1fr));gap:18px;margin-bottom:22px}}
.k b{{display:block;font-size:clamp(26px,3.5vw,40px);font-weight:800;line-height:1.05}}
.k.big b{{color:light-dark(#ff9fb5,#990f3d)}}
.k span{{font-size:14px;opacity:.8}}
.cost table{{border-collapse:collapse;width:100%;margin-bottom:14px;font-size:15px}}
.cost th,.cost td{{text-align:left;padding:7px 10px 7px 0;border-bottom:1px solid color-mix(in srgb,var(--bg) 25%,transparent)}}
.cost .note{{font-size:14px;opacity:.85;max-width:75ch}}
.cols{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:24px 48px}}
.health ul{{margin:0;padding-left:18px}}.health li{{margin:4px 0}}
.scroll{{overflow-x:auto}}
.langs{{float:right;display:flex;gap:6px}}.langs a{{padding:2px 8px;border:1px solid var(--line);border-radius:3px;text-decoration:none;font-weight:600;font-size:14px}}.langs a[aria-current]{{background:var(--ink);color:var(--bg)}}
footer{{font-size:14px;color:var(--mute)}}
@media(max-width:760px){{.hero{{grid-template-columns:minmax(0,1fr)}}}}
</style></head><body>
<header class="band"><div class="wrap">
{switch}<p class="meta">{e(ui['meta'].format(**M))}</p>{tnote}
<h1>{e(ui['title'].format(date=title_date))}</h1>
<div class="intro">
 <div class="brief"><h2>{e(ui['brief'])}</h2><ul>{brief}</ul></div>
 <div class="srcview"><h2>{e(ui['sources'])}</h2><p>{e(ui['sources_line'].format(**M))} {e(report.get("sources_note", ""))}</p>{chips}</div>
</div>
<div class="hero">
 <div>{top}</div>
 <aside class="chart"><h3>{e(report.get("chart_title", ""))}</h3>
  <p>{e(ui['chart_sub'])}</p>{bars}
  <div class="legend"><span>{e(ui['kept'])}</span><span>{e(ui['received'])}</span></div></aside>
</div></div></header>
<nav class="scroll">{f'<a href="#focus">{e(ui["focus_nav"])}</a>' if focus else ''}{nav}{'' if share else f'<a href="#cout">{e(ui["cost_nav"])}</a>'}</nav>
{focus_sec}
<main class="band"><div class="wrap">{cats}</div></main>
{cost_sec}
</body></html>
"""

    # ---------- Markdown ----------
    md = [f"# {ui['title'].format(date=title_date)}", ""]
    if len(langs) > 1 and not share:
        md += [" · ".join(f"[{l.upper()}]({fname(l, 'md')})" if l != lang else f"**{l.upper()}**" for l in langs), ""]
    if lang != langs[0] and not share:
        md += [f"_{ui['translated'].format(src=langs[0].upper())}_", ""]
    md += [f"_{ui['meta'].format(**M)}_", "",
           f"## {ui['brief']}", ""] + [f"- [{t}](#{a})" for t, a in report.get("brief", [])] + ["",
           f"## {ui['sources']}", "", f"{ui['sources_line'].format(**M)} {report.get('sources_note', '')}", ""]
    for c, lst in by_cat.items():
        md.append(f"- **{inv.get(c, ui['unsorted'])}** : " + ", ".join(f"{'★ ' if s_.get('user') else ''}{s_['source']} ({len(s_['items'])})" if s_["ok"] else f"~~{s_['source']}~~" for s_ in lst))
    md.append("")
    if report.get("focus"):
        md += [f"## {ui['focus_title']}", ""]
        for t in report["focus"]:
            md += [f"### {t['topic']}", ""]
            for it in t["items"] or []:
                md.append(f"- <a id=\"{it['id']}\"></a>**{it['title']}**. {it['text']} — {srcs_md(it['sources'])}")
            md += ["" if t["items"] else f"_{ui['nothing']}_", ""]
    md += [f"## {ui['top']}", ""]
    for i, t in enumerate(report["top"], 1):
        md += [f"{i}. <a id=\"{t.get('id','')}\"></a>**{t['title']}** ({t['cat']})  ", f"   {t['text']}  ", f"   {ui['sources_lbl']} : {srcs_md(t['sources'])}", ""]
    for c in report["categories"]:
        md += [f"## {c['name']}", "", f"_{ui['kept_of'].format(kept=kept[ckey(c)], total=fetched[ckey(c)])}_", ""]
        for sb in c["subs"]:
            md += [f"### {sb['name']}", ""]
            if sb.get("models"):
                for m in report.get("models", []):
                    md += [f"#### <a id=\"{m['id']}\"></a>{m['name']} ({m['maker']})", "", m["summary"], ""]
                    if m["bench"]:
                        md += ["| Benchmark | " + " | ".join(m["cols"]) + f" | {ui['source']} |", "|---" * (len(m["cols"]) + 2) + "|"]
                        md += [f"| {nm} | " + " | ".join(str(fmt(v)) for v in vals) + f" | [{sn}]({u}) |" for nm, vals, sn, u in m["bench"]]
                        md.append("")
                    md += [f"- {t} ([{sn}]({u}))" for t, sn, u in m["notes"]]
                    if m["reviews"]:
                        md += ["", f"**{ui['reviews']}**", ""] + [f"- {tone} **{who}** : {txt} ([{ui['source']}]({u}))" for tone, who, txt, u in m["reviews"]]
                    md.append("")
            for it in sb["items"]:
                vid = "🎬 " if it.get("video") else ""
                body = f" {it['text']}" if it["text"] else ""
                md.append(f"- <a id=\"{it.get('id','')}\"></a>{vid}**{it['title']}**.{body} — {srcs_md(it['sources'])}")
            md.append("")
    if share:
        return html, "\n".join(md).rstrip() + "\n"
    md += [f"## {ui['cost_nav']}", "",
           f"| {ui['t_measure']} | {ui['t_value']} |", "|---|---|",
           f"| {ui['k_cost']} | {met['cost_usd']:.2f} $ |",
           f"| {ui['k_dur']} | {dur(met['seconds'])} |",
           f"| {ui['t_fetch']} | {dur(raw['fetch_seconds'])} ({n_src} sources, {n_ok} OK) |",
           f"| {ui['t_calls']} | {met['calls']} ({', '.join(met['models'])}) |",
           f"| {ui['t_in_total']} | {n(met['input_total'])} |",
           f"| — {ui['t_unc']} | {n(met['input'])} |",
           f"| — {ui['t_cw']} | {n(met['cache_write_5m'])} / {n(met['cache_write_1h'])} |",
           f"| — {ui['t_cr']} | {n(met['cache_read'])} |",
           f"| {ui['k_out']} | {n(met['output'])} |"]
    if p:
        md.append(f"| {ui['k_plan']} | {p['week_before']:.0f} % → {p['week_after']:.0f} % |")
    md += ["", f"## {ui['health']}", ""] + [f"- **{a}** : {b}" for a, b in report.get("health", [])]
    return html, "\n".join(md) + "\n"


def render_dir(run: Path, langs: list[str], full: bool = False) -> dict:
    """run/report.json (+ report.<lang>.json) -> report[.<lang>].html/.md; full adds cost + switcher."""
    raw = json.loads((run / "raw.json").read_text())
    mp = run / "metrics.json"
    met = json.loads(mp.read_text()) if full and mp.exists() else None
    res = {}
    for l in langs:
        stem = "report" if l == langs[0] else f"report.{l}"
        p = run / f"{stem}.json"
        if not p.exists():
            res[l] = {"error": f"{p.name} missing"}
            continue
        h, m = build(json.loads(p.read_text()), raw, met, langs, share=not full)
        (run / f"{stem}.html").write_text(h, encoding="utf-8")
        (run / f"{stem}.md").write_text(m, encoding="utf-8")
        res[l] = {"html": str(run / f"{stem}.html"), "md": str(run / f"{stem}.md")}
    return res
