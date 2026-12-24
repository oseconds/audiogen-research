#!/bin/sh
set -eu
input=${1:?provide a folder containing raw/ and derived/}
output=${2:?provide a new empty output path}
mkdir "$output"
measure() { python3 "$(dirname "$0")/measure.py" "$@"; }
measure summary "$input"/raw/*.wav > "$output/raw.csv"
measure summary "$input"/derived/*.wav > "$output/derived.csv"
measure period "$input"/raw/D[01].wav > "$output/period.csv"
measure tone --historical "$input"/raw/T?.wav --parent "$input/raw/T0.wav" --repeat "$input/raw/T1.wav" > "$output/tones.csv"
