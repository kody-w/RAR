#!/usr/bin/env bash
# RAR has no installer of its own. This published address hands over to the Brainstem's own installer.
#
#   curl -fsSL https://raw.githubusercontent.com/kody-w/RAR/main/scripts/install.sh | bash
#
# Until 26 December 2026 this file put a different program into ~/.brainstem/src and could not start it.
# What that left behind would block the real install, so it is set aside first. Nothing is deleted.
set -euo pipefail

ENGINE="https://kody-w.github.io/rapp-installer/install.sh"
WITH_PARTS="https://kody-w.github.io/grail-layers/install.sh"   # runs ENGINE itself, then adds RAR's extra parts

set_aside_the_old_try() {
  local src="$HOME/.brainstem/src" kept rc line
  if [ -d "$src/.git" ] && [ ! -e "$src/rapp_brainstem" ] \
     && grep -qi 'kody-w/CommunityRAPP' "$src/.git/config" 2>/dev/null; then
    kept="$HOME/.brainstem/src.before-$(date +%Y%m%d-%H%M%S)"
    mv "$src" "$kept"
    echo "An earlier install line from RAR left another program here. It now lies in $kept"
  fi
  # The same earlier line made the word "brainstem" start that program. Take back exactly that one line.
  line="alias brainstem='cd $src && python3 run.py'"
  for rc in "$HOME/.zshrc" "$HOME/.bashrc"; do
    if [ -f "$rc" ] && grep -qxF "$line" "$rc"; then
      cp -p "$rc" "$rc.before-brainstem"
      { grep -vxF "$line" "$rc.before-brainstem" || true; } > "$rc"
      echo "Took its old 'brainstem' shortcut out of $rc (the file as it was: $rc.before-brainstem)"
    fi
  done
}

main() {
  set_aside_the_old_try
  if [ "${1:-}" = "--own-model" ]; then
    shift
    echo "This sets up the Brainstem with the part that finds models on this computer."
    echo "You sign in to GitHub once: the engine asks for it before any model answers."
    echo "Until you pick your own model, GitHub's AI answers. Afterwards your messages stay here."
    echo
    curl -fsSL "$WITH_PARTS" | bash -s -- "$@"
    echo
    echo "Now your own model:"
    echo "  1. Get Ollama from https://ollama.com/download"
    echo "  2. ollama pull llama3.2"
    echo "  3. Open http://localhost:7071 and pick 'llama3.2:latest (local, Ollama)' in the list at the top."
    return
  fi
  curl -fsSL "$ENGINE" | bash -s -- "$@"
}

main "$@"
