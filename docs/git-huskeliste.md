# Git-huskeliste

Kommandoene i dotfiles • 5. november 2026

Denne guiden beskriver g-kommandoene i denne arbeidskopien. Kjør dem i Git-repositoryet du vil arbeide med. Eksempler i vinkelparenteser er plassholdere som du erstatter med egne verdier.

## 1. Kom i gang

g viser kort Git-status. g help viser tilgjengelige kommandoer, og g help <kommando> viser eventuell ekstra hjelp. Kommandoer som ikke er registrert, sendes videre til Git: g restore --staged -- fil.txt tilsvarer git restore --staged -- fil.txt.

g rwc er registrert og fungerer, men mangler i den ordnede hjelpelisten i gjeldende konfigurasjon. Den er derfor tatt med her.

## 2. Status og endringer

g st — Kort status med branch og endrede filer.
g df — Vis endringer som ikke er staged.
g dc — Vis staged endringer, altså det som skal med i neste commit.
g aa — Stage alle endringer, også nye og slettede filer.
g lg — Vis commitlogg som graf med branchnavn.
g lo — Vis kort commitlogg.
g review — Vis logg og statistikk mot origin sin standardbranch.
g review log / stat / diff — Vis henholdsvis logg, statistikk eller full diff mot standardbranchen.

Eksempel: Bruk g st, g df, git add -- sti/fil og g dc for å kontrollere nøyaktig hva som skal committes. Bruk g aa når alt skal med.

## 3. Brancher: se, opprett og bytt

g b eller g br — List lokale brancher. Argumenter sendes videre til git branch.
g bc — Vis gjeldende branch.
g co <branch> — Bytt branch med git checkout.
g cb <branch> — Opprett branch og bytt til den.
g cd — Bytt til develop.
g cdp — Bytt til develop og kjør git pull.
g cpr eller g - — Bytt til forrige branch.
g sw <branch> — Bytt branch med git switch.
g fb [tekst] — Velg branch interaktivt med fzf; valgfri tekst fyller søkefeltet.
g bfl [tekst] — List lokale og remote brancher med status. Uten tekst vises navn som inneholder feature/ eller bugfix/; med tekst vises treff på teksten.

I g bfl betyr scope local/both/remote hvor branchen finnes. LOCAL_REMOTE sammenligner lokal og remote historikk når begge finnes. HEAD_STATUS viser om branchen er inkludert i gjeldende HEAD.

## 4. Slett og rydd brancher

g bd <branch> — Slett lokal branch med git branch -d, som krever at Git anser den som merget.
g bD <branch> — Tvangsslett lokal branch, også om den ikke er merget.
g fbd [tekst] — Velg én lokal branch med fzf og bekreft før den tvangsslettes.
g bfd <tekst> — Tvangsslett alle lokale brancher som inneholder teksten, uten bekreftelse. Gjeldende branch hoppes over. Eksempel: g bfd feature/.
g bfdall — Vis lokale brancher med feature eller bugfix hvor som helst i navnet, og be om én bekreftelse før tvangssletting. Gjeldende branch hoppes over. Svar j, ja, y eller yes for å bekrefte; Enter avbryter.
g cleanup — Hent origin med prune, vis lokale brancher som er merget i standardbranchen eller har forsvunnet upstream, og spør om sletting. Bare y bekrefter. Bruker git branch -d, så Git kan nekte å slette enkelte.

Disse kommandoene sletter lokale brancher. Git nekter også å slette en branch som er i bruk i en annen worktree. Tvangssletting kan gjøre commits uten andre referanser vanskelige å finne igjen.

## 5. Commit og endring av historikk

g ci — Kjør git commit med argumentene du oppgir.
g c "melding" — Opprett commit med melding. Uten melding åpnes editoren.
g ca — Endre siste commit med git commit --amend; editoren åpnes normalt.
g cae — Endre siste commit uten å endre commitmeldingen.
g cp <commit> — Cherry-pick en commit til gjeldende branch.
g wip [melding] — Stage alt og lag en WIP-commit. Bruker --no-verify og hopper dermed over commit-hooks.
g wip --squash [melding] — Stage alt og amend siste commit med WIP-meldingen; hopper over hooks.
g sq [N] — Slå sammen de siste N commitene, som standard 2, og behold meldingen fra den eldste av dem. Krever en commit før området som slås sammen.
g sq --interactive N — Start interaktiv rebase for de siste N commitene. Skriv alternativet før tallet.
g acs — Stage alt, lag en midlertidig commit og slå den sammen med forrige commit. Beholder den forrige commitmeldingen. Krever minst to eksisterende commits.
g rwc <nummer> <melding> — Endre en commitmelding ved hjelp av rebase. Nummer 1 er siste commit, 2 er den forrige. Arbeidsområdet må være rent.

Eksempel: g rwc 2 "Ny melding" endrer meldingen på nest siste commit. Endring av eksisterende commits skriver om historikken; sjekk konsekvensene før du oppdaterer en branch andre bruker.

## 6. Fixup av en tidligere commit

g fixup [commit] — Lag en fixup-commit og kjør autosquash. Uten commit velger du i fzf; et tall er en posisjon i loggen der 1 er HEAD. En Git-referanse eller commit-hash kan også brukes.
g fixup --all <commit> — Stage alle endringer først, selv om noe allerede er staged. -all er også støttet.
g fixup --no-rebase <commit> — Lag fixup-commit uten å kjøre autosquash ennå.

Alternativene må stå før commit-argumentet. Uten --all brukes staged endringer hvis noen finnes; ellers stages alle endringer. Kommandoen stopper dersom branchen ligger bak upstream. Eksempel: g fixup --all 1.

## 7. Push, pull og synkronisering

g f — Git fetch med eventuelle argumenter.
g p — Git push med eventuelle argumenter.
g pf — Git push --force-with-lease; sikrere force-push som kontrollerer forventet remote-status.
g pr — Git push origin HEAD --force. Nekter å kjøre på develop; overskriver ellers remote-historikk uten lease-kontrollen.
g pl — Git pull.
g plr — Git pull --rebase.
g sync — Hent origin. På standardbranchen kjører den pull --rebase; på andre brancher rebaser den på origin sin standardbranch.
g reset-origin <branch> — Hent origin, bytt til branchen og kjør hard reset til origin/<branch>. Forkaster lokale sporede endringer og flytter branchen.

Etter omskriving av en allerede pushet branch kan g pf være nødvendig. Kontroller først hva som er delt og om andre arbeider på branchen.

## 8. Rebase og reset

g rb <base> — Git rebase på valgt base.
g rbd — Rebase på lokal develop.
g rbi <base> — Interaktiv rebase på valgt base.
g rbr — Interaktiv rebase fra første commit med --root.
g rbc — Fortsett en rebase etter at konflikter er løst og staged.
g rba — Avbryt en pågående rebase.
g rh [ref] — Hard reset til valgt referanse, eller HEAD uten argument. Forkaster endringer i sporede filer.

Ved konflikt: løs filene, stage dem, og kjør g rbc. Bruk g rba hvis du vil avbryte rebasen.

## 9. Stash

g sps [stier] — Git stash push, eventuelt begrenset til angitte stier. Git inkluderer normalt ikke nye usporede filer uten ekstra valg.
g sv [melding] — Git stash save med valgfri melding.
g sl — List stashene.
g ss [stash] — Vis innholdet i en stash.
g sa [stash] — Bruk en stash og behold den i listen.
g sp [stash] — Bruk en stash og fjern den dersom operasjonen lykkes.
g sd [stash] — Slett en stash.
g sc — Slett alle stashene.

Eksempel: g sps -u tar også med usporede filer; g sl viser stashene, og g sp henter tilbake den siste.

## 10. Release, tag og kontroll

g bfr [valg] [YY.MM] — Fra en feature/-branch: opprett en tilsvarende bugfix/-branch basert på release/<prosjekt>-<versjon>. Uten versjon forsøker kommandoen å finne release automatisk.
g bfr --check — Vis planlagte brancher uten å gjøre endringer.
g bfr --check --cherry-pick 3 — Vis også hvilke tre siste commits som er aktuelle.
g bfr --cherry-pick 3 — Opprett bugfix-branchen og cherry-pick de tre siste aktuelle commitene. Merge-commits hoppes normalt over; --include-merges endrer dette.
g tag <versjon> <melding> — Opprett annotert tag v<versjon> og push den til origin. Eksempel: g tag 1.2.3 "Feilrettinger". Kontrollen av arbeidsområdet ser på sporede endringer; usporede filer fanges ikke opp.
g doctor — Kontroller kommandoregisteret og implementasjonene.

## 11. Vanlige oppskrifter

Ny commit: g st → g df → g aa → g dc → g c "Beskriv endringen" → g p.

Legg arbeidet til i forrige commit: g st → g acs → kontroller g lo → g pf hvis den allerede var pushet og force-push er passende.

Rydd feature- og bugfix-brancher: g bfl for oversikt over feature/ og bugfix/ → g bfdall → les listen og bekreft. Merk at bfdall matcher feature og bugfix også uten skråstrek.

Lag bugfix fra feature: g bfr --check --cherry-pick 2 → kontroller release og commits → g bfr --cherry-pick 2.

Kilde: stow/zsh/.zsh/git/commands.zsh og implementasjonene i samme mappe. Innholdet beskriver konfigurasjonen slik den forelå 5. november 2026.
