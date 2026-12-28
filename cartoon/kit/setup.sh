#!/bin/sh
# Installs the voice (Kokoro), music samples and audio tools into $LEMO (default ~/lemo-opuscar), pinned to the version this style was made with.
# Also needed: ffmpeg 7+, Node with playwright + Chromium, and: pip install pocketsphinx numpy scipy soundfile
set -e
LEMO=${LEMO:-$HOME/lemo-opuscar}; REV=439b98af08b04400f8fd8a8dd19cd773c0c96532
if [ ! -d "$LEMO/core" ]; then mkdir -p "$LEMO"; cd "$LEMO"; git init -q; git remote add origin https://github.com/lemomo-ai/lemo-opuscar.git; git fetch -q --depth 1 origin $REV; git checkout -q FETCH_HEAD; fi
cd "$LEMO"; LEMO_OPUSCAR_HOME="$LEMO" sh plugin/skills/lemo-opuscar/scripts/setup.sh deps voice music
for l in vsco2ce vcsl; do sh tools/fetch.sh instruments $l; done
echo "ready: export LEMO=$LEMO"
