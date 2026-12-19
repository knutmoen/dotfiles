# -----------------------------------------------------------------------------
# Herdr helpers
# -----------------------------------------------------------------------------

# Herdr is opt-in: opening a normal shell must not start or attach to a
# session. Run `h` or one of the named-session helpers explicitly.
: "${HERDR_DEFAULT_SESSION:=default}"

# Explicit shortcut for the preferred default session.
alias hd='herdr --session default'

herdr_available() {
  command -v herdr >/dev/null 2>&1
}

herdr_require() {
  if ! herdr_available; then
    echo "Herdr er ikke installert. Kjor ./bootstrap.sh fra dotfiles-repoet."
    return 127
  fi
}

h() {
  herdr_require || return
  command herdr "$@"
}

t() {
  herdr_require || return

  if (( $# > 1 )); then
    echo "Bruk: t [sesjonsnavn]"
    return 2
  fi

  command herdr --session "${1:-$HERDR_DEFAULT_SESSION}"
}

tc() {
  t commands
}

td() {
  t dev
}

herdrstatus() {
  herdr_require || return
  command herdr session list
}
