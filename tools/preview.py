"""Local preview of README.md in GitHub's light and dark themes (approximation of github.com)."""
import re, sys, pathlib
from markdown_it import MarkdownIt

root = pathlib.Path(sys.argv[1]).resolve()
css_dir = pathlib.Path(sys.argv[2])
out = pathlib.Path(sys.argv[3])
md = MarkdownIt("commonmark", {"html": True}).enable("table")
body = md.render((root / "README.md").read_text())
body = body.replace('src="./', f'src="file://{root}/').replace('srcset="./', f'srcset="file://{root}/')
for theme, bg in [("light", "#ffffff"), ("dark", "#0d1117")]:
    b = body
    # resolve <picture> the way GitHub does for this theme
    def pick(m):
        block = m.group(0)
        src = re.search(rf'media="\(prefers-color-scheme: {theme}\)" srcset="([^"]+)"', block)
        img = re.search(r"<img[^>]*>", block).group(0)
        if src:
            img = re.sub(r'src="[^"]+"', f'src="{src.group(1)}"', img)
        return img
    b = re.sub(r"<picture>.*?</picture>", pick, b, flags=re.S)
    css = (css_dir / f"github-markdown-{theme}.css").read_text()
    for w in (880, 390):
        html = (f"<!doctype html><html><head><meta charset=utf-8><style>{css} body{{margin:0;background:{bg}}}"
                f".markdown-body{{box-sizing:border-box;max-width:{w}px;padding:{24 if w>400 else 14}px}}</style></head>"
                f"<body><article class='markdown-body'>{b}</article></body></html>")
        (out / f"preview-{theme}-{w}.html").write_text(html)
