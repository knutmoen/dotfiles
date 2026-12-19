#!/usr/bin/env bash
set -euo pipefail

# -----------------------------------------------------------------------------
# Set up Herdr and remove the disabled tmux formula
# -----------------------------------------------------------------------------

echo "🐑 Setting up Herdr..."

if ! command -v brew >/dev/null 2>&1; then
  echo "❌ Homebrew is required but not installed"
  exit 1
fi

if brew list --formula herdr >/dev/null 2>&1; then
  echo "✅ Herdr already installed"
else
  echo "📦 Installing Herdr..."
  brew install herdr
fi

if brew list --formula tmux >/dev/null 2>&1; then
  echo "🧹 Removing disabled tmux formula..."
  brew uninstall tmux
else
  echo "✅ tmux is not installed"
fi

if ! command -v herdr >/dev/null 2>&1; then
  echo "❌ herdr command not found after installation"
  exit 1
fi

echo "🐑 Herdr version:"
herdr --version

# The checked-in config binds actions from herdr-nvim. Keep the plugin install
# reproducible without putting downloaded binaries or plugin state in the
# dotfiles repository.
if herdr plugin list --json 2>/dev/null | grep -q '"plugin_id": "chmarax.herdr-nvim"'; then
  echo "✅ herdr-nvim plugin already installed"
else
  echo "📦 Installing herdr-nvim plugin..."
  herdr plugin install ChmaraX/herdr-nvim
fi
