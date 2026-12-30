#!/bin/bash
set -eu
umask 077
src=$(cd "$(dirname "$0")/.." && pwd -P)
case ${1:-} in
install)
  base="$HOME/.agents/skills"
  dst="$base/engineering-zh"
  mkdir -p "$base"
  if [ -e "$dst" ] || [ -L "$dst" ]; then
    diff -qr "$src" "$dst" || { echo '同名内容不同，已保留原目录' >&2; exit 1; }
    echo '已安装'
    exit 0
  fi
  mkdir "$dst"
  mkdir "$dst/scripts"
  cp "$src/SKILL.md" "$dst/"
  cp "$src/scripts/local.sh" "$dst/scripts/"
  diff -qr "$src" "$dst"
  echo '安装校验通过'
  ;;
read|add)
  root=$(git rev-parse --show-toplevel 2>/dev/null || pwd -P)
  key=$(printf '%s' "$root" | shasum -a 256 | cut -d' ' -f1)
  test "${#key}" = 64
  dir="$HOME/.local/state/engineering-zh/$key"
  file="$dir/lessons.md"
  if [ "$1" = read ]; then
    if [ -f "$file" ]; then tail -n 30 "$file"; fi
    exit 0
  fi
  test -n "${2:-}"
  case "$2" in *$'\n'*|*$'\r'*) exit 2;; esac
  mkdir -p "$dir"
  if [ -f "$file" ] && grep -Fxq -- "$2" "$file"; then exit 0; fi
  printf '%s\n' "$2" >> "$file"
  ;;
*) echo 'install | read | add TEXT' >&2; exit 2;;
esac
