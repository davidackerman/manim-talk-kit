#!/bin/sh
# Make the README's animated pictures from the rendered clips: every step of an example, joined.
#   sh looks/make_gifs.sh            needs ffmpeg on the path
cd "$(dirname "$0")/.." || exit 1
mkdir -p looks/gallery
gif() {  # look, example, output, width
  d=deck/steps-$1; [ "$1" = plotter ] && d=deck/steps
  n=$(ls $d/$2/step_*.mp4 | wc -l)
  in=""; for f in $d/$2/step_*.mp4; do in="$in -i $f"; done
  ffmpeg -y -loglevel error $in -filter_complex "concat=n=$n:v=1,setpts=PTS/1.3,fps=10,scale=$4:-1:flags=lanczos,tpad=stop_mode=clone:stop_duration=1.5,split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=bayer:bayer_scale=4" $3
}
for look in plotter blueprint explainer chalkboard; do gif $look schematic looks/$look.gif 640; done
gif explainer schematic looks/gallery/schematic.gif 480
gif plotter viewer looks/gallery/viewer.gif 480
gif blueprint volume looks/gallery/volume.gif 480
gif chalkboard solid looks/gallery/solid.gif 480
gif explainer timeline looks/gallery/timeline.gif 480
gif plotter drawn looks/gallery/drawn.gif 480
gif explainer deform looks/gallery/deform.gif 480
gif blueprint search looks/gallery/search.gif 480
gif chalkboard scroll looks/gallery/scroll.gif 480
gif plotter zoom looks/gallery/zoom.gif 480
gif blueprint turn looks/gallery/turn.gif 480
gif plotter deform3d looks/gallery/deform3d.gif 480
gif chalkboard example looks/gallery/example.gif 480
classic() {  # example, output
  n=$(ls deck/styles/$1/step_*.mp4 | wc -l); in=""; for f in deck/styles/$1/step_*.mp4; do in="$in -i $f"; done
  ffmpeg -y -loglevel error $in -filter_complex "concat=n=$n:v=1,setpts=PTS/1.3,fps=10,scale=420:-1:flags=lanczos,tpad=stop_mode=clone:stop_duration=1.5,split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=bayer:bayer_scale=4" $2
}
for s in classic_graph classic_transform classic_surface; do classic $s looks/gallery/$s.gif; done
