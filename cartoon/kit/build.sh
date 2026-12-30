#!/bin/sh
# sh cartoon/kit/build.sh cartoon/episodes/<name> [preview]   -> out/episode.mp4, short.mp4, thumbnail.jpg, cover.jpg, captions.srt, upload.md
# "preview" stops after the voice, timing, stills, sound mix, art and text: check st/ and fix before the full render. Needs LEMO (kit/setup.sh).
# A line in lines.json may have "say": the same words respelled for the voice (same word count); "text" is what the subtitles show.
set -e
K=$(cd "$(dirname "$0")" && pwd); E=$(cd "$1" && pwd); : "${LEMO:=$HOME/lemo-opuscar}"; export LEMO; mkdir -p "$E/voice" "$E/out"; PY="$LEMO/.venv/bin/python"
if [ ! -f "$E/voice/.done" ] || [ "$E/lines.json" -nt "$E/voice/.done" ]; then python3 -c "import json,sys;L=json.load(open(sys.argv[1]));[l.update(text=l.get('say',l['text'])) for l in L];json.dump(L,open(sys.argv[2],'w'))" "$E/lines.json" "$E/voice/say.json"; (cd "$LEMO" && $PY core/tts/tts.py "$E/voice/say.json" "$E/voice" | tail -1); touch "$E/voice/.done"; fi
python3 "$K/align.py" "$E" | grep -v @ || true
python3 - "$E" <<'P'
import json,os,sys
E=sys.argv[1]; h=json.load(open(E+'/meta.json'))['short'].get('hook'); p=E+'/hook/lines.json'; os.makedirs(E+'/hook/voice',exist_ok=True)
new=json.dumps([dict(id='l0',text=h['say'],voice='am_michael',speed=1.04,gap=.3)]) if h else ''
if h and (not os.path.exists(p) or open(p).read()!=new): open(p,'w').write(new); open(E+'/hook/todo','w').close()
P
if [ -f "$E/hook/todo" ]; then (cd "$LEMO" && $PY core/tts/tts.py "$E/hook/lines.json" "$E/hook/voice" | tail -1); rm "$E/hook/todo"; fi
if [ -f "$E/hook/lines.json" ]; then python3 "$K/align.py" "$E/hook" | grep -v @ || true; python3 -c "import json,sys;E=sys.argv[1];h=json.load(open(E+'/meta.json'))['short']['hook'];t=json.load(open(E+'/hook/timing.json'));h.update(dur=t['dur'],words=t['words']);open(E+'/hook.js','w').write('window.HOOK='+json.dumps(h)+';')" "$E"; else echo > "$E/hook.js"; fi
node "$K/make.js" "$E" shots; $PY "$K/score.py" "$E"; MODE=tall node "$K/make.js" "$E" short; $PY "$K/short_mix.py" "$E"; node "$K/make.js" "$E" art; python3 "$K/pack.py" "$E"
[ "$2" = preview ] && exit 0
node "$K/make.js" "$E" video "$E/out/wide.mp4"; MODE=tall node "$K/make.js" "$E" video "$E/out/tall.mp4"
S=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$E/out/tall.mp4")
AF="loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.84:level=disabled"
ffmpeg -v error -y -i "$E/out/wide.mp4" -i "$E/out/mix.wav" -map 0:v -map 1:a -af "$AF" -c:v copy -c:a aac -b:a 320k -ar 48000 -movflags +faststart -shortest "$E/out/episode.mp4"
ffmpeg -v error -y -i "$E/out/tall.mp4" -i "$E/out/short.wav" -map 0:v -map 1:a -af "$AF,afade=t=out:st=$(python3 -c "print($S-.3)"):d=0.3" -c:v copy -c:a aac -b:a 256k -ar 48000 -movflags +faststart -shortest "$E/out/short.mp4"
ls -la "$E/out/episode.mp4" "$E/out/short.mp4"
