# -----------------------------------------------------------------------------
# g command registry (authoritative)
#
# This file is the single source of truth for:
# - available top-level g commands
# - how they are dispatched
#
# Consumers:
# - g() dispatcher
# - completion (_g)
# - g doctor

# NOTE:
# Only commands listed in G_COMMAND_DISPATCH are considered
# part of the public g command contract.
#
# Helper and maintenance commands (e.g. g_doctor) are intentionally
# NOT part of this contract.
# -----------------------------------------------------------------------------

# Associative array: command -> function
typeset -gA G_COMMAND_DISPATCH=(
  # High-level workflows
  sync     g_sync
  reset-origin g_reset_origin
  cleanup  g_cleanup
  fixup    g_fixup
  wip      g_wip
  sq       g_sq
  acs      g_acs
  review   g_review
  bfr      bugfix-fra-feature
  tag      g_tag
  doctor   g_doctor

  # Shorthand git helpers (was case-based)
  st   g_st
  co   g_co
  cb   g_cb
  cd   g_cd
  cdp  g_cdp
  cpr  g_cpr
  cp   g_cp
  sp   g_sp
  sl   g_sl
  ss   g_ss
  sa   g_sa
  sv   g_sv
  sd   g_sd
  sc   g_sc
  sps  g_sps
  br   g_br
  bc   g_bc
  b    g_b
  bfl  g_bfl
  bfd  g_bfd
  bfdall g_bfdall
  bd   g_bd
  bD   g_bD
  aa   g_aa
  lg   g_lg
  lo   g_lo
  df   g_df
  dc   g_dc
  p    g_p
  pf   g_pf
  pr   g_pr
  pl   g_pl
  plr  g_plr
  f    g_f
  rb   g_rb
  rbd  g_rbd
  rbi  g_rbi
  rbc  g_rbc
  rba  g_rba
  rbr  g_rbr
  rh   g_rh
  ci   g_ci
  ca   g_ca
  cae  g_cae
  c    g_c
  - g_minus
  sw g_switch
  fb g_fb
  fbd g_fbd
  rwc g_rwc
)

# Ordered list of commands (derived, but explicit for readability)
typeset -ga G_COMMANDS=(
  # High-level workflows
  sync
  reset-origin
  cleanup
  fixup
  wip
  sq
  acs
  review
  bfr
  tag
  doctor

  # Shorthand git helpers
  st
  co
  cb
  cd
  cdp
  cpr
  cp
  sp
  sl
  ss
  sa
  sv
  sd
  sc
  sps
  br
  bc
  b
  bfl
  bfd
  bfdall
  bd
  bD
  aa
  lg
  lo
  df
  dc
  p
  pf
  pr
  pl
  plr
  f
  rb
  rbd
  rbi
  rbc
  rba
  rbr
  rh
  ci
  ca
  cae
  c
  -
  sw
  fb
  fbd
)

# Short descriptions (used by g help)
typeset -gA G_COMMAND_HELP=(
  sync    "Fetch + rebase onto default (or pull if on default)."
  reset-origin "Fetch origin, checkout <branch>, and hard-reset to origin/<branch>."
  cleanup "Prune merged/gone branches relative to default (prompts)."
  fixup   "Create fixup commit and autosquash; --all stages all changes first (--no-rebase skips autosquash)."
  wip     "Create WIP commit (use --squash to amend last commit)."
  sq      "Squash last N commits (default 2); supports --interactive."
  acs     "Stage all, create a temporary commit, and squash into the previous commit."
  review  "Show log/stat/diff vs default (modes: all|log|stat|diff)."
  bfr     "Create bugfix branch from release/<project>-<version>, optional cherry-pick."
  tag     "Create and push annotated tag v<version> with message."
  doctor  "Validate g registry and implementations."

  st   "git status -sb"
  co   "git checkout <branch>"
  cb   "git checkout -b <branch>"
  cd   "git checkout develop"
  cdp  "git checkout develop && git pull"
  cpr  "git checkout - (previous branch)"
  cp   "git cherry-pick <commit>"
  sp   "git stash pop [<stash>]"
  sl   "git stash list"
  ss   "git stash show [<stash>]"
  sa   "git stash apply [<stash>]"
  sv   "git stash save [<msg>]"
  sd   "git stash drop [<stash>]"
  sc   "git stash clear"
  sps  "git stash push [<paths>]"
  br   "git branch"
  bc   "git branch --show-current"
  b    "git branch"
  bfl  "List matching local/remote branches with scope and merge status."
  bfd  "Force-delete all matching local branches without confirmation; requires text."
  bfdall "Confirm and force-delete local branches containing feature or bugfix."
  bd   "git branch -d <branch>"
  bD   "git branch -D <branch>"
  aa   "git add --all"
  lg   "git log --oneline --graph --decorate"
  lo   "git log --oneline"
  df   "git diff"
  dc   "git diff --cached"
  p    "git push"
  pf   "git push --force-with-lease"
  pr   "git push origin HEAD --force"
  pl   "git pull"
  plr  "git pull --rebase"
  f    "git fetch"
  rb   "git rebase"
  rbd  "git rebase develop"
  rbi  "git rebase -i"
  rbc  "git rebase --continue"
  rba  "git rebase --abort"
  rbr  "git rebase -i --root"
  rh   "git reset --hard <ref>"
  ci   "git commit"
  ca   "git commit --amend"
  cae  "git commit --amend --no-edit"
  c    "git commit -m \"...\" (or open editor if no msg)"
  - "git switch - (previous branch)"
  sw "git switch <branch>"
  fb "Interactively switch git branches using fzf"
  fbd "Select a local branch using fzf, then confirm force-deletion."
)
