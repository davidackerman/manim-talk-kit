#!/bin/sh
# Make the README's animated pictures from the rendered clips: every step of an example, joined.
#   sh looks/make_gifs.sh            needs ffmpeg on the path
cd "$(dirname "$0")/.." || exit 1
mkdir -p looks/gallery
for d in deck/steps/*/; do
  name=$(basename "$d")
  n=$(ls "$d"step_*.mp4 | wc -l); in=""; for f in "$d"step_*.mp4; do in="$in -i $f"; done
  ffmpeg -y -loglevel error $in -filter_complex "concat=n=$n:v=1,setpts=PTS/1.3,fps=10,scale=480:-1:flags=lanczos,tpad=stop_mode=clone:stop_duration=1.5,split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=bayer:bayer_scale=4" looks/gallery/$name.gif
done
