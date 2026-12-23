#!/usr/bin/env python3
"""Build text.html (文字版) from docs/*.md — a clean text-only reading page, no images."""
import html
import re
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT / "docs"
OUT_FILE = ROOT / "text.html"
EXTENSIONS = ["tables", "fenced_code", "toc", "sane_lists"]

CSS = """
  :root{
    --paper:#FBF8F0;
    --card:#FFFDF8;
    --ink:#1F2328;
    --ink-2:#4A5259;
    --muted:#6E7781;
    --line:rgba(31,35,40,.14);
    --blue:#0969DA;
    --yellow:#FFE45C;
    --yellow-soft:#FFF3B0;
    --hand:"KaiTi","Kaiti SC","STKaiti","LXGW WenKai","Comic Sans MS",cursive;
    --sans:system-ui,-apple-system,"PingFang SC","Hiragino Sans GB","Microsoft YaHei","Noto Sans SC",sans-serif;
    --mono:"Cascadia Code","JetBrains Mono","SFMono-Regular",Consolas,"Liberation Mono",monospace;
    --sketch:255px 15px 225px 15px / 15px 225px 15px 255px;
    --top:104px;
  }
  *{box-sizing:border-box}
  html{-webkit-text-size-adjust:100%;scroll-padding-top:var(--top)}
  body{
    margin:0;
    color:var(--ink);
    font-family:var(--sans);
    font-size:16.5px;
    line-height:1.9;
    background-color:var(--paper);
    background-image:
      linear-gradient(rgba(9,105,218,.055) 1px, transparent 1px),
      linear-gradient(90deg, rgba(9,105,218,.055) 1px, transparent 1px);
    background-size:28px 28px;
  }
  a{color:var(--blue)}
  :focus-visible{outline:3px solid var(--blue);outline-offset:3px;border-radius:4px}

  /* sticky header: brand + version switch, then compact chapter TOC */
  .topbar{position:sticky;top:0;z-index:50;background:var(--paper);border-bottom:2px solid var(--ink)}
  .topbar-inner{max-width:1180px;margin:0 auto;padding:8px 20px 4px;display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
  .brand{display:inline-flex;align-items:baseline;gap:8px;text-decoration:none;color:var(--ink);font-family:var(--hand);font-size:21px;font-weight:700;line-height:1.3;white-space:nowrap}
  .brand small{font-family:var(--sans);font-size:12px;font-weight:600;color:var(--muted);letter-spacing:.12em}
  .switch{display:inline-flex;align-items:center;gap:4px;font-family:var(--hand);font-size:15.5px;font-weight:700;line-height:1.5}
  .switch a{text-decoration:none;color:var(--ink-2);padding:2px 12px;border:2px solid transparent;border-radius:999px;white-space:nowrap}
  .switch a:hover{background:rgba(255,228,92,.45)}
  .switch a[aria-current="page"]{background:var(--yellow);border-color:var(--ink);color:var(--ink)}
  .toc{max-width:1180px;margin:0 auto;padding:0 20px 8px;display:flex;align-items:center;gap:4px;overflow-x:auto;scrollbar-width:none}
  .toc::-webkit-scrollbar{display:none}
  .toc-title{flex:none;font-family:var(--hand);font-size:15px;font-weight:700;color:var(--muted);margin-right:2px}
  .toc a{flex:none;display:inline-flex;align-items:baseline;gap:5px;text-decoration:none;color:var(--ink);font-size:13px;font-weight:600;line-height:1.5;padding:1px 9px;border-radius:999px;white-space:nowrap}
  .toc a:hover{background:rgba(255,228,92,.45)}
  .toc .num{font-family:var(--hand);font-size:14px;font-weight:700;color:var(--muted)}

  /* chapters */
  main{max-width:720px;margin:0 auto;padding:10px 20px 60px}
  .chapter{padding-top:22px}
  .chapter + .chapter{margin-top:44px;padding-top:38px;border-top:2px dashed rgba(31,35,40,.22)}
  .chapter h2{font-family:var(--hand);font-size:clamp(28px,4.2vw,36px);line-height:1.3;font-weight:700;margin:0 0 16px;text-wrap:balance}
  .chapter h3{display:flex;align-items:center;gap:10px;font-family:var(--hand);font-size:24px;line-height:1.4;font-weight:700;margin:32px 0 8px}
  .chapter h3::before{content:"";flex:none;width:22px;height:4px;border-radius:2px;background:var(--ink);transform:rotate(-5deg)}
  .chapter h4{font-size:18px;line-height:1.5;font-weight:700;margin:24px 0 6px}
  .chapter p{margin:14px 0}
  .chapter ul,.chapter ol{margin:12px 0;padding-left:1.6em}
  .chapter li{margin:6px 0}
  .chapter li::marker{color:var(--muted);font-weight:700}
  .chapter blockquote{margin:18px 0;padding:12px 18px;background:var(--card);border-left:4px solid var(--yellow);border-radius:0 12px 12px 0;color:var(--ink-2)}
  .chapter blockquote p{margin:4px 0}
  .chapter hr{border:0;border-top:2px dashed rgba(31,35,40,.22);margin:30px 0 16px}
  .chapter a{overflow-wrap:anywhere}

  /* inline code, code blocks, tables */
  code{font-family:var(--mono);font-size:.88em;font-variant-ligatures:none;background:rgba(31,35,40,.06);border:1px solid rgba(31,35,40,.12);border-radius:5px;padding:.08em .38em}
  pre{overflow-x:auto;background:var(--card);border:2px solid var(--ink);border-radius:12px;padding:14px 16px;margin:16px 0;line-height:1.7;box-shadow:4px 4px 0 rgba(31,35,40,.10)}
  pre code{background:none;border:0;border-radius:0;padding:0;font-size:13.5px}
  .table-wrap{overflow-x:auto;margin:16px 0}
  table{width:100%;border-collapse:collapse;font-size:15px;line-height:1.7;background:var(--card)}
  th,td{border:1px solid rgba(31,35,40,.18);padding:8px 12px;text-align:left;vertical-align:top}
  th{background:var(--yellow-soft);font-weight:700;white-space:nowrap}
  tbody tr:nth-child(even){background:rgba(255,228,92,.12)}

  /* text caption for illustrations that the illustrated version carries as figures */
  .fig-cap{margin:14px 0;padding:2px 0 2px 12px;border-left:3px solid var(--yellow);color:var(--muted);font-size:14px;line-height:1.7}

  footer{max-width:720px;margin:0 auto;padding:0 20px 70px;color:var(--muted);font-size:14px}
  footer p{margin:0;padding-top:16px;border-top:2px dashed rgba(31,35,40,.22)}
  footer a{font-weight:600}

  @media (max-width:560px){
    :root{--top:84px}
    body{font-size:16px}
    .topbar-inner{padding:6px 16px 2px;gap:8px}
    .brand{font-size:18px}
    .brand small{display:none}
    .switch{font-size:14.5px}
    .switch a{padding:1px 10px}
    .toc{padding:0 16px 6px}
    .table-wrap table{min-width:540px}
    main{padding:6px 16px 48px}
    footer{padding:0 16px 56px}
  }
"""


def shift_headings(fragment: str) -> str:
    """docs use ## / ### under the chapter H1; push them one level down so the chapter h2 stays top."""
    fragment = re.sub(
        r"<h([2-5])(\b[^>]*)>",
        lambda m: f"<h{min(int(m.group(1)) + 1, 6)}{m.group(2)}>",
        fragment,
    )
    return re.sub(
        r"</h([2-5])>",
        lambda m: f"</h{min(int(m.group(1)) + 1, 6)}>",
        fragment,
    )


def normalize_nested_bullets(text: str) -> str:
    """python-markdown wants 4-space indents for nested lists; docs use 3. Skip code fences."""
    out, fenced = [], False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            fenced = not fenced
        elif not fenced:
            line = re.sub(r"^ {2,3}- ", "    - ", line)
        out.append(line)
    return "\n".join(out)


def render_chapter(path: Path):
    raw = path.read_text(encoding="utf-8")
    lines = raw.splitlines()
    if lines and lines[0].startswith("# "):
        title = lines[0][2:].strip()
        raw = "\n".join(lines[1:])
    else:
        title = path.stem

    raw = normalize_nested_bullets(raw)
    body = markdown.markdown(raw, extensions=EXTENSIONS)

    # illustrations: keep only a one-line text caption, never an <img>/<svg>
    body = re.sub(
        r'<p>\s*<img\b[^>]*\balt="([^"]*)"[^>]*>\s*</p>',
        lambda m: f'<p class="fig-cap">图：{m.group(1)}</p>' if m.group(1).strip() else "",
        body,
    )
    body = re.sub(r"<img\b[^>]*>", "", body)
    body = re.sub(r"<svg\b.*?</svg>", "", body, flags=re.S)

    # markdown links between chapters become in-page anchors
    body = re.sub(r'href="(?:\.\./)?README\.md"', 'href="#toc"', body)
    body = re.sub(r'href="(\d{2})-[^"/]*\.md"', lambda m: f'href="#ch{int(m.group(1))}"', body)

    # wide tables scroll instead of breaking the 720px column
    body = body.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")

    body = shift_headings(body)
    return title, body


def main() -> None:
    files = sorted(DOCS_DIR.glob("*.md"))
    if not files:
        raise SystemExit(f"no markdown files found in {DOCS_DIR}")

    chapters = []
    toc_items = []
    for n, path in enumerate(files, start=1):
        title, body = render_chapter(path)
        chapters.append(
            f'  <section class="chapter" id="ch{n}">\n'
            f"    <h2>{html.escape(title)}</h2>\n"
            f"{body}\n"
            f"  </section>"
        )
        label = re.sub(r"^第\s*\d+\s*章[\s\u3000]*", "", title) or title
        label = re.split(r"[：:]", label, maxsplit=1)[0].strip() or label
        toc_items.append(f'    <a href="#ch{n}"><span class="num">{n:02d}</span>{html.escape(label)}</a>')

    page = f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light">
<meta name="description" content="GitHub 图文入门·文字版：8 章纯文字教程，适合通读、检索与离线阅读。">
<title>GitHub 图文入门 · 文字版</title>
<style>{CSS}</style>
</head>
<body id="top">
<header class="topbar">
  <div class="topbar-inner">
    <a class="brand" href="#top">GitHub 图文入门 <small>文字版</small></a>
    <nav class="switch" aria-label="版本切换">
      <a href="index.html">图文版</a>
      <a href="text.html" aria-current="page">文字版</a>
    </nav>
  </div>
  <nav class="toc" id="toc" aria-label="章节目录">
    <span class="toc-title">目录</span>
{chr(10).join(toc_items)}
  </nav>
</header>
<main>
{chr(10).join(chapters)}
</main>
<footer>
  <p>GitHub 图文入门 · 文字版（由 docs/ 下的 Markdown 生成）　想对照插图看？<a href="index.html">切回图文版 →</a></p>
</footer>
</body>
</html>
"""
    OUT_FILE.write_text(page, encoding="utf-8")
    print(f"built {OUT_FILE.name}: {len(files)} chapters, {len(page):,} bytes")


if __name__ == "__main__":
    main()
