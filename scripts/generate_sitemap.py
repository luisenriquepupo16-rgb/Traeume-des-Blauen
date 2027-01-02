"""Genera docs/sitemap.xml a partir de las páginas HTML de docs/."""
from pathlib import Path
from urllib.parse import quote

BASE_URL = "https://luisenriquepupo16-rgb.github.io/Traeume-des-Blauen/"
DOCS = Path(__file__).resolve().parent.parent / "docs"
EXCLUDE = {"404.html"}


def page_url(page: Path) -> str:
    path = page.relative_to(DOCS).as_posix()
    if path.endswith("index.html"):
        path = path[: -len("index.html")]
    return BASE_URL + quote(path)


def main() -> None:
    urls = sorted(page_url(p) for p in DOCS.rglob("*.html") if p.name not in EXCLUDE)
    entries = "".join(f"    <url>\n        <loc>{url}</loc>\n    </url>\n" for url in urls)
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{entries}</urlset>\n"
    )
    (DOCS / "sitemap.xml").write_text(xml, encoding="utf-8", newline="\n")
    print(f"Mapa del sitio con {len(urls)} páginas.")


if __name__ == "__main__":
    main()
