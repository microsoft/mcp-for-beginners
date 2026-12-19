# Validatiebewijs voor module 07

**Gecontroleerd:** 2026-12-03. **Bereik:** Engelse bron en het nieuwe lokale Python-
voorbeeld met `07-LessonsfromEarlyAdoption` alleen. Dit verslag certificeert niet
andere modules, vertaalde kopieën, externe servers of productie-implementaties.

## Resultaat

De vervangende Python-server en -client werken met het officiële
`mcp==2.3.0` pakket. **Negen integratietests zijn geslaagd** na het herstellen van de
vastgepinde directe afhankelijkheden in een schone omgeving. Ze testen daadwerkelijke
stdio-subprocessen en onbewerkte moderne aanvragen, niet een nagebootste SDK.

De drie bedrijfsscenario's zijn illustratief. Eerder beweerde klantresultaten
en nalevingsgaranties werden niet onderbouwd door bewijs in de
artikelen en zijn verwijderd. Werkelijke klantresultaten blijven **ONVERIFIEERD**.

## Bewijs voor bevindingen en vervangingen

De links naar de oorspronkelijke bronnen hieronder zijn vastgepind op de beoordeelde basisversie,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`, niet op een branch die voortdurend verandert.

| Bevinding | Oorspronkelijk bewijs | Oplossing en bewijs |
| --- | --- | --- |
| 07-01: Niet-onderbouwde gebruikers en numerieke resultaten | [Ondersteuningsresultaat](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) claims een kostenverlaging van 30% en 45% meer consistentie; [financieel resultaat](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) claimt 40% snellere implementaties. Bij die cijfers worden geen onderzoek, klantvermelding, dataset of meetmethode gegeven. | **ONVERIFIEERD**, geen gemeten resultaten. [README.md](README.md) benoemt nu de verzonnen scenario's, behoudt de lessen voor het domein en beschrijft hoe resultaten gemeten zouden kunnen worden. Er worden geen vervangende prestatiecijfers gepresenteerd. |
| 07-02: Python-fragment is geen uitvoerbaar voorbeeld met de officiële SDK | [De oorspronkelijke imports en handlers](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) gebruiken `modelcontextprotocol.create_server`, `ServerConfig`, en niet-gedefinieerde toepassingshandlers. In de schone omgeving met de officiële SDK werd `find_spec("modelcontextprotocol")` met succes `None`; `mcp.server.mcpserver.MCPServer` geïmporteerd. | Vervangen door [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) en [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), gebaseerd op het [officiële registratievoorbeeld](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), plus echte stdio-tests. |
| 07-03: Zorgfragment en nalevingsgarantie hebben geen uitvoerbare basis | [Het oorspronkelijke C-# fragment](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) gebruikt `MCPHostClient`, `EncryptionLevel.Medical`, en `HIPAACompliantAuthProvider` zonder een pakketimplementatie/van het project, en beweert vervolgens volledige HIPAA-naleving. | Vervangen door een uitgevoerde synthetische tool voor zorgreferenties. Klinische bruikbaarheid en naleving blijven **ONVERIFIEERD**; er is geen klinische of juridische beoordeling uitgevoerd. Er wordt niet beweerd dat het verwijderde fragment is gecompileerd. |
| 07-04: Financieel fragment heeft geen uitvoerbare implementatie | [Het oorspronkelijke Java-fragment](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) verwijst naar `org.mcp`, `SOCCompliantAccessControl`, en toepassingsspecifieke providers zonder broncode of buildmanifest. | Vervangen door begrensde decimale rekenkunde via MCP. Tests omvatten een bekend resultaat, nul/volledige kansen en herstel, maximale blootstelling, afronding op een halve cent en ongeldige invoer. Java-compilatie van het oude fragment is **ONVERIFIEERD**; er bestond geen volledig Java-project in deze module. |
| 07-05: Gereconstrueerde Playwright- en Azure-voorbeelden zijn geen uitvoerbare implementaties van uitgevers | [De oorspronkelijke browsercode](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) gebruikt `createServer` uit de sectie over `modelcontextprotocol`; [Azure](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) beschrijft gehoste beheerde services en een `mcp.microsoft.com/v1` aangepaste resource zonder implementatie. | Vervangen door links naar bronnen van de uitgevers en concrete grenzen voor experimenten. De [Playwright-bron](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) vermeldt het daadwerkelijke pakket. De [Azure-bron](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) maakt onderscheid tussen servicetools en externe hosting. Geen van beide externe implementaties is uitgevoerd. |
| 07-06: Installatie-instructies bevatten niet-overeenkomende pakketten en verouderde hostrichtlijnen | [De oorspronkelijke handleiding van de leverancier](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) verwijst VS Code-configuratie naar `settings.json`; regels 278, 319 en 338 bevatten oude pakketnamen voor MarkItDown, Playwright en Dev Box. | [De herziene handleiding](microsoft-mcp-servers.md) linkt naar actuele hostrichtlijnen en vastgepind bewijs van de uitgever. De juiste gedocumenteerde namen zijn Python `markitdown-mcp`, npm `@playwright/mcp`en de in de directory vermelde `@microsoft/devbox-mcp`. Installatie blijft **ONVERIFIEERD**; niet-vastgepinde installatiecommando's met één klik zijn verwijderd in plaats van stilzwijgend vervangen. |
| 07-07: Oude Foundry-opdracht is geen richtlijn voor de huidige service | [De oorspronkelijke Foundry-installatie](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) installeert de experimentele Git-gebaseerde implementatie. | De [melding van de uitgever](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) bestempelt die informatie uitdrukkelijk als verouderd en verwijst lezers naar een externe preview. De handleiding behoudt dat onderscheid nu. Beschikbaarheid van de preview en protocolondersteuning blijven **ONVERIFIEERD**. |
| 07-08: Beschrijvingen van externe servers overdrijven compatibiliteit en resultaten | [Het oorspronkelijke overzicht](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) beweert impact in de praktijk zonder metingen; [de browseranekdote](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) beweert dat een gegenereerde test bij de eerste uitvoering slaagde, zonder uitvoerbaar artefact. | Elke externe integratie heeft nu een expliciete **ONVERIFIEERD** protocol-/uitvoeringsgrens. Beschrijvingen van bronnen zijn geen ontdekkingsresultaten, beveiligingscertificeringen of gemeten bewijs van productiviteit. De niet-beschikbare SQL-blogvermelding en niet-onderbouwde anekdotes zijn verwijderd. |

Dit zijn bevindingen over documentatie en reproduceerbaarheid van voorbeelden. Dit verslag
publiceert geen privé-informatie over kwetsbaarheden en claimt geen uitputtende
beveiligingsbeoordeling.

## Bronnen en versiecontroles

De [URL van de meest recente specificatie](https://modelcontextprotocol.io/specification/latest)
verwees tijdens deze beoordeling door naar `2026-07-28.md` . De
[versiegebonden changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
beschrijft stateloze aanvragen, ontdekking, resultaatmetadata, cachevelden en
wijzigingen in foutcodes die door de tests zijn gebruikt.

De officiële Python-SDK-tag `v2.3.0` werd via GitHub's Git Reference API herleid
tot commit `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
Het geïnstalleerde pakket gaf versie `2.3.0`aan. Registratie-, prompt-,
ontdekkings- en adoptiebronlinks staan in de [README van het voorbeeld](samples/python/README.md).
De domeinfixtures en formule zijn originele voorbeeldcode.

Beschrijvingen van externe mogelijkheden zijn gecontroleerd aan de hand van deze bronnen van uitgevers:

| Repository van uitgever | Beoordeelde revisie | Bron |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [Directory](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) en [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [Beëindigingsmelding](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Beschrijvingen van Dev Box, SQL en Microsoft 365 Agents Toolkit zijn toegeschreven aan
de Microsoft-directory, niet aan een onderzoek van hun implementaties.
Er wordt niet beweerd dat een van de tien externe integraties is uitgevoerd.

## De lokale controles reproduceren

Voer dit vanuit de hoofdmap van de repository uit in PowerShell:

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

In de vastgelegde uitvoering werd de virtuele omgeving opgeslagen in de sessieartefacten
in plaats van toegevoegd aan de repository. De opdrachten gebruikten het absolute pad naar de Python-uitvoerbare toepassing van die
omgeving; de relatieve-padversie hierboven is
de equivalente workflow voor bijdragers.

| Controle | Waargenomen resultaat |
| --- | --- |
| Runtime | Windows x64, CPython `3.13.17` |
| Afhankelijkheden in een schone omgeving herstellen | Afsluitcode 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Afsluitcode 0; `No broken requirements found.` |
| Python-compilatie | Afsluitcode 0 |
| Pytest | Afsluitcode 0; `9 passed` |
| Gedocumenteerde client | Afsluitcode 0; waargenomen velden hieronder |
| Markdown-lint | Afsluitcode 0; CLI `0.24.2`, engine `0.42.2` |

Waargenomen clientvelden (fragment, niet de volledige uitvoer):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

De [integratietests](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) tonen het volgende aan:

- Daadwerkelijke ontdekking van de server met caching uitgeschakeld, gevolgd door getypeerde
  controles van mogelijkheden, tools, resources en prompts.
- Beide ondersteuningsthema's en markeringen voor menselijke controle, de vaste zorgfixture,
  en het `"12.00"` verwachte-verliesresultaat.
- Vijf financiële grensgevallen, waaronder nul/grenzen voor volledig verlies, maximale
  blootstelling en afronding volgens half-omhoog bij een halve cent.
- Expliciete fouten voor onbekende/ontbrekende fixtureargumenten en veertien ongeldige
  financiële waarden, waaronder niet-eindige, negatieve en buiten het bereik vallende waarden,
  overprecisie, onjuist type, wetenschappelijke notatie en een afsluitende newline.
- JSON-RPC voor ontbrekende resources `-32602`.
- De volledige gedocumenteerde client als afzonderlijk proces.
- Onbewerkte stdio-ontdekking en -overzichten **zonder initialisatie**, vereiste resultaat-
  en cachevelden, metadata voor serveridentiteit en niet-ondersteunde versies `-32022`.

De onbewerkte aanvragen zijn onafhankelijk van de serialisatie door de client op hoog niveau.
Dit is geen uitputtende test van protocolconformiteit.

## Onafhankelijke controle met Inspector CLI

Op 2026-12-03 gaf de officiële Inspector CLI versie `2.17.0` aan en
gaf met succes een overzicht van de tools van de nieuwe server en riep deze aan in **moderne** modus.
De alleen-lezen broncodecheckout is gecontroleerd op
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js gaf `v26.14.0`aan. Dit is bewijs voor die **uit broncode gebouwde CLI,**,
niet voor het gepubliceerde npm-pakket, de browserinterface of een audit van de Inspector-codeboom.

Beide aanroepen eindigden met afsluitcode nul. `tools/list` gaf drie tools terug:
`lookup_support_article`, `get_training_case`, en `estimate_demo_expected_loss`.
Aanroepen van `estimate_demo_expected_loss` gaven terug `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, en `formula_version="demo-el-v1"`.

De onderstaande opdrachten gebruiken dezelfde Python-omgeving als hierboven. Stel `$node` in op het
Node-uitvoerbare bestand, `$inspector` op de
`clients\cli\build\index.js`van de broncodebuild, en `$artifacts` op een bestaande privé-
map met `inspector-client.json` met `{}`. Configuratie en status blijven
in die tijdelijke map, niet in de Inspector-configuratie van een andere gebruiker.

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

`--tool-args-json` behoudt decimale invoer als tekenreeksen in plaats van te vertrouwen op
sleutel-/waardecoercie. Elke opdracht start een eigen stdio-serverproces.
De vastgelegde uitvoering bewaarde de volledige JSON-resultaatbestanden plus de bijbehorende
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, en
`module07-inspector-loss.stderr.log` in de sessieartefacten. De geparseerde
resultaten zijn gecontroleerd op exact drie tools en een succesvol, synthetisch
verwacht-verliesresultaat van `"12.00"`.

Dit voegt bewijs van een andere client toe, uitsluitend voor de lokale server. Het verifieert geen
externe integraties, HTTP, workflows in de gebruikersinterface of volledige protocolconformiteit.

## Beperkingen en doorlopende validatie

**ONVERIFIEERD:** HTTP-transport en headers, OAuth-/autorisatie op afstand, implementatie in de cloud,
browserworkflows, EHR-/database-integraties, aanroepen van providers,
klinische doeltreffendheid, geldigheid van risicomodellen, naleving, revisies van externe servers,
uitvoering buiten Windows en runtimeversies anders dan CPython
`3.13.17`. Geen hiervan was vereist voor of getest in de lokale fixturtests.

Afhankelijkheden zijn vastgepind op directe versies; dit is geen volledig lockbestand van transitieve afhankelijkheden.
Voor toekomstige beschikbaarheid van pakketten en toekomstige schone installaties is nieuw bewijs nodig.
Het slagen voor deze controles toont geen toekomstige actualiteit of veiligheid aan.

Het validatiecontract bestaat uit `requirements-test.txt`, de pytest-
opdracht hierboven en de gedocumenteerde clientopdracht. Het is aangeleverd aan de
coördinerende eigenaar van de root-CI; deze wijziging beperkt zich tot de module en past de rootworkflows niet aan
en beweert niet dat die workflows zijn uitgevoerd.

Engelse wijzigingen die een normale automatische vertaling opnieuw vereisen:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, en
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
Er zijn geen bestanden onder `translations/` of `translated_images/` gewijzigd.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->