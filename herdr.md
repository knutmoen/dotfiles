# Herdr

Herdr er terminal-multiplexeren i dette dotfiles-oppsettet. Den lar deg ha
vedvarende sessions med workspaces, tabs og delte panes. Du kan lukke terminalen
eller koble fra uten at arbeidet i sessionen stopper.

Konfigurasjonen ligger i
[`stow/herdr/.config/herdr/config.toml`](stow/herdr/.config/herdr/config.toml)
og installeres med GNU Stow.

Bootstrap installerer også `ChmaraX/herdr-nvim`, som leverer Neovim-sidebaren
og filvelgeren som bindes i `config.toml`. Pluginfiler og installert runtime-data
ligger lokalt under `~/.config/herdr/plugins`; de skal ikke stowes eller committes.

> Kommandoene nedenfor er basert på Herdr-versjonen som er installert lokalt.
> Kjør `herdr --help` eller `herdr <gruppe> --help` hvis en nyere versjon har
> endret syntaksen.

## Starte og koble til

```bash
herdr                         # start eller koble til standard-sessionen
herdr --session default       # start eller koble til en navngitt session
herdr --session prosjekt      # start eller koble til prosjekt-sessionen
h                             # zsh-helper for herdr
hd                            # åpne Herdr-sessionen default
t [sesjonsnavn]               # koble til default eller valgt session
tc                            # koble til commands-sessionen
td                            # koble til dev-sessionen
herdrstatus                   # list sessions
```

`h` sender argumentene videre til Herdr. `t`, `tc` og `td` er snarveier fra
dotfiles-oppsettet. Vanlige sheller starter ikke Herdr automatisk.

## Tastatursnarveier

Alle snarveiene under begynner med prefixet `Ctrl+a`. Trykk først `Ctrl+a`,
slipp tastene, og trykk deretter den oppgitte tasten.

### Tabs

| Snarvei | Handling |
| --- | --- |
| `Ctrl+a c` | Opprett tab |
| `Ctrl+a Shift+t` | Gi tab nytt navn |
| `Ctrl+a n` | Gå til neste tab |
| `Ctrl+a p` | Gå til forrige tab |
| `Ctrl+a 1`–`Ctrl+a 9` | Gå direkte til tab nummer 1–9 |
| `Ctrl+a x` | Lukk aktiv tab |

### Workspaces og panes

| Snarvei | Handling |
| --- | --- |
| `Ctrl+a w` | Åpne workspace-/navigeringsvelger |
| `Ctrl+a Shift+n` | Opprett workspace |
| `Ctrl+a Shift+w` | Gi workspace nytt navn |
| `Ctrl+a Shift+d` | Lukk workspace |
| `Ctrl+a v` | Split pane mot høyre |
| `Ctrl+a -` | Split pane nedover |
| `Ctrl+a h/j/k/l` | Flytt fokus venstre/ned/opp/høyre |
| `Ctrl+a Tab` | Gå til neste pane |
| `Ctrl+a z` | Zoom inn/ut aktiv pane |
| `Ctrl+a r` | Gå inn i resize-modus |
| `Ctrl+a b` | Vis/skjul sidebar |
| `Ctrl+a Shift+x` | Lukk aktiv pane |

### Session og annet

| Snarvei | Handling |
| --- | --- |
| `Ctrl+a q` | Koble fra uten å stoppe sessionen |
| `Ctrl+a Shift+r` | Last inn `config.toml` på nytt |
| `Ctrl+a s` | Åpne Herdr-innstillinger |

## Sessions

En session er den vedvarende Herdr-instansen du kobler til. Bruk sessions når
du vil holde ulike arbeidskontekster adskilt, for eksempel `default`,
`commands` og `dev`.

```bash
herdr session list             # se sessions og status
herdr session attach default   # koble til en eksisterende session
herdr session stop default     # stopp sessionen
herdr session delete default   # slett en stoppet session
```

`delete` kan bare brukes på en stoppet session. Koble fra med `Ctrl+a q` når du
vil forlate en session og la prosessene fortsette å kjøre. Bruk `stop` når
sessionen og prosessene i den faktisk skal avsluttes.

## Lagre et fast standardoppsett

Herdr har ikke behov for en egen layoutfil for det vanligste tilfellet. Lag
oppsettet én gang i en navngitt session, og koble fra med `Ctrl+a q`:

```bash
herdr --session default
# opprett/gi navn til workspace, tabs og panes slik du vil ha dem
# koble fra med Ctrl+a q
```

Neste gang kobler du til samme session:

```bash
herdr --session default
```

Herdr lagrer formen på sessionen og kan gjenopprette workspaces, tabs, panes,
arbeidskataloger, layout og fokus etter en server- eller maskinrestart. Ved en
full restart fortsetter ikke de gamle shellene, serverne eller testprosessene;
pane-ene kommer tilbake som nye sheller i de lagrede katalogene.

Det finnes ikke en egen `load layout`-/workspace-template-kommando i dagens
CLI. For flere gjenbrukbare prosjektoppsett kan vi i stedet lage en zsh-helper
eller et script som bruker `workspace create`, `tab create` og `pane split`.
Da kan du for eksempel kjøre `herdr_project ngf` for å opprette et bestemt
sett med tabs, kataloger og eventuelle startkommandoer.

## Workspaces

Et workspace er et arbeidsområde i Herdr, normalt knyttet til et prosjekt. Det
kan inneholde flere tabs og panes. ID-en får du fra `workspace list`; bruk
ikke tabellposisjonen som ID.

```bash
herdr workspace list
herdr workspace create --cwd "$PWD" --label api --focus
herdr workspace get <workspace_id>
herdr workspace focus <workspace_id>
herdr workspace rename <workspace_id> api
herdr workspace close <workspace_id>
```

`workspace close` lukker workspace-et. Vær sikker på at du bruker riktig ID
før du lukker et workspace du ikke nettopp opprettet.

## Tabs fra kommandolinjen

Tastatursnarveiene er raskest i daglig bruk. CLI-kommandoene er nyttige for
skript, inspeksjon og når du allerede kjenner tab-ID-en.

```bash
herdr tab list
herdr tab list --workspace <workspace_id>
herdr tab create --workspace <workspace_id> --cwd "$PWD" --label tester --focus
herdr tab get <tab_id>
herdr tab focus <tab_id>
herdr tab rename <tab_id> tester
herdr tab close <tab_id>
```

Når du oppretter tab eller workspace med CLI, kan du også bruke `--env
KEY=VALUE`, `--focus` eller `--no-focus`.

## Panes

En pane er en terminalflate inne i en tab. Disse kommandoene er mest nyttige
når du vil inspisere eller styre en pane fra et script eller en annen terminal:

```bash
herdr pane list --workspace <workspace_id>
herdr pane current --current
herdr pane layout --current
herdr pane read <pane_id> --source recent-unwrapped --lines 120
herdr pane rename <pane_id> server

herdr pane split --pane <pane_id> --direction right --cwd "$PWD" --no-focus
herdr pane resize --current --direction right --amount 5
herdr pane zoom --current --toggle
herdr pane close <pane_id>
```

For å kjøre og følge en kommando i en annen pane:

```bash
herdr pane run <pane_id> "npm test"
herdr pane wait-output <pane_id> --match "passed" --timeout 120000
herdr pane read <pane_id> --source recent-unwrapped --lines 120
```

`recent-unwrapped` er normalt enklest å lese for logger fordi myke linjebryt-
ninger fjernes. `visible` viser bare det som er synlig i terminalen.

## Git worktrees

Herdr kan åpne et Git worktree som et eget workspace. Dette er praktisk når
du vil jobbe på en feature uten å bytte branch i hovedcheckouten.

```bash
herdr worktree list --cwd "$PWD"
herdr worktree create --cwd "$PWD" --branch feature/navn --base main --label feature
herdr worktree open --path /sti/til/worktree --label feature
herdr worktree remove --workspace <workspace_id>
```

`worktree remove` fjerner checkouten. Bruk `--force` bare når du bevisst vil
fjerne et worktree som ellers ikke kan fjernes.

## Agent-integrasjoner

Herdr kan oppdage og styre støttede coding agents som kjører i panes. Dette er
valgfritt; vanlige shells og programmer bruker fortsatt pane-kommandoene.

```bash
herdr agent list
herdr agent get <agent_navn>
herdr agent read <agent_navn> --source recent-unwrapped --lines 120
herdr agent prompt <agent_navn> "Kjør testene" --wait --timeout 120000
herdr agent wait <agent_navn> --until idle --timeout 120000
herdr agent focus <agent_navn>
herdr integration status
```

Hvis du starter en agent manuelt i en eksisterende shell-pane:

```bash
herdr agent start reviewer --kind codex --pane <pane_id>
```

`agent start` krever at pane-en står ved et interaktivt shell-prompt. Se
`herdr agent --help` for hvilke agent-typer den installerte versjonen støtter.

## Fjernstyring og vedlikehold

```bash
herdr --remote <ssh-target> --session <sesjonsnavn>
herdr machine list
herdr status
herdr status server
herdr status client
herdr api snapshot
herdr config check
herdr server reload-config
herdr completion zsh
herdr update
herdr channel show
```

`herdr api snapshot` er nyttig for feilsøking fordi den viser live-strukturen
med workspace-, tab- og pane-ID-er. `herdr config check` validerer den lokale
konfigurasjonen før du reloader den.

## Konfigurasjonsfil

Etter endringer i
[`stow/herdr/.config/herdr/config.toml`](stow/herdr/.config/herdr/config.toml):

```bash
herdr config check
herdr server reload-config
```

Eller bruk `Ctrl+a Shift+r` fra Herdr. Ved konflikt med en eksisterende lokal
konfigurasjonsfil må den tas vare på før Stow kan opprette symlinken:

```bash
stow --target="$HOME" herdr
```
