#!/bin/sh
set -eu
repository_dir=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
cd "$repository_dir"

build_one() {
  deck="$1"
  output_dir="$deck/artifacts/build"
  mkdir -p "$output_dir"
  latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error \
    -jobname="$deck" -outdir="$output_dir" "$deck/source/deck.tex" \
    > "$output_dir/build.log" 2>&1
  cp "$output_dir/$deck.pdf" "$deck.pdf"
  printf '%s\n' "Built $deck.pdf"
}

case "${1:-all}" in
  all)
    build_one bia-astro & astro_pid=$!
    build_one bia-ro-crate-validator & validator_pid=$!
    astro_status=0
    validator_status=0
    wait "$astro_pid" || astro_status=$?
    wait "$validator_pid" || validator_status=$?
    test "$astro_status" -eq 0 && test "$validator_status" -eq 0
    ;;
  bia-astro|bia-ro-crate-validator) build_one "$1" ;;
  *) printf '%s\n' 'Use: sh shared/build.sh [all|bia-astro|bia-ro-crate-validator]' >&2; exit 2 ;;
esac
