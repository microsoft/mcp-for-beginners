# Modul 07 – valideringsdokumentation

**Kontrolleret:** 2026-12-03. **Omfang:** engelsk kilde og den nye lokale Python
eksempel med `07-LessonsfromEarlyAdoption` alene. Denne registrering certificerer ikke
andre moduler, oversatte kopier, eksterne servere eller produktionsinstallationer.

## Resultat

Den udskiftede Python-server og klient kører mod den officielle
`mcp==2.3.0` pakke. **Ni integrationstests bestod** efter gendannelse af de
fastlåste direkte afhængigheder i et rent miljø. De afprøver faktiske
stdio-underprocesser og rå moderne forespørgsler, ikke et simuleret SDK.

De tre forretningsscenarier er illustrative. Tidligere hævdede kunde-
resultater og compliance-forsikringer var ikke underbygget af dokumentation i
artiklerne og er blevet fjernet. Faktiske kunderesultater er fortsat **IKKE VERIFICERET**.

## Dokumentation for fund og erstatninger

Links til den oprindelige kilde nedenfor er fastlåst til den gennemgåede baseline,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`, ikke til en gren, der ændrer sig.

| Fund | Oprindelig dokumentation | Løsning og dokumentation |
| --- | --- | --- |
| 07-01: Udokumenterede brugere og numeriske resultater | [Understøttelsesresultat](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) påstande om 30 % lavere omkostninger og 45 % bedre konsistens; [resultat for økonomi](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) påstår 40 % hurtigere implementeringer. Ingen undersøgelse, kundehenvisning, datasæt eller målemetode ledsager tallene. | **IKKE VERIFICERET**, ikke målte resultater. [README.md](README.md) identificerer nu opdigtede scenarier, bevarer deres domænelæring og angiver, hvordan resultater kan måles. Der fremsættes ingen erstatningspåstande om ydeevne. |
| 07-02: Python-fragmentet er ikke et kørbart eksempel på det officielle SDK | [Oprindelige importer og håndteringsfunktioner](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) bruger `modelcontextprotocol.create_server`, `ServerConfig`, og udefinerede applikationshåndteringer. I det rene miljø med det officielle SDK `find_spec("modelcontextprotocol")` importeret `None`; `mcp.server.mcpserver.MCPServer` uden problemer. | Erstattet med [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) og [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), baseret på [det officielle registreringseksempel](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), samt reelle stdio-tests. |
| 07-03: Sundhedsfragmentet og compliance-forsikringen mangler et kørbart grundlag | [Oprindeligt C# fragment](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) bruger `MCPHostClient`, `EncryptionLevel.Medical`, og `HIPAACompliantAuthProvider` uden en pakke/projektimplementering, og hævder derefter fuld HIPAA-compliance. | Erstattet med et kørt syntetisk værktøj til sundhedsreferencer. Klinisk nytte og compliance er fortsat **IKKE VERIFICERET**; der blev ikke foretaget nogen klinisk eller juridisk vurdering. Der hævdes ikke, at det fjernede fragment blev kompileret. |
| 07-04: Økonomifragmentet mangler en kørbar implementering | [Oprindeligt Java-fragment](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) henviser til `org.mcp`, `SOCCompliantAccessControl`, og applikationsspecifikke udbydere uden kildekode eller buildmanifest. | Erstattet med afgrænset decimalregning via MCP. Tests dækker et kendt resultat, nul/fulde sandsynligheder og genopretning, maksimal eksponering, afrunding til halve cent og ugyldigt input. Java-kompilering af det gamle fragment er **IKKE VERIFICERET**; der fandtes intet komplet Java-projekt i dette modul. |
| 07-05: Rekonstruerede Playwright- og Azure-eksempler er ikke kørbare implementeringer fra udgiverne | [Den oprindelige browserkode](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) bruger `createServer` fra `modelcontextprotocol`; [Azure-afsnittet](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) beskriver administreret hosting og en `mcp.microsoft.com/v1` brugerdefineret ressource uden en implementering. | Erstattet med links til udgiverkilder og konkrete forsøgsafgrænsninger. Kilden til [Playwright](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) identificerer den faktiske pakke. Kilden til [Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) skelner mellem tjenesteværktøjer og fjernhosting. Ingen af de eksterne implementeringer blev kørt. |
| 07-06: Installationsvejledningen indeholder uoverensstemmende pakker og forældede værtsinstruktioner | [Den oprindelige leverandørvejledning](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) sender VS Code-konfigurationen til `settings.json`; linje 278, 319 og 338 indlejrer gamle MarkItDown-, Playwright- og Dev Box-pakkenavne. | [Den reviderede vejledning](microsoft-mcp-servers.md) linker til aktuel værtsvejledning og fastlåst dokumentation fra udgiverne. De korrekte, dokumenterede identiteter er Python `markitdown-mcp`, npm `@playwright/mcp`og den i mappen anførte `@microsoft/devbox-mcp`. Installation er fortsat **IKKE VERIFICERET**; fastlåste etklikskommandoer blev fjernet i stedet for stiltiende at blive erstattet. |
| 07-07: Den gamle Foundry-kommando er ikke vejledning til den aktuelle tjeneste | [Den oprindelige Foundry-opsætning](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) installerer den eksperimentelle Git-baserede implementering. | Den [meddelelse fra udgiveren](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) markerer udtrykkeligt disse oplysninger som forældede og henviser læserne til en fjernforhåndsvisning. Vejledningen bevarer nu denne skelnen. Tilgængelighed af forhåndsvisningen og protokolunderstøttelse er fortsat **IKKE VERIFICERET**. |
| 07-08: Beskrivelser af eksterne servere overdriver kompatibilitet og resultater | [Den oprindelige oversigt](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) hævder effekt i den virkelige verden uden målinger; [browseranekdoten](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) påstår, at en genereret test bestod ved første kørsel, uden et kørbart artefakt. | Hver ekstern integration har nu en udtrykkelig **IKKE VERIFICERET** protokol-/og udførelsesafgrænsning. Kildebeskrivelser er ikke opdagelsesresultater, sikkerhedscertificeringer eller dokumentation for målt produktivitet. Den utilgængelige SQL-bloghenvisning og udokumenterede anekdoter blev fjernet. |

Dette er fund vedrørende dokumentation og reproducerbarhed af eksempler. Denne registrering
offentliggør ikke private oplysninger om sårbarheder og hævder ikke at være en udtømmende
sikkerhedsvurdering.

## Kilder og versionskontroller

Den [seneste specifikations-URL](https://modelcontextprotocol.io/specification/latest)
omdirigerede til `2026-07-28.md` under denne gennemgang. Den
[versionsbestemte ændringslog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
definerer tilstandsløse forespørgsler, opdagelse, resultatmetadata, cachefelter og
ændringer i fejlkoder, som testene anvender.

Det officielle Python-SDK-tag `v2.3.0` blev opløst via GitHubs Git-reference-API
til commit `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
Den installerede pakke rapporterede version `2.3.0`. Kildelinks til registrering, prompts,
opdagelse og adoption findes i [eksemplets README](samples/python/README.md).
Domænefixtures og formlen er oprindelig undervisningskode.

Beskrivelser af eksterne funktioner blev kontrolleret mod følgende udgiverkilder:

| Udgiverens repository | Gennemgået revision | Kilde |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [Mappe](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) og [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [Meddelelse om udfasning](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Beskrivelserne af Dev Box, SQL og Microsoft 365 Agents Toolkit tilskrives
Microsofts mappe, ikke en undersøgelse af deres implementeringer.
Der hævdes ikke, at nogen af de ti eksterne integrationer er blevet kørt.

## Genskab de lokale kontroller

Fra repository-roden i PowerShell:

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

I den registrerede kørsel blev det virtuelle miljø placeret i sessionens artefakt-
lager i stedet for at blive indsendt til repository'et. Kommandoerne brugte
den absolutte sti til Python-eksekveringsfilen i dette miljø; versionen med relative stier ovenfor er
den tilsvarende arbejdsgang for bidragydere.

| Kontrol | Observeret resultat |
| --- | --- |
| Kørselstid | Windows x64, CPython `3.13.17` |
| Gendannelse af rene afhængigheder | Afslutningskode 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Afslutningskode 0; `No broken requirements found.` |
| Python-kompilering | Afslutningskode 0 |
| Pytest | Afslutningskode 0; `9 passed` |
| Dokumenteret klient | Afslutningskode 0; observerede felter nedenfor |
| Markdown-lint | Afslutningskode 0; CLI `0.24.2`, motor `0.42.2` |

Observerede klientfelter (uddrag, ikke hele outputtet):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

De [integrationstests](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) fastslår:

- Faktisk opdagelse fra serveren med deaktiveret caching, efterfulgt af typede
  funktionskontroller, værktøjer, ressourcer og prompts.
- Begge supportemner og markører for menneskelig gennemgang, den faste sundhedsfixture,
  og `"12.00"` resultatet for forventet tab.
- Fem finansielle grænsetilfælde, herunder nul/grænser for samlet tab, maksimal
  eksponering og afrunding med halv-op-adfærd ved en halv cent.
- Udtrykkelige fejl for ukendte/manglende fixtureargumenter og fjorten ugyldige
  finansielle værdier, herunder ikke-endelige, negative, uden for intervallet,
  for høj præcision, forkert type, videnskabelig notation og efterfølgende linjeskift.
- JSON-RPC ved manglende ressource `-32602`.
- Den komplette dokumenterede klient som separat proces.
- Rå stdio-opdagelse og lister **uden initialisering**, påkrævede resultat
  og cachefelter, serverens identitetsmetadata samt version, der ikke understøttes `-32022`.

De rå forespørgsler er uafhængige af serialiseringen i klienten på højt niveau.
Dette er ikke en udtømmende test af protokolkonformitet.

## Uafhængig kontrol med Inspector CLI

Den 2026-12-03 rapporterede den officielle Inspector CLI version `2.17.0` og
viste og kaldte med succes den nye servers værktøjer i **moderne** tilstand.
Det skrivebeskyttede kildecheckout blev verificeret ved
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js rapporterede `v26.14.0`. Dette er dokumentation for den **CLI, der er bygget fra kildekoden,**,
ikke den publicerede npm-pakke, browsergrænsefladen eller en revision af Inspector-træet.

Begge kald afsluttedes med kode nul. `tools/list` returnerede tre værktøjer:
`lookup_support_article`, `get_training_case`, og `estimate_demo_expected_loss`.
Kald af `estimate_demo_expected_loss` returnerede `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, og `formula_version="demo-el-v1"`.

Kommandoerne nedenfor bruger det samme Python-miljø som ovenfor. Angiv `$node` til
Node-eksekveringsfilen, `$inspector` til kildekodebygningens
`clients\cli\build\index.js`, og `$artifacts` til en eksisterende privat midlertidig
mappe, der indeholder `inspector-client.json` med `{}`. Konfiguration og tilstand forbliver
i den midlertidige mappe, ikke i en anden brugers Inspector-konfiguration.

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` bevarer decimalinput som strenge i stedet for at være afhængig af
nøgle-/værdikonvertering. Hver kommando starter sin egen stdio-serverproces.
Den registrerede kørsel gemte de fuldstændige JSON-resultatfiler samt de tilsvarende
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, og
`module07-inspector-loss.stderr.log` i sessionens artefaktlager. De fortolkede
resultater blev kontrolleret for præcis tre værktøjer og et vellykket, syntetisk
resultat for forventet tab på `"12.00"`.

Dette tilføjer dokumentation på tværs af klienter, men kun for den lokale server. Det verificerer ikke
eksterne integrationer, HTTP, brugergrænsefladearbejdsgange eller fuld protokolkonformitet.

## Begrænsninger og løbende validering

**IKKE VERIFICERET:** HTTP-transport og headere, OAuth-godkendelse/til fjernadgang, cloud-
implementering, browserarbejdsgange, EHR-/databaseintegrationer, udbyderkald,
klinisk effektivitet, gyldigheden af risikomodeller, compliance, revisioner af eksterne servere,
kørsel uden for Windows samt andre runtimeversioner end CPython
`3.13.17`. Ingen af disse forhold var påkrævet af eller afprøvet i de lokale fixturetests.

Afhængighederne er fastlåst til direkte versionsnumre, ikke i en fuldstændig transitiv låsefil.
Fremtidig tilgængelighed af pakker og fremtidige rene gendannelser kræver ny dokumentation.
At disse kontroller består, fastslår ikke fremtidig aktualitet eller sikkerhed.

Valideringsaftalen består af `requirements-test.txt`, pytest-
kommandoen ovenfor og den dokumenterede klientkommando. Den blev leveret til
den koordinerende ejer af rod-CI; denne ændring, der kun omfatter modulet, redigerer ikke rodens arbejdsgange
og hævder ikke, at disse arbejdsgange er blevet kørt.

Engelske ændringer, der kræver normal automatisk genoversættelse:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, og
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
Ingen filer under `translations/` eller `translated_images/` blev ændret.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->