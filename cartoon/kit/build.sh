#!/bin/sh
# usage: sh cartoon/kit/build.sh cartoon/<episode>     -> <episode>/out/film.mp4   (needs LEMO, see setup.sh)
set -e
K=$(cd "$(dirname "$0")" && pwd); E=$(cd "$1" && pwd); : "${LEMO:=$HOME/lemo-opuscar}"; export LEMO; mkdir -p "$E/voice" "$E/out"
(cd "$LEMO" && .venv/bin/python core/tts/tts.py "$E/lines.json" "$E/voice")
python3 "$K/align.py" "$E"
"$LEMO/.venv/bin/python" "$E/audio.py"
N=$(python3 -c "import json,sys;print(int(json.load(open(sys.argv[1]))['dur']*30))" "$E/timing.json"); H=$((N/2))
node "$K/render.js" "$E" video 0 $H "$E/out/a.mp4" & P=$!
node "$K/render.js" "$E" video $H $N "$E/out/b.mp4"; wait $P
printf "file a.mp4\nfile b.mp4\n" > "$E/out/list.txt"; ffmpeg -v error -y -f concat -i "$E/out/list.txt" -c copy "$E/out/silent.mp4"
LEMO_COLOR=bt709 sh "$LEMO/core/render/mux.sh" "$E/out/silent.mp4" "$E/out/mix.wav" "$E/out/film.mp4" 30 0
