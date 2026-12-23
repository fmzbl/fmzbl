#!/bin/sh
# Build the Fresco Script and Fresco manual PDF.
# Requires WeasyPrint. No Python tooling is authored or invoked by this project:
# the HTML/CSS sources are assembled with cat and rendered by the weasyprint CLI.
set -eu
cd "$(dirname "$0")"
OUT="../Fresco-FrescoScript-Manual-0.1.0.pdf"
mkdir -p build
cat \
  src/00-front.html \
  src/01-overview.html \
  src/02-ai-workflow.html \
  src/03-fresco-start.html \
  src/04-ai-fresco.html \
  src/05-plugins.html \
  src/06-computer.html \
  src/07-fresco-config.html \
  src/08-fsct-cli.html \
  src/09-fsct-language.html \
  src/10-fsct-host.html \
  src/11-reference.html \
  src/12-releases.html \
  > build/manual.html
weasyprint --base-url "$PWD/" build/manual.html "$OUT"
echo "Wrote $OUT"
