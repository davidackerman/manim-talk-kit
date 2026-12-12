#!/bin/sh
# Render every example scene in one look, into the folder the deck plays that look from.
#   sh render_examples.sh              the default look, into ../deck/steps
#   sh render_examples.sh blueprint    into ../deck/steps-blueprint
#   JOBS=6 sh render_examples.sh slate --draft
look=${1:-plotter}; shift 2>/dev/null
out=../deck/steps; [ "$look" = plotter ] || out=../deck/steps-$look
cd "$(dirname "$0")" || exit 1
printf '%s\n' \
  "example_scene.py Example example" "example_schematic.py ExampleSchematic schematic" \
  "example_more.py ExampleTimeline timeline" "example_more.py ExampleSolid solid" \
  "example_more.py ExampleVolume volume" "example_more.py ExampleViewer viewer" \
  "example_deform.py ExampleDrawn drawn" "example_deform.py ExampleDeform deform" \
  "example_deform.py ExampleDeform3D deform3d" "example_extra.py ExampleSearch search" \
  "example_extra.py ExampleScroll scroll" "example_extra.py ExampleZoom zoom" \
  "example_extra.py ExampleTurn turn" |
  TALK_LOOK=$look xargs -P "${JOBS:-4}" -L 1 sh -c 'python render_steps.py "$1" "$2" "'"$out"'/$3" '"$*"' >/dev/null 2>&1 && echo "done $3" || echo "FAILED $3"' sh
