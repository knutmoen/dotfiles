# macOS dotfiles

macOS dotfiles with a **single-command bootstrap**, **modular shell setup**, and a
**custom Git workflow (`g`)** optimized for daily use.

Se [snarveier og instrukser (PDF)](docs/snarveier.pdf) for Mac, Ghostty, Herdr,
Neovim, shell, Git, Docker og det beholdte tmux-oppsettet. Håndboken bygges fra
[tekstgrunnlaget](docs/snarveier.md) og konfigurasjonsregistrene med
`python3 scripts/generate-shortcuts-pdf.py` (krever ReportLab).

---

## Goals

- **One-command bootstrap**  
  New machine → `./bootstrap.sh`

- **Repo can live anywhere**  
  No assumption that dotfiles live in `$HOME`

- **No secrets committed**  
  Local-only Git identity files are ignored

- **Deterministic & idempotent**  
  Safe to run bootstrap multiple times

---

## Requirements

- macOS
- Homebrew (installed automatically by bootstrap)
- Xcode Command Line Tools (recommended, but optional)

If needed, CLT can be installed manually with:

```bash
xcode-select --install
```

---

## Installation

```bash
git clone git@github.com:knselo/dotfiles.git
cd dotfiles
./bootstrap.sh
```

---

## Bootstrap with Xcode (explicit opt-in)

By default, **Xcode is NOT configured** when running `bootstrap.sh`.

Xcode installation and configuration can take a long time and is therefore
**explicitly opt-in**.

### Run bootstrap *with* Xcode configuration

To run bootstrap **including Xcode installation / configuration**, execute:

```bash
INSTALL_XCODE=true ./bootstrap.sh
```

This will:
- select the correct Xcode (`xcode-select` / `xcodes`)
- accept the Xcode license automatically
- log all detailed output to `bootstrap.log`

> ⚠️ **Important:**  
> Xcode configuration can take several minutes, especially after a fresh
> install or upgrade.  
> The script will clearly indicate in the console when this step is running.

### Run bootstrap *without* Xcode (default)

```bash
./bootstrap.sh
```

This will:
- install Homebrew and packages
- link dotfiles via GNU Stow
- **skip all Xcode-related steps**

---

### Logging

- All detailed output is written to:
  ```
  bootstrap.log
  ```
- The console shows only high-level progress and long-running steps

This keeps bootstrap:
- quiet and predictable during normal runs
- easy to debug when something fails

---

## Migration / Adopt (important)

This repository uses **GNU Stow** to manage dotfiles.

If configuration files already exist in `$HOME`, bootstrap may fail during
stowing. This is **expected on first run**.

Existing configs must be **explicitly adopted** into the repository using
one-time migration scripts.

See:
- `MIGRATION.md` for the migration model
- `migrate/adopt-<package>.sh` for concrete adopt scripts

Bootstrap will **fail loudly** if migration is required.

---

## Repository Structure

```
dotfiles/
├── Brewfile
├── bootstrap.sh
├── install/
│   ├── homebrew.sh
│   ├── zsh.sh
│   ├── oh-my-zsh.sh
│   ├── powerlevel10k.sh
│   ├── fonts.sh
│   └── stow.sh
├── stow/
│   ├── zsh/
│   └── hammerspoon/
│       └── .hammerspoon/
│           ├── init.lua
│           └── apps.json
```

---

## GNU Stow model

- The repository **does NOT live in `$HOME`**
- All dotfiles are symlinked using **GNU Stow**
- All stow operations use:

```bash
stow --target="$HOME" <package>
```

Migration (`stow --adopt`) is **never automated**.

---

## Shell setup

- Shell: **zsh (Homebrew)**
- Framework: **Oh My Zsh**
- Prompt: **Powerlevel10k**
- Plugins installed via Homebrew:
  - `zsh-autosuggestions`
  - `zsh-syntax-highlighting`

### Machine-local environment variables

Secrets used by shell tools are loaded from `~/.config/dotfiles/.env`. The file
is intentionally outside the repository and must not be committed:

```bash
mkdir -p ~/.config/dotfiles
cp .env.example ~/.config/dotfiles/.env
chmod 600 ~/.config/dotfiles/.env
$EDITOR ~/.config/dotfiles/.env
exec zsh
```

Set `ZSH_ENV_FILE` before starting zsh if a different location is preferred.

### Azure DevOps pull requests

Install Azure CLI and its `azure-devops` extension, and sign in with `az login`.
Run these commands from a Git repository whose `origin` points to Azure Repos.
The current branch must be pushed before creating a pull request:

```bash
pr-create --title "Beskrivelse av endringen"
```

To create a draft pull request, for example against `develop`, use:

```bash
pr-create --title "Beskrivelse" --target-branch develop --draft true
```

A draft indicates that the pull request is still in progress. When it is ready
for review, open it in Azure DevOps and select **Publish**, or run:

```bash
az repos pr update --id <PR-ID> --organization <ORGANISASJONS-URL> --draft false
```

Replace `<PR-ID>` with the pull request number. Without `--draft true`, the
pull request is created ready for review.

To close the active pull request for the current branch:

```bash
pr-abandon
```

This closes the pull request only when exactly one active pull request exists
for the branch. Reload the shell configuration with `zshsource` or start a new
shell to make the aliases available.

### Azure DevOps build status

From an Azure Repos checkout, use `build-status` to show up to ten recent
builds for the current branch, or supply a branch name:

```bash
build-status
build-status feature/NGFF-9873-example
```

The command uses the organization, project and repository from `origin`, and
requires Azure CLI, the `azure-devops` extension and an authenticated account.
It shows builds for the branch itself; pull request validation builds may use a
separate merge ref and are not included. Reload the shell with `zshsource` or
start a new shell after installing the alias.

---

## Runtime management (Java, Node, …)

Language runtimes are managed using a **declarative + explicit** model.

### Core principles

- **Brewfile is the source of truth for long-lived runtimes**
- **Homebrew installs and uninstalls runtimes**
- **Shell modules select the active runtime**
- **No version managers** (`nvm`, `jenv`, `asdf`, etc.)
- **No hidden state**
- **All switching is shell-local**

If a runtime version becomes part of daily use, it **belongs in `Brewfile`**.  
Ad-hoc `brew install` for temporary installs.

---

## Application switching (Hammerspoon)

Fast application switching is implemented using **Hammerspoon**, configured in a
**data-driven and deterministic** way.

## Terminal (Ghostty)

Ghostty is installed from `Brewfile`. Bootstrap links
[`config.ghostty`](<stow/ghostty/Library/Application Support/com.mitchellh.ghostty/config.ghostty>)
to `~/Library/Application Support/com.mitchellh.ghostty/config.ghostty`.
The repository contains a copy of the existing macOS configuration, including
its key bindings, colors, and 16-point font size. Edit this file in the repository
to change the global configuration.
Reload Ghostty's configuration with `Cmd+Shift+,`.

To apply only this terminal setup on an existing machine:

```bash
brew install --cask ghostty

# Once, before the first Stow run, back up the existing regular config file.
ghostty_config="$HOME/Library/Application Support/com.mitchellh.ghostty/config.ghostty"
if [[ -f "$ghostty_config" && ! -L "$ghostty_config" ]]; then
  mv -n "$ghostty_config" "$ghostty_config.pre-dotfiles"
fi

(cd stow && stow --target="$HOME" ghostty)
```

Reload Hammerspoon with `Hyper+R`. `Hyper+T` focuses or launches Ghostty and
starts Herdr in its focused terminal. Allow Hammerspoon to control Ghostty
under macOS System Settings → Privacy & Security → Automation when prompted.
You can also launch Ghostty normally and run `herdr` yourself.

---

## Troubleshooting

```bash
git config --show-origin --list
stow -nv zsh
stow -nv hammerspoon
which _g
exec zsh
```

---

## Herdr

Herdr is the active terminal multiplexer and is installed from the
`Brewfile`. Start or attach from a project directory with:

```bash
herdr
```

The zsh helpers `h`, `hd`, `t`, `tc`, and `td` provide the corresponding shortcuts.
The Herdr configuration is managed from
[`stow/herdr/.config/herdr/config.toml`](stow/herdr/.config/herdr/config.toml).
Bootstrap installs the `herdr-nvim` plugin referenced by that configuration;
its downloaded runtime files stay under `~/.config/herdr/plugins`.
Se [herdr.md](herdr.md) for en samlet oversikt over hurtigtaster, sessions,
workspaces, tabs, panes og CLI-kommandoer.
Se også [herdr-nvim-git.md](herdr-nvim-git.md) for et kort oppslag over
hurtigtaster i Herdr, Neovim, Neo-tree og Git.

Herdr uses `Ctrl+a` as its prefix. Useful tab shortcuts are:

- `Ctrl+a c` — create a tab
- `Ctrl+a n` / `Ctrl+a p` — next/previous tab
- `Ctrl+a 1` through `Ctrl+a 9` — jump directly to a tab by number
- `Ctrl+a x` — close the current tab
- `Ctrl+a q` — detach; reattach by running `herdr` again

The previous tmux configuration is intentionally retained in
[`tmux.md`](tmux.md) and `stow/tmux/`, but bootstrap does not stow it, tmux is
not sourced by zsh, and `install/herdr.sh` removes the tmux Homebrew formula.

Machine-specific Git settings can be placed in `stow/git/.gitconfig-local`, and work aliases in `stow/zsh/.zsh/aliases/work.local`. Both files are ignored by Git. Set `dotfiles.projectMap.<repository>` in the local Git configuration when a release branch uses a different project name.
