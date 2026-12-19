# Herdr + Neovim + Git

Hurtigoppslag for det daglige arbeidet i terminalen. Dokumentet er skrevet for
oppsettet i dette dotfiles-repoet.

## Innhold

- [Taster du bør pugge](#først-tastene-du-bør-pugge)
- [Vanlig arbeidsflyt](#en-vanlig-arbeidsflyt)
- [Herdr](#herdr)
- [Neovim](#neovim)
- [LSP: navigasjon, renaming og referanser](#lsp-navigasjon-renaming-og-referanser)
- [Codex i Neovim](#codex-i-neovim)
- [Git i Neovim](#git-i-neovim)
- [Puggeøvelser](#tre-små-puggeøvelser)
- [Når du står fast](#når-du-står-fast)

## Først: tastene du bør pugge

| Tast | Betydning |
| --- | --- |
| `Ctrl+a` | Herdr-prefix. Trykk, slipp, og trykk neste tast. |
| `,` | Neovim-leader. |
| `Ctrl+a e` | Vis/skjul Neovim-sidebar via Herdr-integrasjonen. |
| `,e` | Vis/skjul Neo-tree direkte i Neovim. |
| `,ff` | Finn fil med Telescope. |
| `,gg` | Åpne LazyGit. |
| `,cc` | Vis/skjul Codex. |
| `,cs` | Send markert kode eller valgt fil til Codex. |
| `]h` / `[h` | Gå til neste/forrige Git-endringsblokk. |
| `,gp` | Forhåndsvis endringsblokken under markøren. |
| `,gs` | Stage endringsblokken. |
| `,gr` | Forkast endringsblokken. |
| `Ctrl+a q` | Koble fra Herdr uten å stoppe arbeidet. |

Når du er usikker i Neovim, trykk `,` og vent. Which-key viser tilgjengelige
bindinger. I Neo-tree kan du trykke `?` for tastaturhjelp.

## En vanlig arbeidsflyt

1. Start eller koble til Herdr:

   ```bash
   herdr --session default
   ```

2. Åpne Neovim-sidebaren med `Ctrl+a e`, eller direkte fra Neovim med `,e`.
3. Finn en fil med `,ff`, eller naviger i Neo-tree.
4. Gjør endringer og lagre med `Ctrl+s`.
5. Gå mellom endringsblokker med `]h` og `[h`.
6. Se endringen med `,gp` eller hele fil-diffen med `,gd`.
7. Stage blokken med `,gs`, eller åpne `,gg` for full Git-oversikt.
8. Commit, push, pull, branch eller stash i LazyGit.
9. Koble fra Herdr med `Ctrl+a q` når du vil la arbeidet kjøre videre.

## Herdr

Herdr bruker `Ctrl+a` som prefix. Trykk `Ctrl+a`, slipp tastene, og trykk
deretter kommandoen.

### Tabs

| Tast | Handling |
| --- | --- |
| `Ctrl+a c` | Opprett ny tab. |
| `Ctrl+a n` | Neste tab. |
| `Ctrl+a p` | Forrige tab. |
| `Ctrl+a 1`–`Ctrl+a 9` | Gå direkte til tab 1–9. |
| `Ctrl+a Shift+t` | Gi aktiv tab nytt navn. |
| `Ctrl+a x` | Lukk aktiv tab. |

Puggemønster: `c` create, `n/p` next/previous, `x` close.

### Workspaces og panes

| Tast | Handling |
| --- | --- |
| `Ctrl+a w` | Åpne workspace-/navigeringsvelger. |
| `Ctrl+a Shift+n` | Opprett workspace. |
| `Ctrl+a Shift+w` | Gi workspace nytt navn. |
| `Ctrl+a Shift+d` | Lukk workspace. |
| `Ctrl+a h` | Fokuser pane til venstre. |
| `Ctrl+a j` | Fokuser pane ned. |
| `Ctrl+a k` | Fokuser pane opp. |
| `Ctrl+a l` | Fokuser pane til høyre. |
| `Ctrl+a Tab` | Gå til neste pane. |
| `Ctrl+a v` | Split vertikalt. |
| `Ctrl+a -` | Split horisontalt. |
| `Ctrl+a r` | Resize-modus. |
| `Ctrl+a z` | Zoom inn/ut aktiv pane. |
| `Ctrl+a Shift+x` | Lukk aktiv pane. |

Puggemønster: `h/j/k/l` følger Vim-retningen for pane-navigasjon.

### Sidebar, innstillinger og session

| Tast | Handling |
| --- | --- |
| `Ctrl+a e` | Vis/skjul Neovim-sidebar via `herdr-nvim`. |
| `Ctrl+a o` | Åpne fil fra agent-output. |
| `Ctrl+a b` | Vis/skjul Herdrs egen sidebar. |
| `Ctrl+a s` | Åpne Herdr-innstillinger. |
| `Ctrl+a q` | Koble fra aktiv session. |
| `Ctrl+a Shift+r` | Last inn Herdr-konfigurasjonen på nytt. |

`Ctrl+a b` påvirker Herdrs sidebar. `Ctrl+a e` og `,e` påvirker Neovim/Neo-tree.

Nyttige kommandoer fra shell:

```bash
herdr --session default       # start/koble til standard-sessionen
herdr session list            # se sessions
herdr workspace list          # se workspaces
herdr pane list               # se panes
herdr config check            # valider config.toml
herdr server reload-config    # last inn konfigurasjonen på nytt
```

## Neovim

Neovim bruker `,` som leader. Sekvenser som `,e` betyr: trykk `,`, slipp, og
trykk `e`.

### Vinduer og buffers

| Tast | Handling |
| --- | --- |
| `Ctrl+h/j/k/l` | Flytt mellom vinduer. |
| `Ctrl+Up/Down` | Endre vindushøyde. |
| `Ctrl+Left/Right` | Endre vindusbredde. |
| `,|` | Vertikal split. |
| `,-` | Horisontal split. |
| `,wd` | Lukk aktivt vindu. |
| `Shift+h` / `Shift+l` | Forrige/neste buffer. |
| `,bd` | Lukk/fjern aktiv buffer fra vinduet. |
| `,bo` | Slett alle andre buffers. |
| `Ctrl+s` | Lagre filen. |
| `,fn` | Opprett ny, tom buffer. |
| `,qq` | Avslutt Neovim. |

`:q<Enter>` lukker aktivt vindu, mens `:q!<Enter>` lukker det og forkaster
ulagrede endringer.

Vil du lagre og lukke aktiv buffer, trykker du `Ctrl+s` og deretter `,bd`.
Alternativt kan du bruke `:wq<Enter>`, som lagrer og lukker aktivt vindu.

### Navigasjon i filen

| Tast | Handling |
| --- | --- |
| `:<nummer><Enter>` | Gå til et bestemt linjenummer, for eksempel `:42<Enter>`. |
| `<nummer>G` | Gå til et bestemt linjenummer fra normal mode, for eksempel `42G`. |
| `gg` | Gå til første linje. |
| `G` | Gå til siste linje. |

### Søke i filen

| Tast | Handling |
| --- | --- |
| `/tekst<Enter>` | Søk fremover etter vanlig tekst i filen. |
| `?tekst<Enter>` | Søk bakover etter vanlig tekst i filen. |
| `n` | Gå til neste treff. |
| `N` | Gå til forrige treff. |
| `Esc` | Fjern søkemarkeringen i dette oppsettet. |
| `*` | Søk etter ordet under markøren fremover i filen. |
| `#` | Søk etter ordet under markøren bakover i filen. |

Når du står på et importert klassenavn, for eksempel `Bar` i
`import com.example.Bar;`, bruk `*` for å finne hvor `Bar` brukes i den
åpne filen. Bruk `n` og `N` for å hoppe mellom treffene. Markøren må stå på
`Bar`, ikke på ordet `import`.

### Java-kode med LSP

Disse bindingene bruker Java Language Server når du står i en Java-fil:

| Tast | Handling |
| --- | --- |
| `gd` | Gå til definisjonen av symbolet under markøren. |
| `gi` | Gå til konkret implementasjon, for eksempel en klasse som implementerer et interface. |
| `gr` | Finn alle referanser/bruk av symbolet. Velg treff med `<CR>`. |
| `gD` | Gå til deklarasjonen. |
| `gt` | Gå til type-definisjonen, for eksempel en `type` eller `interface` i en types-fil. |
| `K` | Vis dokumentasjon og typeinformasjon under markøren. |
| `,ls` | Finn symboler i den åpne filen. |
| `,lS` | Finn symboler i hele prosjektet. |

Bruk `gr` hvis du vil finne alle referanser til symbolet i hele prosjektet.
For en TypeScript-type er `gt` vanligvis riktig tast. `gi` finner bare konkrete
implementasjoner, og en typealias har ofte ingen slik implementasjon.

Bruk `:checkhealth vim.lsp`, eller `,li`, for å kontrollere at riktig LSP-klient
er aktiv for filen. For JavaScript/TypeScript skal klienten hete `ts_ls`.

LSP-konfigurasjonen lastes ved oppstart av Neovim, før Telescope brukes. Selve
`ts_ls`-prosessen starter automatisk når du åpner den første JavaScript- eller
TypeScript-filen, slik at filen ikke skal forsvinne eller kreve et nytt søk
mens LSP-en initialiseres.

### LSP: navigasjon, renaming og referanser

Når du vil endre navnet på et symbol, bør du bruke LSP-renaming i stedet for
vanlig tekstbasert search and replace. Det fungerer for funksjoner, `const`-
verdier, variabler, typer, interfaces, klasser og importer som LSP-en kjenner.

Arbeidsflyt:

1. Plasser markøren på symbolet.
2. Trykk `,lr`.
3. Skriv det nye navnet og trykk `<Enter>`.
4. Lagre endringene med `Ctrl+s`, eller alle berørte filer med `:wa`.

| Tast | Handling |
| --- | --- |
| `,lr` | Gi nytt navn til symbolet under markøren og oppdater kjente referanser. |
| `gr` | Finn alle referanser til symbolet i prosjektet. |
| `gd` | Gå til definisjonen. |
| `gi` | Gå til en konkret implementasjon. |
| `gt` | Gå til type-definisjonen. |

`gr` uten komma er LSP-kommandoen for referanser. `,gr` med komma er derimot
Gitsigns-kommandoen for å forkaste endringsblokken, så pass på forskjellen.

LSP-renaming endrer symbolreferanser som serveren forstår, men ikke nødvendigvis
tekst i kommentarer, vanlige strenger eller dynamiske JavaScript-oppslag. Bruk
vanlig search and replace for slike tilfeller. Hvis `,lr` ikke gjør noe, sjekk
at LSP-en er aktiv med `,li`; i JavaScript/TypeScript skal klienten hete `ts_ls`.

### Finne filer

| Tast | Handling |
| --- | --- |
| `,ff` | Finn filer i prosjektet. |
| `,fg` | Søk etter tekst i prosjektet. |
| `,fb` | Finn blant åpne buffers. |
| `,fr` | Finn nylig åpne filer. |
| `,fs` | Søk etter ordet under markøren. |
| `,fG` | Vis endrede, staged og nye filer med Telescope. |
| `,fd` | Finn diagnostikk. |
| `,fh` | Søk i Neovim-hjelp. |

### Telescope: se endrede filer

Trykk `,fG`, eller kjør `:Telescope git_status`, for å åpne en fuzzy-finder
med filer som har Git-endringer i det aktive prosjektet. Telescope viser diffen
for valgt fil i preview-panelet.

| Tast | Handling |
| --- | --- |
| `<CR>` | Åpne valgt fil. |
| `<Tab>` | Stage eller unstage valgt fil. |

### Neo-tree: navigere og administrere filer

Trykk `,e` for å åpne eller vise/skjule filtreet. Hvis treet allerede er åpent,
men du står i filen, trykk `Ctrl+h` for å flytte fokus til venstre vindu.
`Ctrl+w h` er standardalternativet for det samme. Trykk `Ctrl+l` for å gå
tilbake til filvinduet.

| Tast | Handling |
| --- | --- |
| `,e` | Vis/skjul filtreet. |
| `,E` | Vis aktuell fil i filtreet. |
| `j` / `k` | Flytt ned/opp i treet. |
| `<CR>` | Åpne fil eller utvid mappe. |
| `C` | Lukk mappen under markøren. |
| `z` | Lukk alle åpne mapper. |
| `<BS>` | Gå ett mappenivå opp. |
| `a` | Opprett fil. Skriv `/` på slutten for mappe. |
| `A` | Opprett ny mappe. |
| `r` | Gi fil eller mappe nytt navn. |
| `d` | Slett valgt fil eller mappe. |
| `c` | Kopier valgt fil eller mappe. |
| `m` | Flytt valgt fil eller mappe. |
| `y` / `x` / `p` | Marker for kopiering/flytting, lim inn. |
| `R` | Oppdater treet. |
| `H` | Vis/skjul skjulte eller filtrerte elementer. |
| `f` | Filtrer treet etter tekst. |
| `Ctrl+x` | Fjern aktivt filter. |
| `q` | Lukk Neo-tree. |
| `?` | Vis Neo-tree-hjelp. |

For å minimere mapper bruker du `C` på mappen under markøren, eller `z` for å
lukke alle åpne mapper.

I dette oppsettet er `<Space>` med vilje deaktivert som Neo-tree-kommando.
Bruk `<CR>` for å åpne filer og utvide mapper.

### Markere tekst

| Tast | Handling |
| --- | --- |
| `v` | Marker tegn/tekst. |
| `V` | Marker hele linjer. |
| `Ctrl+v` | Marker et rektangulært område eller en kolonne. |
| `y` | Kopier markeringen. |
| `d` | Slett markeringen. |
| `c` | Endre markeringen. |
| `Esc` | Avslutt markeringen. |

### Redigering

| Tast | Handling |
| --- | --- |
| `gc` + bevegelse | Kommenter/avkommenter et område. |
| `gcc` | Kommenter/avkommenter linjen. |
| `ys` + bevegelse + tegn | Legg til omsluttende tegn. |
| `cs` + gammelt + nytt | Bytt omsluttende tegn. |
| `ds` + tegn | Fjern omsluttende tegn. |
| `Alt+j` / `Alt+k` | Flytt linje eller markering ned/opp. |
| `>` / `<` i visual mode | Indenter/avindenter markeringen. |

## Codex i Neovim

Codex kjører i en Herdr-pane og er koblet til riktig Neovim-prosess. Claude er
ikke aktivert i dette oppsettet.

| Tast | Handling |
| --- | --- |
| `,cc` | Vis/skjul Codex. |
| `,cF` | Fokuser Codex-panelet. |
| `,cm` | Maksimer eller gjenopprett Codex-visningen. |
| `,cs` i visual mode | Send markert kode til Codex. |
| `,cs` i Neo-tree/Oil | Legg valgt fil til Codex-konteksten. |
| `,cD` | Send diagnostikk fra aktiv buffer til Codex. |

Nyttige kommandoer:

```text
:CodexStatus                 # vis status for Codex-integrasjonen
:CodexStart / :CodexStop     # start/stopp Neovim-integrasjonen
:checkhealth herdr-agents    # sjekk krav og tilkobling
```

En praktisk arbeidsflyt er å markere kode, trykke `,cs`, og skrive oppgaven i
Codex-panelet. Når Codex foreslår endringer, kan diffen gjennomgås og
aksepteres eller avvises i Neovim.

## Git i Neovim

### Se endringer med Gitsigns

Gitsigns viser endringer som markører i venstremargen og lager bindinger per
buffer.

| Tast | Handling |
| --- | --- |
| `]h` / `[h` | Neste/forrige endringsblokk. |
| `,gp` | Forhåndsvis endringsblokken. |
| `,gd` | Vis diff for aktuell fil. |
| `,gD` | Vis diff mot forrige commit. |
| `,gb` | Vis full blame for aktuell linje. |
| `,gtb` | Slå linje-blame av/på. |
| `,gtd` | Vis/skjul slettede linjer. |
| `,gs` | Stage endringsblokken under markøren. |
| `,gr` | Forkast endringsblokken under markøren. |
| `,gS` | Stage hele filen. |
| `,gu` | Angre staging av endringsblokken. |
| `,gR` | Forkast alle endringer i aktuell fil. |

Vær ekstra oppmerksom på `,gr` og `,gR`: de forkaster endringer og kan ikke
angres gjennom Git etter at innholdet er borte.

### LazyGit: vanligste Git-operasjoner

| Tast | Handling |
| --- | --- |
| `,gg` | Åpne LazyGit i Neovim. |
| `:LazyGitCurrentFile` | Åpne LazyGit filtrert på aktuell fil. |

LazyGit gir en visuell oversikt over status og diff. Der kan du vanligvis:

- stage/unstage filer og enkeltendringer
- skrive commit-meldinger og opprette commits
- hente, pushe og pulle
- bytte, opprette og slette brancher
- se commit-historikk og diff mellom commits
- stash'e og hente frem arbeid
- løse merge-konflikter

Trykk `?` inne i LazyGit for å se tastene for paneet du står i. Dette er den
enkleste inngangen når du skal gjøre mer enn én enkelt hunk-operasjon.

### Git fra shell når det er raskest

```bash
git status
git diff
git diff --staged
git log --oneline --decorate --graph -20
git switch <branch>
git pull
git push
```

## Tre små puggeøvelser

### 1. Finn og åpne en fil

`Ctrl+a e` → `j/k` → `<CR>` → `Ctrl+s`

### 2. Undersøk én endring

`]h` → `,gp` → `,gs`

### 3. Gjør en hel Git-runde

`,gg` → se diff → stage → commit → push → `q`

## Når du står fast

| Situasjon | Løsning |
| --- | --- |
| Herdr reagerer ikke som forventet | Sjekk `herdr config check`, og reload med `Ctrl+a Shift+r`. |
| Filtreet er borte | Trykk `,e`, eller `Ctrl+a e` fra Herdr. |
| Filtreet viser for få filer | Fjern filteret med `Ctrl+x`, eller skjulte filer med `H`. |
| Du vet ikke hvilken Neovim-tast som finnes | Trykk `,` og vent på which-key. |
| Du vet ikke hvilken Neo-tree-tast som finnes | Fokuser Neo-tree og trykk `?`. |
| Du vet ikke hvilken LazyGit-tast som finnes | Trykk `?` inne i LazyGit. |

Se også:

- [Herdr-dokumentasjon](herdr.md)
- [Neovim-dokumentasjon](stow/nvim/.config/nvim/README.md)
- [Herdr-konfigurasjon](stow/herdr/.config/herdr/config.toml)
- [Neovim Git-konfigurasjon](stow/nvim/.config/nvim/lua/plugins/git.lua)
