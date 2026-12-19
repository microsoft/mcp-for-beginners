# Modul 07 – valideringsbevis

**Kontrollert:** 2026-12-03. **Omfang:** engelsk kildekode og det nye lokale Python
eksempelet med bare `07-LessonsfromEarlyAdoption` Dette dokumentet sertifiserer ikke
andre moduler, oversatte kopier, eksterne servere eller produksjonsutrullinger.

## Resultat

Den erstattende Python-serveren og klienten kjører mot den offisielle
`mcp==2.3.0` pakken. **Ni integrasjonstester besto** etter at de direkte avhengighetene med fastlåste versjoner ble installert på nytt i et rent miljø. De tester faktiske
stdio-delprosesser og rå, moderne forespørsler, ikke en simulert SDK.
De tre forretningsscenarioene er illustrative. Tidligere påstander om kunde

resultater og samsvarsgarantier var ikke underbygget av bevis i
artiklene og er fjernet. Faktiske kundeutfall forblir
IKKE VERIFISERT **IKKE VERIFISERT**.

## Bevis for funn og erstatninger

Lenkene til originalkildene nedenfor er låst til den gjennomgåtte grunnlinjen,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`, ikke til en gren som endres over tid.

| Funn | Opprinnelig dokumentasjon | Løsning og dokumentasjon |
| --- | --- | --- |
| 07-01: Udokumenterte brukere og numeriske resultater | [Resultatpåstand](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) påstander om 30 % kostnadsreduksjon og 45 % forbedring av konsistensen; [økonomipåstand](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) påstår 40 % raskere utrullinger. Ingen studie, kundeattribusjon, datasett eller målemetode følger med tallene. | **IKKE VERIFISERT**, ikke målte resultater. [README.md](README.md) identifiserer nå oppdiktede scenarioer, bevarer læringspunktene fra domenet og beskriver hvordan resultater kan måles. Ingen erstatningstall for ytelse oppgis. |
| 07-02: Python-fragmentet er ikke et kjørbart eksempel på den offisielle SDK-en | [Opprinnelige importer og behandlere](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) bruker `modelcontextprotocol.create_server`, `ServerConfig`, og udefinerte applikasjonsbehandlere. I det rene miljøet med den offisielle SDK-en `find_spec("modelcontextprotocol")` returned `None`; `mcp.server.mcpserver.MCPServer` ble importert uten feil. | Erstattet med [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) og [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), basert på [det offisielle registreringseksempelet](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), samt reelle stdio-tester. |
| 07-03: Helsefragmentet og samsvarsgarantien mangler et kjørbart grunnlag | [Det opprinnelige C# fragmentet](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) bruker `MCPHostClient`, `EncryptionLevel.Medical`, og `HIPAACompliantAuthProvider` uten en pakke/prosjektimplementering, og hevder deretter full HIPAA-samsvar. | Erstattet med et kjørt, syntetisk verktøy for helsereferanser. Klinisk nytte og samsvar forblir **IKKE VERIFISERT**; ingen klinisk eller juridisk vurdering ble utført. Det hevdes ikke at det fjernede fragmentet ble kompilert. |
| 07-04: Økonomifragmentet mangler en kjørbar implementering | [Det opprinnelige Java-fragmentet](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) refererer til `org.mcp`, `SOCCompliantAccessControl`, og applikasjonsspesifikke leverandører uten kildekode eller byggmanifest. | Erstattet med avgrenset desimalaritmetikk over MCP. Testene dekker et kjent resultat, null/fullstendige sannsynligheter og gjenoppretting, maksimal eksponering, avrunding av halve øre og ugyldige inndata. Kompilering av den gamle Java-koden er **IKKE VERIFISERT**; det fantes ikke noe komplett Java-prosjekt i denne modulen. |
| 07-05: Rekonstruerte Playwright- og Azure-eksempler er ikke kjørbare utgiverimplementeringer | [Den opprinnelige nettleserkoden](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) bruker `createServer` fra `modelcontextprotocol`; [Azure-delen](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) presenterer administrert hosting og en `mcp.microsoft.com/v1` tilpasset ressurs uten en implementering. | Erstattet med lenker til utgiverkilder og konkrete forsøksavgrensninger. Kilden for [Playwright](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) identifiserer den faktiske pakken. Kilden for [Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) skiller mellom tjenesteverktøy og ekstern hosting. Ingen av de eksterne implementeringene ble kjørt. |
| 07-06: Oppsettsinstruksjonene inneholder pakker som ikke samsvarer, og foreldede vertsveiledninger | [Den opprinnelige leverandørveiledningen](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) sender VS Code-konfigurasjonen til `settings.json`; linje 278, 319 og 338 inneholder gamle pakkenavn for MarkItDown, Playwright og Dev Box. | [Den reviderte veiledningen](microsoft-mcp-servers.md) lenker til gjeldende veiledning for vertsmiljøer og låst utgiverdokumentasjon. Korrekte, dokumenterte identiteter er Python `markitdown-mcp`, npm `@playwright/mcp`og katalogoppførte `@microsoft/devbox-mcp`. Installasjonen forblir **IKKE VERIFISERT**; ulåste ettklikkskommandoer ble fjernet i stedet for å bli erstattet i det stille. |
| 07-07: Den gamle Foundry-kommandoen er ikke veiledning for den nåværende tjenesten | [Det opprinnelige Foundry-oppsettet](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) installerer den eksperimentelle, Git-baserte implementeringen. | Utgiverens [merknad](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) angir uttrykkelig at informasjonen er utdatert, og viser leserne til en ekstern forhåndsversjon. Veiledningen bevarer nå dette skillet. Tilgjengelighet av forhåndsversjonen og protokollstøtte forblir **IKKE VERIFISERT**. |
| 07-08: Beskrivelser av eksterne servere overdriver kompatibilitet og resultater | [Den opprinnelige oversikten](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) påstår reell effekt uten målinger; [nettleseranekdoten](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) hevder at en generert test besto på første forsøk, uten et kjørbart artefakt. | Hver eksterne integrasjon har nå en uttrykkelig **IKKE VERIFISERT** protokollmessig/kjøreavgrensning. Kildebeskrivelser er ikke resultater fra oppdagelse, sikkerhetssertifiseringer eller dokumentasjon på målt produktivitet. Den utilgjengelige tilskrivningen til SQL-bloggen og udokumenterte anekdoter ble fjernet. |

Dette er funn om dokumentasjon og reproduserbarhet for eksempler. Dette dokumentet
publiserer ikke privat sårbarhetsinformasjon og hevder ikke å være en uttømmende
sikkerhetsvurdering.

## Kilder og versjonskontroller

Den [nyeste URL-en for spesifikasjonen](https://modelcontextprotocol.io/specification/latest)
videresendte til `2026-07-28.md` under denne gjennomgangen. Den
[versjonerte endringsloggen](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
definerer tilstandsløse forespørsler, oppdagelse, resultatmetadata, hurtigbufferfelt og
endringer i feilkoder som testene bruker.

Den offisielle Python SDK-taggen `v2.3.0` ble slått opp via GitHubs API for Git-referanser
til commit `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
Den installerte pakken rapporterte versjon `2.3.0`. Kildelenker for registrering, ledetekster,
oppdagelse og innføring finnes i [eksempelets README](samples/python/README.md).
Domenetestdataene og formelen er originalt undervisningsmateriale.

Beskrivelser av eksterne funksjoner ble kontrollert mot disse utgiverkildene:

| Utgiverens repositorium | Gjennomgått revisjon | Kilde |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [Katalog](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) og [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [Avviklingsmerknad](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Beskrivelsene av Dev Box, SQL og Microsoft 365 Agents Toolkit er tilskrevet
Microsoft-katalogen, ikke en undersøkelse av implementeringene deres.
Det hevdes ikke at noen av de ti eksterne integrasjonene er kjørt.

## Gjenskap de lokale kontrollene

Fra repositoriets rotmappe i PowerShell:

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

I den registrerte kjøringen ble det virtuelle miljøet plassert i øktens artefakt
lagring i stedet for å bli lagt inn i repositoriet. Kommandoene brukte den
absolutte banen til Python-kjørbarfilen i dette miljøet; versjonen med relativ bane ovenfor er
den tilsvarende arbeidsflyten for bidragsytere.

| Kontroll | Observert resultat |
| --- | --- |
| Kjøretid | Windows x64, CPython `3.13.17` |
| Gjenoppretting av avhengigheter i et nytt miljø | Avslutningskode 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Avslutningskode 0; `No broken requirements found.` |
| Python-kompilering | Avslutningskode 0 |
| Pytest | Avslutningskode 0; `9 passed` |
| Dokumentert klient | Avslutningskode 0; observerte felt nedenfor |
| Markdown-lint | Avslutningskode 0; CLI `0.24.2`, motor `0.42.2` |

Observerte klientfelt (utdrag, ikke hele utdataene):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

De [integrasjonstestene](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) fastslår:

- Faktisk oppdagelse fra serveren med hurtigbufring deaktivert, etterfulgt av typede
  kontroller av funksjoner, verktøy, ressurser og ledetekster.
- Begge støttetemaene og markørene for menneskelig gjennomgang, det faste helsetestdataet,
  og `"12.00"` resultatet for forventet tap.
- Fem økonomiske grensetilfeller, inkludert null/og grenser for fullt tap, maksimal
  eksponering og avrunding opp ved halve øre.
- Eksplisitte feil for ukjente/manglende argumenter for testdata og fjorten ugyldige
  økonomiske verdier, inkludert ikke-endelige, negative og verdier utenfor tillatt område,
  for høy presisjon, feil type, vitenskapelig notasjon og avsluttende linjeskift.
- JSON-RPC-feil for manglende ressurs `-32602`.
- Den fullstendige dokumenterte klienten som en separat prosess.
- Rå stdio-oppdagelse og oppføringer **uten initialisering**, påkrevd resultat
  og hurtigbufferfelt, metadata om serveridentitet og versjon som ikke støttes `-32022`.

De rå forespørslene er uavhengige av serialiseringen i klienten på høyt nivå.
Dette er ikke uttømmende testing av protokollsamsvar.

## Uavhengig kontroll med Inspector CLI

Den 2026-12-03 rapporterte den offisielle Inspector CLI versjon `2.17.0` og
listet opp og kalte den nye serverens verktøy uten feil i **moderne** modus.
Den skrivebeskyttede kildekodeutsjekkingen ble verifisert ved
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js rapporterte `v26.14.0`. Dette er dokumentasjon for den **kildebygde CLI-en,**,
ikke den publiserte npm-pakken, nettlesergrensesnittet eller en revisjon av Inspector-treet.

Begge kjøringene avsluttet med kode null. `tools/list` returnerte tre verktøy:
`lookup_support_article`, `get_training_case`, og `estimate_demo_expected_loss`.
Kall av `estimate_demo_expected_loss` returnerte `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, og `formula_version="demo-el-v1"`.

Kommandoene nedenfor bruker det samme Python-miljøet som ovenfor. Angi `$node` til
Node-kjørbarfilen, `$inspector` til kildebyggets
`clients\cli\build\index.js`og `$artifacts` til en eksisterende privat midlertidig
mappe som inneholder `inspector-client.json` med `{}`. Konfigurasjon og tilstand forblir
i den midlertidige mappen, ikke i Inspector-konfigurasjonen til en annen bruker.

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

`--tool-args-json` bevarer desimalinndata som strenger i stedet for å være avhengig av
nøkkel/verdikonvertering. Hver kommando starter sin egen stdio-serverprosess.
Den registrerte kjøringen lagret de fullstendige JSON-resultatfilene samt tilhørende
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, og
`module07-inspector-loss.stderr.log` i øktens artefaktlagring. De analyserte
resultatene ble kontrollert for nøyaktig tre verktøy og et vellykket, syntetisk
resultat for forventet tap på `"12.00"`.

Dette gir dokumentasjon på tvers av klienter for bare den lokale serveren. Det verifiserer ikke
eksterne integrasjoner, HTTP, arbeidsflyter i brukergrensesnittet eller fullt protokollsamsvar.

## Begrensninger og løpende validering

**IKKE VERIFISERT:** HTTP-transport og -headere, ekstern OAuth/autorisasjon, sky
utrulling, nettleserarbeidsflyter, EHR-/databaseintegrasjoner, leverandørkall,
klinisk effektivitet, gyldighet av risikomodeller, samsvar, revisjoner av eksterne servere,
kjøring utenfor Windows og andre kjøretidsversjoner enn CPython
`3.13.17`. Ingen av disse var påkrevd eller testet i de lokale testene med testdata.

Avhengighetene er direkte versjonslåsinger, ikke en fullstendig transitiv låsefil.
Fremtidig pakketilgjengelighet og fremtidige gjenopprettinger i rene miljøer krever nye bevis.
At disse kontrollene består, dokumenterer ikke at noe fortsatt er oppdatert eller trygt i fremtiden.

Valideringskontrakten består av `requirements-test.txt`, pytest-
kommandoen ovenfor og den dokumenterte klientkommandoen. Den ble levert til
den koordinerende eieren av rot-CI; denne endringen, som bare gjelder modulen, endrer ikke arbeidsflyter på rotnivå
og hevder ikke at disse arbeidsflytene er kjørt.

Engelske endringer som krever vanlig automatisk nyoversettelse:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, og
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
Ingen filer under `translations/` eller `translated_images/` ble endret.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->