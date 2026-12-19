# Snarveier i dotfiles

En praktisk håndbok for Mac, Ghostty, Herdr, Neovim og terminalkommandoene i dette prosjektet. Bruk innholdsfortegnelsen eller søk i PDF-en etter en tast, et verktøy eller en handling.

Oversikten dekker prosjektets egne aktive keymaps, aliaser og offentlige hjelpekommandoer. Beholdt tmux-konfigurasjon er merket separat. Et utvalg nyttige standardtaster fra Vim og installerte plugins forklares også; dette er ikke en uttømmende liste over alle standardbindinger i macOS, Ghostty, Oh My Zsh eller plugins. Standardbindinger kan endres når disse verktøyene oppdateres.

Konfigurasjonsgrunnlag: arbeidskopien i ~/dotfiles, inkludert lokale endringer. Utgave 11. oktober 2026. At en binding er konfigurert, betyr ikke at tilhørende program, språkserver eller debugadapter er installert og testet i en kjørende økt.

## 1 Slik leser du snarveiene

| Notasjon | Slik bruker du den |
| --- | --- |
| Ctrl+k | Hold Ctrl og trykk k samtidig. |
| Cmd / Alt / Shift | Command / Option / Shift på Mac. Ghostty sender Option som Alt i dette oppsettet. |
| ,ff | Trykk komma, f, f etter hverandre i Neovim normalmodus. Komma er leader. |
| ,cF | Komma, c, stor F. Store og små bokstaver er ulike bindinger. |
| Prefix → v | Trykk Ctrl+a, slipp, og trykk v. Brukes i Herdr og tmux. |
| Hyper+T | Hold Caps Lock og trykk T når Karabiner-regelen er aktiv. Hyper er Ctrl+Alt+Cmd+Shift. |
| Enter / Esc / Tab | Bekreft / avbryt eller normalmodus / tabulator. |
| <navn> / [navn] | Påkrevd / valgfritt argument i en terminalkommando. Skriv ditt eget navn uten klammene. |
| N / I / V / O / C / T | Neovim normal-, insert-, visual-, operator-pending-, kommandolinje- og terminalmodus. |

Trykk Esc før en Neovim-snarvei når modus ikke er oppgitt. De fleste leader-snarveier gjelder i normalmodus. Bufferlokale bindinger, for eksempel Java eller LSP, finnes bare i buffere der integrasjonen er aktiv. Et panel kan ha egne taster som overstyrer en global binding.

### Finn hjelp mens du arbeider

| Hvor | Snarvei eller kommando |
| --- | --- |
| Neovim | Trykk , og vent for which-key. ,fk åpner søk i keymaps; ,fc søker i kommandoer; ,fh søker i hjelp. |
| Undersøk én binding | :verbose nmap ,cj viser binding og hvor den sist ble satt. Bruk :verbose imap for insertmodus. |
| Neo-tree / LazyGit | ? viser hjelp i panelet. Oil bruker g?. |
| Terminal | dfhelp viser prosjektets hjelp; g help og g help fixup forklarer Git-hjelperne. |
| Docker | dhelp eller dhelp compose viser registrerte hjelpere. |
| Multi-repo | mg help viser syntaks og underkommandoer. |

### Begynn med disse

| Handling | Snarvei |
| --- | --- |
| Åpne arbeidsmiljøet | Hyper+T eller h i terminalen. |
| Finn en fil eller tekst | ,ff eller ,fg i Neovim. |
| Gå til definisjon eller referanser | gd eller gr når LSP er tilkoblet. |
| Lagre og formatere | Ctrl+s lagrer; ,cf formaterer manuelt. |
| Formater innlimt JSON | ,fn, lim inn JSON, Esc, ,cj. |
| Se endrede filer | ,fG i Neovim eller g st i terminalen. |
| Flytt mellom vinduer | Ctrl+h/j/k/l i Neovim; Prefix → h/j/k/l i Herdr. |

## 2 Mac og Ghostty

### Caps Lock og Hyper

Karabiner-regelen må være aktivert. Hold Caps Lock for Hyper; et kort trykk alene sender Escape. Shift+Caps Lock sender vanlig Caps Lock.

Hammerspoon bruker alltid Ctrl+Alt+Cmd+Shift som modifierkombinasjon. Feltet hotkey i apps.json velger bokstaven; cmd/alt-verdiene i den listen er ikke den faktiske modifierkombinasjonen som init.lua binder.

{{APPS}}

| Snarvei | Handling |
| --- | --- |
| Hyper+T | Fokuser eller start Ghostty og skriv Herdr-startkommando i den fokuserte terminalen etter en kort forsinkelse. Bruk fra en terminal som er klar for kommandoer. |
| Hyper+R | Last Hammerspoon-konfigurasjonen på nytt. |

Programsnarveiene fokuserer en kjørende app eller starter den. Hammerspoon trenger macOS Accessibility, og Herdr-starten via Ghostty trenger Automation-tillatelse.

### Ghostty sender disse tastene videre

| Tast | Prosjektets innstilling |
| --- | --- |
| Cmd+t / Cmd+w / Cmd+k / Cmd+e | Ghosttys bindinger er fjernet slik at tastene kan nå programmet inne i terminalen. |
| Cmd+Shift+g | Også fjernet som Ghostty-binding. |
| Option som Alt | macos-option-as-alt=true gjør blant annet Alt+j/k og tmux Alt+1 mulig. |

Disse unbind-linjene oppretter ingen ny handling i Herdr eller Neovim. PDF-en tilordner derfor ikke en funksjon til dem. Andre Ghostty-standardtaster er ikke tilpasset av prosjektet.

## 3 Herdr

Start eksplisitt med h. En vanlig ny shell starter ikke Herdr automatisk. Prefix er Ctrl+a; slipp tastene før neste tast.

{{HERDR}}

### Terminalkommandoer for Herdr

| Kommando | Handling |
| --- | --- |
| h [argumenter] | Start eller koble til Herdr; argumentene sendes videre til herdr. |
| hd | Åpne sesjonen default. |
| t [sesjon] | Åpne navngitt sesjon; uten navn brukes HERDR_DEFAULT_SESSION, normalt default. |
| tc / td | Åpne henholdsvis commands / dev. |
| herdrstatus | Vis sesjoner med herdr session list. |

Eksempel: kjør t dev, lag en splitt med Prefix → v, og flytt mellom rutene med Prefix → h/l. Prefix → z maksimerer ruten og brukes igjen for å gå tilbake. Prefix → e åpner Neovim-sidepanelet når chmarax.herdr-nvim er installert. Prefix → o velger fil fra agentutdata.

Herdr og tmux deler Ctrl+a. Hvis du kjører dem inni hverandre, vil det ytterste laget normalt motta prefikset først. Bruk ett av dem som hovedmiljø når du vil unngå å måtte sende prefikset videre.

## 4 Neovim grunnleggende redigering

### Nyttige Vim-standardtaster

Dette er grunnleggende standardtaster, ikke nye prosjektbindinger. Operasjoner kan kombineres: ciw betyr endre innholdet i ordet, og 3dd sletter tre linjer.

| Tast | Handling og eksempel |
| --- | --- |
| h / j / k / l | Venstre / ned / opp / høyre. Prosjektet lar j/k følge visuelle linjer ved linjebryting uten et tall foran. 3j går tre faktiske linjer. |
| w / b / e | Neste ord / forrige ord / slutten av ord. |
| 0 / ^ / $ | Linjestart / første ikke-blanke tegn / linjeslutt. |
| gg / G / 42G | Første linje / siste linje / linje 42. |
| Ctrl+d / Ctrl+u | En halv skjerm ned / opp. |
| i / a / o / O | Skriv før / etter markør; opprett linje under / over. |
| v / V / Ctrl+v | Marker tegn / linjer / rektangulær blokk. |
| Esc | Gå til normalmodus; prosjektets normalbinding fjerner også søkemarkering. |
| u / Ctrl+r | Angre / gjør om. |
| dd / yy / p / P | Slett og kopier linje / kopier linje / lim etter / lim før. |
| ciw / diw / yiw | Endre / slett / kopier ordet under markøren. |
| ci" / ci( | Endre tekst inne i anførselstegn / parenteser. |
| . | Gjenta siste tekstendring. |
| /tekst / ?tekst | Søk fremover / bakover; avslutt med Enter. n/N går videre / motsatt vei. |
| :w / :w sti/fil / :q / :wq | Lagre / lagre med filnavn / lukk vindu / lagre og lukk. |

### Prosjektets redigeringsbindinger

| Tast og modus | Handling |
| --- | --- |
| Ctrl+s — N/I/V/select | Lagre filen og gå til normalmodus. Formatering kjøres ved lagring. |
| Esc — N | Fjern søkefarge med nohlsearch. |
| Alt+j / Alt+k — N/I/V | Flytt gjeldende linje eller markerte linjer ned / opp. |
| > / < — V | Innrykk / trekk tilbake; behold markeringen. |
| p — V | Lim over markeringen uten å erstatte clipboard/register med teksten som fjernes. |
| ,fn — N | Ny tom buffer. Lagre med :w sti/fil. Mellomliggende mapper opprettes ved lagring. |
| Esc Esc — T | To Esc går ut av terminalens insertmodus. |
| q — hjelpebuffere | Lukk help, qf, man, notify, checkhealth og andre hjelpebuffere som er oppført i autocmds.lua. |

### Kommentarer og omkransing

Comment.nvim og nvim-surround bruker standardbindingene sine. Dette er vanlige eksempler; pluginhjelpen beskriver flere varianter.

| Tast | Handling |
| --- | --- |
| gcc / gc + bevegelse | Kommenter linjen / området bevegelsen dekker. gc i visualmodus kommenterer utvalget. |
| ysiw" | Sett anførselstegn rundt ordet under markøren. |
| cs"' | Endre omkransende doble anførselstegn til enkle. |
| ds" | Fjern omkransende doble anførselstegn. |

## 5 Neovim filer og søk

### Telescope

| Tast — N | Handling |
| --- | --- |
| ,ff | Finn fil etter navn i prosjektet. |
| ,fg | Søk i filinnhold med live grep. |
| ,fs | Søk etter ordet under markøren. |
| ,fb | Velg blant åpne buffere. |
| ,fr | Finn nylig åpnede filer. |
| ,fG | Git-status med endrede, staged og usporede filer. Stor G. |
| ,fh | Søk i hjelpetagger. |
| ,fk | Søk i registrerte keymaps. |
| ,fd | Søk i diagnostics. |
| ,fc | Søk i kommandoer. |
| ,/ | Søk i gjeldende buffer. |
| ,. | Gjenåpne siste Telescope-søk. |

| Tast i Telescope input | Handling |
| --- | --- |
| Ctrl+j / Ctrl+k | Neste / forrige treff. Dette er lokalt i søkevinduet; det flytter ikke Neovim-vinduer. |
| Ctrl+q | Send treff til quickfix og åpne quickfix-listen. |
| Esc | Lukk søkevinduet. |
| Enter | Standard: åpne valgt treff. |

### Harpoon

| Tast — N | Handling |
| --- | --- |
| ,ha | Legg gjeldende fil til arbeidslisten. |
| ,hh | Åpne eller lukk listen. |
| ,1 / ,2 / ,3 / ,4 / ,5 | Hopp til fil 1–5. |
| ,hn / ,hp | Neste / forrige fil i listen. |

Åpne de viktigste filene og bruk ,ha på hver. I Harpoon-vinduet kan du redigere listen som tekst: dd fjerner en markering, ikke filen på disk. Endre rekkefølgen ved å flytte linjer. Åpne valgt fil med Enter.

### Flash

| Tast og modus | Handling |
| --- | --- |
| s — N/V/O | Hopp med Flash. Skriv søket og etiketten på målet. |
| S — N/V/O | Velg eller hopp via Treesitter-struktur. |
| r — O | Flash remote; velg hvor en ventende operasjon skal utføres. |
| Ctrl+s — C | Slå Flash-søk av/på i kommandolinjemodus. I normal- og insertmodus lagrer Ctrl+s. |

## 6 Neovim filbehandlere

### Neo tree

,e viser/skjuler treet og ,E finner gjeldende fil. Prosjektet har deaktivert Space-handlingen i treet. Tabellen under viser nyttige standardtaster fra den lokalt installerte Neo-tree-versjonen. ? viser panelets fullstendige hjelp.

| Tast i treet | Handling |
| --- | --- |
| j / k / Enter | Flytt ned / opp; åpne fil eller mappe. |
| s / S / t | Åpne i vertikal splitt / horisontal splitt / ny tab. |
| w / P / Esc | Velg vindu å åpne i / preview / avbryt preview eller flytende tre. |
| C / z / R | Lukk node / alle noder / oppdater treet. |
| a / A / r / b | Opprett fil eller mappe / mappe / gi nytt navn / endre bare basenavnet. |
| y / x / p | Kopier / klipp til Neo-tree-clipboard / lim inn. |
| c / m / Ctrl+r | Kopier med målsti / flytt med målsti / tøm clipboard. |
| d / T / u / U | Slett / flytt til papirkurv / angre papirkurv / gjenopprett fra papirkurv. Sletting påvirker disk. |
| H / / / D / # / f | Vis/skjul skjulte filer / fuzzy filsøk / mappesøk / fuzzy sortering / filter med bekreftelse. |
| Ctrl+x / Backspace / . | Fjern filter / gå til overordnet mappe / sett valgt mappe som rot. |
| [g / ]g / i | Forrige / neste Git-endret fil / fildetaljer. |
| < / > | Forrige / neste kilde i Neo-tree. |
| q / ? | Lukk treet / vis hjelp. |
| ,cs — N | Legg valgt fil til Codex-kontekst. |

Ved filsøk i Neo-tree: skriv /, søk, velg et treff og trykk Enter. Ctrl+x i treet fjerner filteret. I fuzzy-popupen er Ctrl+n/p neste/forrige, Esc lukker, Shift+Enter lukker med filter og Ctrl+Enter lukker og fjerner filter.

### Oil

Trykk - i vanlig normalmodus for å åpne filens overordnede mappe som en redigerbar buffer. Endre navn eller flytt linjer og lagre med :w for å utføre filoperasjonene; kontroller bekreftelsesdialogen.

| Tast i Oil | Handling |
| --- | --- |
| Enter | Åpne valgt fil eller mappe. |
| Ctrl+v / Ctrl+x | Åpne i vertikal / horisontal splitt. |
| - | Gå til overordnet mappe. |
| g. | Vis/skjul skjulte filer. |
| q / g? | Lukk Oil / vis hjelp. |
| ,cs — N | Legg valgt fil til Codex-kontekst. |

## 7 Neovim vinduer og buffere

En buffer er innholdet i en fil. Et vindu viser en buffer. Du kan vise samme buffer i flere vinduer. Herdr-ruter og Neovim-vinduer har separate snarveier.

| Tast — N | Handling |
| --- | --- |
| Ctrl+h / Ctrl+j / Ctrl+k / Ctrl+l | Flytt til vinduet venstre / under / over / høyre. LSP bruker nå ,lk for signaturhjelp. |
| Ctrl+pil opp / ned | Øk / reduser høyden med to. |
| Ctrl+pil venstre / høyre | Reduser / øk bredden med to. |
| ,\| | Vertikal splitt. |
| ,- | Horisontal splitt. |
| ,wd | Lukk gjeldende vindu. |
| Shift+h / Shift+l | Forrige / neste buffer. |
| ,bd | Slett gjeldende buffer fra editoren. Filen på disk slettes ikke. |
| ,bo | Slett de andre bufferne og vis gjeldende fil på nytt. BufDelete-handler eller ulagrede endringer kan påvirke utførelsen. |
| ,qq | Avslutt alle vinduer med :qa; ulagrede endringer gir normalt stopp. |

Eksempel: åpne fil A, trykk ,\|, åpne fil B med ,ff i den nye splitten. Ctrl+h/l flytter mellom dem. ,wd lukker bare vinduet; ,bd fjerner bufferen.

## 8 Neovim kodeinnsikt og fullføring

### LSP

Disse normalbindingene legges til lokalt ved LspAttach. Vent på språkserveren. Hvilke svar du får, avhenger av språket og serveren.

| Tast | Handling |
| --- | --- |
| gd / gD | Finn definisjon / gå til deklarasjon. |
| gr / gi / gt | Finn referanser / implementasjoner / typedefinisjon. gr uten komma er referanser. |
| K | Dokumentasjon for symbolet under markøren. |
| ,lk | Signaturhjelp for funksjonskallet. |
| ,lr | Gi symbol nytt navn via språkserveren. |
| ,la | Code actions, for eksempel quick fix. |
| ,ls / ,lS | Symboler i dokumentet / arbeidsområdet. |
| ,lh | Slå inlay hints av/på når serveren støtter det. |
| ,li | :checkhealth vim.lsp. |
| ,lm | Åpne Mason for språkservere og verktøy. |

,lf er fjernet. Bruk ,cf for formatering. Ctrl+k er vindusnavigasjon; den overskrives ikke lenger av prosjektets LSP-binding.

### Diagnostics og TODO

| Tast — N | Handling |
| --- | --- |
| [d / ]d | Forrige / neste diagnostic. |
| ,cd | Vis diagnostic i et lite vindu. |
| ,xx / ,xX | Trouble: diagnostics generelt / bare gjeldende buffer. |
| ,xl / ,xq | Trouble: location list / quickfix-listen. |
| ,st | Søk etter TODO/FIXME/NOTE med Telescope. |
| ]t / [t | Neste / forrige TODO-kommentar. |

### Fullføring og snippets

| Tast — I, med completion | Handling |
| --- | --- |
| Ctrl+Space | Åpne completion-menyen. |
| Ctrl+e | Avbryt completion. |
| Enter | Bekreft valgt forslag. select=false: et forslag må være valgt. |
| Tab — I/select | Neste forslag; ellers utvid eller hopp frem i snippet; ellers vanlig Tab. |
| Shift+Tab — I/select | Forrige forslag; ellers hopp tilbake i snippet; ellers vanlig tast. |
| Ctrl+b / Ctrl+f | Rull dokumentasjonen fire linjer opp / ned. |

Søk (/ og ?) og kommandolinjen (:) har også nvim-cmp-fullføring via pluginens standardoppsett. Prosjektet angir ingen egen detaljert tasteliste for disse presetene.

## 9 Neovim formatering og tekstobjekter

### Formatering

| Tast eller kommando | Handling |
| --- | --- |
| ,cf — N | Formater gjeldende fil med Conform asynkront; LSP brukes som reserve. |
| ,cj — N | Formater hele bufferen som JSON med jq, også uten filtype. Ugyldig JSON gir feilmelding og beholder teksten. Krever jq. |
| :ConformInfo | Vis tilgjengelige formatters og feillogg. |
| Ctrl+s / :w | Lagre. Conform kjører automatisk før lagring med timeout 3000 ms og LSP-reserve. |

JSON-eksempel: trykk ,fn, lim inn {"navn":"test","verdier":[1,2]}, trykk Esc og ,cj. Angre med u. jq håndterer vanlig JSON; bruk JSONC-fil og ,cf for JSON med kommentarer. jq er deklarert i Brewfile.

Conform bruker StyLua for Lua, Ruff for Python, Prettier for JS/TS/React/JSON/JSONC/YAML/HTML/CSS/Markdown, google-java-format for Java og shfmt for shell. nvim-lint kjøres ved BufEnter, BufWritePost og InsertLeave. ESLint har i tillegg EslintFixAll før lagring når den serveren er tilkoblet.

### Treesitter tekstobjekter

Bruk i visualmodus eller etter en operasjon som d, c eller y. a inkluderer den ytre strukturen; i velger innholdet. Eksempel: vif markerer innholdet i en funksjon; daf sletter hele funksjonen.

| Tekstobjekt | Område |
| --- | --- |
| af / if | Hele funksjonen / innholdet. |
| ac / ic | Hele klassen / innholdet. |
| aa / ia | Ytre / indre parameter. |
| ai / ii | Ytre / indre betingelse. |
| al / il | Ytre / indre løkke. |

| Tast | Bevegelse eller endring |
| --- | --- |
| ]f / [f | Neste / forrige funksjonsstart. |
| ]F / [F | Neste / forrige funksjonsslutt. |
| ]c / [c | Neste / forrige klassestart. |
| ]C / [C | Neste / forrige klasseslutt. |
| ,a / ,A | Bytt parameteren med neste / forrige parameter. |

Bindings er konfigurert i treesitter.lua og krever at parser og textobjects-integrasjon fungerer for språket. De er ikke kontrollert i en interaktiv økt for denne PDF-en.

## 10 Neovim Git

Gitsigns-bindingene er bufferlokale og opprettes når Gitsigns kobler seg til filen. Lagre før du skal stage eller commite filinnhold fra disk.

| Tast og modus | Handling |
| --- | --- |
| ,gg — N | Åpne LazyGit for repoet. |
| ]h / [h — N | Neste / forrige endringsblokk. |
| ,gs — N/V | Stage gjeldende blokk eller valgt linjeområde. |
| ,gr — N/V | Forkast gjeldende blokk eller valgt linjeområde. ,gr med komma er ikke LSP-referanser. |
| ,gS — N | Stage hele bufferen. |
| ,gu — N | Angre siste hunk-staging via Gitsigns. |
| ,gR — N | Forkast endringer i hele bufferen. |
| ,gp — N | Preview av endringsblokken. |
| ,gb — N | Vis full blame for gjeldende linje. |
| ,gd — N | Diff buffer mot indeksen. |
| ,gD — N | Diff mot ~, altså forrige commit. |
| ,gtb — N | Slå linjeblame av/på. |
| ,gtd — N | Slå visning av slettede linjer av/på. |
| ,fG — N | Telescope-liste over endrede filer. |

Eksempel: bruk ,gp for å se en endring, ,gs for å stage den og ,gg for å kontrollere staged diff og commite. I LazyGit er Space på en fil normalt stage/unstage, c åpner commit-dialog, ? viser hjelp og q avslutter. Dette er plugin-/verktøystandarder, ikke prosjektets egne keymaps.

Å fjerne en Harpoon-markering eller Neovim-buffer sletter ikke filen. Neo-tree d og Oil-operasjoner ved lagring endrer filsystemet. Gitsigns ,gr/,gR forkaster kodeendringer.

## 11 Neovim Codex og debugging

### Codex

Herdr-agentbroen aktiveres bare når HERDR_SOCKET_PATH er satt. Claude og review-integrasjonen er deaktivert. Uten Herdr bruker codex.nvim sitt eget oppsett.

| Tast og modus | Handling |
| --- | --- |
| ,cc — N | Åpne eller skjul Codex. |
| ,cF — N | Flytt fokus til Codex. Stor F. |
| ,cm — N | Maksimer/gjenopprett Codex-visningen. |
| ,cs — V | Send markert kode til Codex. |
| ,cs — N i Neo-tree/Oil | Legg valgt fil til Codex-kontekst. |
| ,cD — N i Herdr | Send gjeldende buffers diagnostics gjennom Herdr-broen. |

Marker et kodeområde med V og bevegelse, og trykk ,cs. focus_after_send=false beholder fokus i editoren. Bruk ,cF for å gå til agenten. Nyttig hjelp: :CodexStatus, :CodexStart, :CodexStop og :checkhealth herdr-agents.

### DAP

| Tast — N hvis ikke annet er angitt | Handling |
| --- | --- |
| ,db / ,dB | Sett/fjern breakpoint / sett betinget breakpoint. |
| ,dc | Start eller fortsett debugkjøring. Velg konfigurasjon hvis du blir spurt. |
| ,di / ,do / ,dO | Gå inn i kall / over kall / ut av metode. |
| ,dr | Åpne REPL. |
| ,dl | Kjør siste debugkonfigurasjon igjen. |
| ,dt | Avslutt debugøkten. |
| ,du | Vis/skjul DAP UI. |
| ,de — N/V | Evaluer uttrykk eller markert tekst. |

Konfigurerte adaptere: Node/JS/TS med launch file, attach to process og Debug Jest tests; Python via debugpy; Java via JDTLS-bundles. :DapInstall og :DapUninstall laster adapteradministrasjonen. Bindingene alene er ikke bevis på at en debugadapter er klar.

### Java

| Tast — N i Java etter JDTLS attach | Handling |
| --- | --- |
| ,jo | Organiser imports. |
| ,jv / ,jc | Trekk ut variabel / konstant. |
| ,jt / ,jT | Start nærmeste testmetode / testklassen gjennom JDTLS-testintegrasjonen. Stor T velger klassen. |
| ,ju | Oppdater JDTLS-prosjektkonfigurasjon. |

For debugging: sett breakpoint med ,db, bruk ,jt eller ,jT når Java-testbundles er tilgjengelige, og styr kjøringen med ,dc/,do/,di. Java-testrunneren er forskjellig fra Maven/Surefire; bruk mvnt eller en fokusert mvn -Dtest=... test når du trenger Maven-oppsettet. Java-debugging er ikke kjørt som del av dokumentkontrollen.

## 12 Terminal og utviklingshjelpere

### Shellens tastatur

| Tast | Prosjektets handling |
| --- | --- |
| Tab | Godta zsh-autosuggestion når pluginen er lastet. |
| Tab Tab | Kjør complete-word for vanlig fullføring. |

Shellen bruker også menyfullføring og søk som er tolerant for store/små bokstaver. Standardtaster for historikk og redigering avhenger av Zsh/Oh My Zsh sitt aktive keymap. Prosjektet setter ikke eget bindkey -e/-v.

### Funksjoner med argumenter

| Kommando | Instruks |
| --- | --- |
| mkcd <mappe> | Opprett mappe, inkludert foreldre, og gå inn i den. |
| port <port> | Vis prosessene som lytter på TCP-porten. Eksempel: port 8080. |
| killport <port> | Send kill til prosessene som lytter på porten. Kontroller med port først. |
| actuator [endpoint] | Hent og JSON-formater Actuator-svar. Standard http://localhost:8081/actuator; kan overstyres med ACTUATOR_BASE_URL. |
| actuator-links | List endpointnavn fra localhost:8081/actuator. |
| cproj / cpriv / cgit | Velg arbeidsmappe / privatmappe / Git-repo med fzf og gå dit. |
| jm <Java-versjon> | Bytt Java og kjør mvnist. |
| mvn-auto-java [rot] | Finn første pom.xml, les Java-release/source/target, bytt Java og bygg uten tester. |
| build | Med package.json: npm i. Ellers, med pom.xml: mvn-auto-java. Dette kjører ikke npm run build. |
| j <versjon> / jls | Bytt installert Java i gjeldende shell / list installerte versjoner. |
| jd <versjon> | Avinstaller tilsvarende Temurin JDK etter bekreftelse. |
| node_install / node_use <versjon> | Installer Node som Volta-standard. node_use er samme handling som install. |
| node_pin <versjon> / node_ls | Pin Node i prosjektets package.json / vis Node i Volta. |
| npm_install / npm_use <versjon> | Installer npm som Volta-standard. |
| npm_pin <versjon> / npm_ls | Pin npm i prosjektet / vis npm i Volta. |
| vinstall / vuse / vpin / vls | Bakoverkompatible navn for Node-hjelperne ovenfor. |
| ninstall / nuse / npin / nls | Bakoverkompatible navn for npm-hjelperne ovenfor. |

WORK_PROFILE må være ikke-tom for at work.zsh lastes. Ellers lastes personal.zsh. cproj/cpriv trenger den aktuelle katalogvariabelen; bare én profil lastes automatisk.

### Alle aktive vanlige aliaser

Tabellene viser selve aliasutvidelsen fra konfigurasjonen. Argumenter kan vanligvis legges etter aliaset, for eksempel mvnt -Dtest=MinTest. Arbeidsaliasene er betinget av WORK_PROFILE.

{{ALIASES}}

restkall peker på scripts/rest-kall.sh, som ikke finnes i denne arbeidskopien. ccs peker på clear_chrome_session, som heller ikke er definert i prosjektet. De er dokumentert som konfigurerte aliaser, ikke som fungerende hjelpere. ct skriver en lokal tokenfil til terminalen; selve innholdet er ikke tatt med her.

## 13 Git kommandoer i terminalen

g er en dispatcher. Uten argument viser den git status -sb. g help viser hjelp; kommandoer som ikke ligger i registeret sendes videre til git, for eksempel g restore --staged -- fil.txt.

### Arbeidsflyter

| Kommando | Instruks |
| --- | --- |
| g sync | Fetch origin; på standardbranchen pull --rebase, ellers rebase på origin/<standardbranch>. |
| g reset-origin <branch> | Fetch, checkout og hard-reset til origin/<branch>. Forkaster lokale sporbare endringer. |
| g cleanup | Rydd merged/gone branches i forhold til standardbranch; helperen spør underveis. |
| g fixup [valg] [commit] | Velg målcommit, lag fixup og autosquash. Uten staged endringer stages alle; ellers brukes det som er staged. |
| g fixup --all <commit> | Stage alle endringer, også når noe allerede er staged. -all er også støttet. |
| g fixup --no-rebase <commit> | Opprett fixup uten å kjøre autosquash. Valg skal stå før commit. |
| g wip [melding] | Stage alt og lag WIP-commit; hopper over commit-hooks med --no-verify. |
| g wip --squash [melding] | Amend siste commit med alle endringer og ny melding; hopper over hooks. |
| g sq [N] | Slå sammen siste N commits, normalt 2; behold meldingen fra første commit i området. |
| g acs | Kjør add all, commit med automatisk midlertidig melding og sq 2. Beholder forrige commitmelding. Krever minst to eksisterende commits. |
| g sq --interactive N | Åpne interaktiv rebase. Implementasjonen leser valg før tallet; bruk denne rekkefølgen. |
| g review [all/log/stat/diff] | Les logg/statistikk/diff mot standardbranch. |
| g bfr [valg] [YY.MM] | Lag bugfix-branch fra release/<prosjekt>-<versjon>. --check, --cherry-pick N og --include-merges finnes; se kilde/help før bruk. |
| g tag <versjon> <melding> | Opprett annotert v<versjon>-tag og push den. |
| g doctor | Kontroller Git-register og implementasjoner. |
| g rwc <nummer> <melding> | Endre commit-melding med rebase. Nummer 1 er HEAD, 2 er HEAD~1. Krever rent arbeidsområde. |

g rwc finnes i dispatch-tabellen, men mangler i den ordnede G_COMMANDS-listen og help-tabellen. Den virker som registrert kommando, men vises derfor ikke i g help-listen. Dokumentet tar den med fra implementasjonen.

### Alle registrerte Git snarveier

{{GIT}}

### Et vanlig forløp

Kjør g st og g df for å se arbeidet. Stage relevante filer med git add -- sti/fil, eller g aa når alt skal med. Kontroller g dc og lag commit med g c "melding". g p pusher. For å forbedre en tidligere commit bruker du g fixup etter å ha kontrollert hva som er staged.

g pr bruker --force og nekter på develop. g pf bruker --force-with-lease. g rh, g reset-origin, g bD og g bfd kan forkaste arbeid eller branches. g bfd krever et tekstfilter og force-sletter alle lokale treff unntatt gjeldende branch, uten egen bekreftelse. Historikkendringer som fixup, sq, rwc og amend kan kreve koordinering hvis commitene allerede er delt.

## 14 Flere repositories med mg

mg er laget for grupper registrert med mr_project. Ingen prosjektgruppe er registrert automatisk i disse kildefilene. Legg for eksempel mr_project mittprosjekt /sti/api /sti/web i en lokal shellkonfigurasjon som lastes etter modulene.

| Kommando | Handling |
| --- | --- |
| mr_project <navn> <sti> [sti ...] | Registrer en gruppe med ett eller flere repoer. |
| mg | List registrerte grupper. |
| mg help | Vis hjelp. |
| mg st [prosjekt] | Status, branch, endringer og upushede commits per repo. |
| mg fetch [prosjekt] | Fetch origin i hvert repo. |
| mg branch [prosjekt] <navn> [--all] | Opprett/bytt branch per repo; --all hopper over spørsmål. |
| mg co [prosjekt] <branch> | Bytt branch i repoer der den finnes; manglende branches hoppes over. |
| mg pull [prosjekt] | Auto-stash ved behov, pull --rebase, og pop stash. |
| mg push [prosjekt] | Push bare repoer med upushede commits; sett upstream ved behov. |
| mg sync [prosjekt] | Fetch og rebase/pull på standardbranch per repo, med auto-stash. |

Prosjekt utledes fra gjeldende mappe hvis navnet utelates. Eksempel: mg st mittprosjekt, mg fetch mittprosjekt, mg co mittprosjekt develop. Undersøk eventuelle «Needs attention»-meldinger: konflikter eller stash-pop-feil må håndteres per repo. Auto-stash bruker ikke automatisk -u for usporede filer.

## 15 Docker

Bruk dhelp [filter] for hjelp. Alle registrerte Docker-hjelpere står i tabellen, hentet fra __dreg-linjene i de aktive modulene. <c> betyr containernavn eller ID, <obj> kan være container, image, nettverk eller volume.

{{DOCKER}}

### Eksempler og øvrige offentlige funksjoner

| Kommando | Instruks |
| --- | --- |
| docker-login | Logg inn med lokal DOCKER_USER/DOCKER_TOKEN fra .env.docker via password-stdin. Ingen tokenverdier er dokumentert. |
| docker-stop-all | Samme handling som dstop: stopp alle kjørende containere. |
| docker-desktop-stop | Samme handling som ddesk: avslutt Docker Desktop. |
| docker-stop-everything | Samme handling som dstopall: stopp containere og Docker Desktop. |
| dcupd → dcps → dclogs | Start Compose i bakgrunnen, kontroller tjenester og følg loggen. Ctrl+c avslutter loggvisningen. |
| dshell <c> | Interaktiv sh i containeren; forsøker bash hvis sh-kallet feiler. |
| jsoncompare | Start Docker ved behov, erstatt containeren jdd, eksponer jsondiff på localhost:8080 og åpne Brave. |

jsoncompare fjerner en eventuell eksisterende jdd-container før ny oppstart. dimagepruneall spør før image prune -a med standardinnstillingene. drmi/dimageprune fjerner images; dstop/dkillport stopper containere. DOCKER_DANGER_CONFIRM=0 slår av helperens bekreftelse. DOCKER_HELP_PAGER=cat viser hjelpen uten less.

## 16 tmux som beholdt alternativ

tmux-konfigurasjonen finnes i prosjektet, men core.zsh laster ikke tmux.zsh. Herdr-hjelperne h/t/tc/td er dermed de aktive standardene. Ikke source tmux.zsh ukritisk: filen definerer de samme t/tc/td-navnene og kan automatisk attach/exec når TMUX_AUTO_ATTACH ikke er 0.

### Prosjektets tmux bindinger

Prefix er Ctrl+a. Tastene nedenfor brukes etter prefikset med mindre annet står. tmux sine øvrige standardbindinger er ikke uttømmende gjengitt.

| Tast | Handling |
| --- | --- |
| Ctrl+a etter Prefix | Send Ctrl+a til programmet inne i tmux. |
| \| / v | Vertikal splitt, ny rute til høyre. |
| - | Horisontal splitt, ny rute under. |
| = | Horisontal splitt som beholder gjeldende arbeidsmappe. |
| h / j / k / l | Velg rute venstre / ned / opp / høyre. |
| H / J / K / L | Endre rutestørrelse fem steg venstre / ned / opp / høyre. |
| c | Opprett en ny detached sesjon med navn new-<sesjon> i gjeldende mappe. Dette er ikke tmux-standardens new-window. |
| s / w | List sesjoner / velg vindu. |
| S | Spør etter sesjonsnavn og bytt klient til den. |
| R | Last ~/.tmux.conf på nytt. |
| & | Avslutt hele sesjonen etter bekreftelse. |
| Alt+1 / Alt+2 / Alt+3 / Alt+4 — uten Prefix | Hopp til vindu 1–4. |
| Alt+Tab — uten Prefix | Gå til forrige vindu. macOS kan fange tasten før terminalen. |
| v / y — copy-mode-vi | Begynn markering / kopier markeringen og avslutt copy mode. |

Nyttige tmux-standarder: Prefix → [ åpner copy mode; Prefix → d detach; Prefix → z zoom. Prosjektet bruker vi-taster i copy mode. Ctrl+b er fjernet som prefix.

### Hjelpere som bare finnes når tmux modulen lastes

| Kommando | Handling |
| --- | --- |
| t [sesjon] | Attach eksisterende eller opprett ny tmux-sesjon. Erstatter Herdr-funksjonen med samme navn. |
| tc / td | Alias for t commands / t dev. |
| tmuxstatus | Vis om shellen er i tmux. |
| tboot | Opprett commands og dev hvis de mangler; dev får tre ruter. |
| tmux_project <navn> <backend> <frontend> [ai-cli] | Registrer et prosjekt for tp. |
| tmux_project_window <prosjekt> <vindu> <mappe> | Lagrer ekstra vindusmetadata; dagens tp oppretter ikke disse ekstravinduene. |
| tp [prosjekt] | List registreringer, eller åpne sesjon med nvim, server, cmds og codex. |

tp starter nvim . og codex i sine vinduer når en ny sesjon opprettes. FRONTEND_DIR/BACKEND_DIR/COMMANDS_DIR bestemmer startmapper for tboot og deler av t. Disse er et alternativt, deaktivert oppsett; denne håndboken endrer ikke aktivering.

## 17 Feilsøking og vedlikehold

### Når en snarvei ikke virker

| Symptom | Sjekk |
| --- | --- |
| Leader-tast gjør ingenting | Trykk Esc og deretter komma. Vent på which-key; bekreft at riktig config er lastet. |
| LSP- eller Java-tast mangler | Åpne riktig filtype, vent på attach og kjør ,li. Kontroller språkserveren i ,lm. |
| JSON formateres ikke | ,cj bruker jq; kjør command -v jq i terminalen. Feilmelding fra jq betyr ofte ugyldig vanlig JSON. |
| ,cf formaterer ikke | :ConformInfo viser valgt formatter og tilgjengelighet. |
| Mac-snarvei gjør ingenting | Kontroller Karabiner-regel, Hammerspoon og Accessibility/Automation. Hyper er fire modifiers. |
| Herdr editor eller Codex mangler | Kontroller plugininstallasjon; i Neovim :checkhealth herdr-agents og :CodexStatus. |
| Feil handling på Ctrl+k eller s | Du kan stå i Telescope, Neo-tree eller annen panelbuffer med lokale bindings. |
| Shellkommando mangler | type <navn> viser om det er alias/funksjon; kontroller profil og lastrekkefølge. |
| Endring i config vises ikke | Start Neovim på nytt. Hyper+R laster Hammerspoon; Prefix → Shift+r laster Herdr. |

### Administrasjon

| Kommando | Handling |
| --- | --- |
| :Lazy | Vis pluginadministrasjon. |
| :Lazy sync | Installer/oppdater plugins og lockfil. Kan endre pluginstandarder. |
| :checkhealth | Kjør Neovim-helsesjekker. |
| :Mason / ,lm | Administrer LSP, formatters og andre Mason-verktøy. |
| :TSUpdate / :TSInstall <språk> | Oppdater eller installer Treesitter-parser. |
| dfhelp / g help / dhelp / mg help | Hjelp i shellen. Eldre hjelp kan være mindre komplett enn register/implementasjon. |

### Kilder i prosjektet

| Område | Konfigurasjonsfiler relativt til prosjektroten |
| --- | --- |
| Mac | stow/karabiner/.config/karabiner/assets/complex_modifications/capslock_hyper.json og stow/hammerspoon/.hammerspoon/{init.lua,apps.json}. |
| Ghostty | stow/ghostty/Library/Application Support/com.mitchellh.ghostty/config.ghostty. |
| Herdr | stow/herdr/.config/herdr/config.toml. |
| Neovim | stow/nvim/.config/nvim/init.lua, lua/config/*.lua, lua/plugins/*.lua og ftplugin/java.lua. |
| Shell | stow/zsh/.zshrc, .zsh/core.zsh, .zsh/{herdr,node,java,docker}.zsh og .zsh/aliases/*.zsh. |
| Git og multi repo | stow/zsh/.zsh/git/*.zsh og stow/zsh/.zsh/mr/*.zsh. |
| Docker | stow/zsh/.zsh/aliases/docker/*.zsh. |
| Beholdt tmux | stow/tmux/.tmux.conf og stow/zsh/.zsh/tmux.zsh. |

Kildene over definerer oppsettet. Eldre cheetsheet.md, herdr.md, tmux.md og Neovim-øvingsark kan vise tidligere tilstander. Denne PDF-en inkluderer de nye ,cj/,lk-bindingene og at ,lf er fjernet.

### Oppdater håndboken

Rediger docs/snarveier.md for forklaringer og manuelt beskrevne Neovim-bindinger. scripts/generate-shortcuts-pdf.py fyller inn Mac-appene, Herdr, vanlige shell-aliaser, Git-registeret og Docker-registeret fra kildefilene. Kjør skriptet med Python og ReportLab etter konfigurasjonsendringer, og kontroller den nye PDF-en visuelt.
