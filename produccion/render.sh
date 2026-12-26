#!/bin/bash
# uso: render.sh carpeta_nueva salida.mp4
cd "$(dirname "$0")" || exit 1
mkdir "$1" || exit 1
n=$("${PY:-python3}" -c "from tiempos import END; print(int(END*30))") || exit 1
for k in 0 1 2 3
do
  node r.js "$1" "$k" 4 "$n" &
done
wait
printf "file '0.mp4'\nfile '1.mp4'\nfile '2.mp4'\nfile '3.mp4'\n" > "$1/l.txt"
ffmpeg -y -loglevel error -f concat -safe 0 -i "$1/l.txt" -i mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 19 -maxrate 10M -bufsize 16M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart "$2"
ls -la "$2"
