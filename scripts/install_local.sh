#!/usr/bin/env bash
# A Brainstem that can think with a model on this computer.
#
#   curl -fsSL https://raw.githubusercontent.com/kody-w/RAR/main/scripts/install_local.sh | bash
#
# This published address hands over to install.sh, which says what stays on this computer and what does not.
set -euo pipefail
curl -fsSL https://raw.githubusercontent.com/kody-w/RAR/main/scripts/install.sh | bash -s -- --own-model "$@"
