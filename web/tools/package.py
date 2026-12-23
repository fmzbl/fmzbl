"""Assemble the static site from an explicit list of public files."""
from pathlib import Path
from zipfile import ZipFile
from argparse import ArgumentParser

root = Path("/home/facu/code/fmzbl.github.io")
parser = ArgumentParser(description=__doc__)
parser.add_argument("output", type=Path)
args = parser.parse_args()
files = [
    "CNAME",
    "index.html",
    "open-source.html",
    "firm.html",
    "about.html",
    "CHANGELOG.md",
    "VERSION",
    "robots.txt",
    "sitemap.xml",
    "404.html",
    "health",
    "health.html",
    "style.css",
    "site.js",
    "install/fresco.sh",
    "install/fresco.ps1",
    "assets/studio.png",
    "assets/touch.png",
    "assets/mark.svg",
    "assets/mark-on-coral.svg",
    "assets/fresco.svg",
    "assets/app/home.png",
    "assets/app/plugins-light.png",
    "assets/app/plugins.png",
    "assets/app/settings-focus-light.png",
    "assets/app/settings-focus.png",
    "assets/app/runs-focus-light.png",
    "assets/app/runs-focus.png",
    "assets/app/source-tree-light.png",
    "assets/app/source-tree.png",
    "assets/app/source.png",
    "assets/app/portfolio.png",
    "assets/app/home-chat.png",
    "assets/app/home-inbox.png",
    "assets/app/source-controls.png",
    "assets/app/source-code.png",
    "assets/app/portfolio-detail.png",
    "assets/app/portfolio-light.png",
    "assets/app/portfolio-detail-light.png",
    "assets/app/source-focus-light.png",
    "assets/app/home-chat-light.png",
    "assets/app/home-light.png",
    "assets/app/source-focus.png",
    "assets/app/portfolio-controls.png",
    "assets/app/portfolio-map.png",
    "assets/app/fresco-icon.png",
    "assets/app/fresco-icon.ico",
    "assets/fresco-script.svg", "assets/mosaic.svg",
    "assets/mark-invert.svg",
    "assets/mark-invert-badge.svg",
    "assets/fonts/inter-tight-medium.woff2",
    "assets/fonts/plex-mono-regular.woff2",
    "assets/fonts/OFL-Inter-Tight.txt",
    "assets/fonts/OFL-IBM-Plex-Mono.txt",
    "install/fresco-script.sh",
]
for path in files:
    if not (root / path).is_file():
        parser.error(f"Missing {path}")
with ZipFile(args.output, "w") as bundle:
    for path in files:
        bundle.write(root / path, path)
