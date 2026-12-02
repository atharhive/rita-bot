#!/usr/bin/env bash
# Install Rita Bot skills into a Hermes skills directory.
#
#   ./install.sh                  install every skill
#   ./install.sh --category dev   install one category
#   ./install.sh --skill quality-pass
#   ./install.sh --list           list what is available, install nothing
#
# Destination: ${HERMES_HOME:-$HOME/.hermes}/skills/rita-bot/<category>/<skill>
# Existing skill directories are never replaced without a prompt.
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC_ROOT="$REPO_DIR/skills"
HERMES_HOME="${HERMES_HOME:-$HOME/.hermes}"
DEST_ROOT="$HERMES_HOME/skills/rita-bot"

CATEGORY=""
SKILL=""
ASSUME_YES=0

usage() {
  sed -n '2,10p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'
  cat <<'EOF'

Options:
  --category NAME   install only that category (dev, research, productivity, creative, media)
  --skill NAME      install only that skill
  --dest PATH       install root (default: $HERMES_HOME/skills/rita-bot)
  --hermes-home P   override $HERMES_HOME
  -y, --yes         overwrite existing skills without asking
  --list            list available skills and categories
  -h, --help        this message
EOF
}

while [ $# -gt 0 ]; do
  case "$1" in
    --list) LIST=1; shift ;;
    --category) CATEGORY="${2:?--category needs a value}"; shift 2 ;;
    --category=*) CATEGORY="${1#*=}"; shift ;;
    --skill) SKILL="${2:?--skill needs a value}"; shift 2 ;;
    --skill=*) SKILL="${1#*=}"; shift ;;
    --dest) DEST_ROOT="${2:?--dest needs a value}"; shift 2 ;;
    --dest=*) DEST_ROOT="${1#*=}"; shift ;;
    --hermes-home) HERMES_HOME="${2:?--hermes-home needs a value}"; shift 2 ;;
    --hermes-home=*) HERMES_HOME="${1#*=}"; DEST_ROOT="$HERMES_HOME/skills/rita-bot"; shift ;;
    -y|--yes) ASSUME_YES=1; shift ;;
    -h|--help) usage; exit 0 ;;
    *) echo "unknown option: $1" >&2; usage; exit 2 ;;
  esac
done

[ -d "$SRC_ROOT" ] || { echo "skills/ not found next to install.sh" >&2; exit 1; }

if [ "${LIST:-0}" = "1" ]; then
  echo "Rita Bot skills (source: $SRC_ROOT)"
  echo
  for catdir in "$SRC_ROOT"/*/; do
    cat_name="$(basename "$catdir")"
    echo "$cat_name/"
    for skilldir in "$catdir"*/; do
      [ -f "${skilldir}SKILL.md" ] || continue
      name="$(basename "$skilldir")"
      desc="$(grep -m1 '^description:' "${skilldir}SKILL.md" | sed 's/^description:[[:space:]]*//; s/^"//; s/"$//')"
      printf '  %-45s %s\n' "$name" "$desc"
    done
    echo
  done
  exit 0
fi

if [ -n "$CATEGORY" ] && [ ! -d "$SRC_ROOT/$CATEGORY" ]; then
  echo "no such category: $CATEGORY" >&2
  echo "available: $(ls -1 "$SRC_ROOT" | tr '\n' ' ')" >&2
  exit 2
fi

confirm() {
  local target="$1"
  if [ "$ASSUME_YES" = "1" ]; then return 0; fi
  if [ ! -t 0 ]; then
    echo "    exists, skipped (re-run with --yes to overwrite): $target"
    return 1
  fi
  printf '    %s already exists. Overwrite? [y/N] ' "$target"
  read -r answer </dev/tty || answer="n"
  case "$answer" in y|Y|yes|YES) return 0 ;; *) echo "    skipped"; return 1 ;; esac
}

installed=0
skipped=0
declare -a env_notes=()

install_one() {
  local category="$1" name="$2"
  local src="$SRC_ROOT/$category/$name"
  local dest="$DEST_ROOT/$category/$name"

  if [ ! -f "$src/SKILL.md" ]; then
    echo "  ! $category/$name has no SKILL.md, skipping" >&2
    return 0
  fi

  if [ -e "$dest" ]; then
    if ! confirm "$dest"; then skipped=$((skipped + 1)); return 0; fi
    rm -rf "$dest"
  fi

  mkdir -p "$(dirname "$dest")"
  cp -R "$src" "$dest"
  echo "  + $category/$name -> $dest"
  installed=$((installed + 1))

  if [ -f "$src/.env.example" ]; then
    local keys
    keys="$(awk -F= '/^[A-Z][A-Z0-9_]*=/{printf "%s%s", sep, $1; sep=", "}' "$src/.env.example")"
    [ -n "$keys" ] && env_notes+=("$category/$name: $keys")
  fi
}

echo "Rita Bot installer"
echo "  source:      $SRC_ROOT"
echo "  destination: $DEST_ROOT"
echo

for catdir in "$SRC_ROOT"/*/; do
  cat_name="$(basename "$catdir")"
  [ -z "$CATEGORY" ] || [ "$cat_name" = "$CATEGORY" ] || continue
  for skilldir in "$catdir"*/; do
    name="$(basename "$skilldir")"
    [ -f "${skilldir}SKILL.md" ] || continue
    [ -z "$SKILL" ] || [ "$name" = "$SKILL" ] || continue
    install_one "$cat_name" "$name"
  done
done

echo
echo "installed: $installed, skipped: $skipped"

if [ ${#env_notes[@]} -gt 0 ]; then
  echo
  echo "Environment variables these skills read (copy each skill's .env.example, never commit real values):"
  for note in "${env_notes[@]}"; do
    echo "  - $note"
  done
fi

if [ "$installed" -gt 0 ]; then
  echo
  echo "Skills land in $DEST_ROOT. Hermes discovers nested skill directories, so no restart or config edit is needed."
fi
