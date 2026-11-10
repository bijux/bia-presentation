#!/bin/sh
set -eu
repository_dir=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
cd "$repository_dir"

build_one() {
  deck="$1"
  python3 shared/build_support.py "$deck"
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
