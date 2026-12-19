# Lokalt CSV-bidragseksempel

Denne leksjonen er rettet mot [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Middels. **Anslått tid:** 45–90 minutter, uten oppsett og
nedlasting av avhengigheter.

Denne serveren, skrevet for læreplanen, bruker det offisielle Python-SDK-et til å demonstrere
et nyttig bidrag uten database, modell, API-nøkkel eller nettverkstjeneste.
Den bruker `mcp==2.3.0` og CPython `3.13.17`. SDK-ets minste Python-versjon
er 3.10; andre kjøretidsmiljøer er ikke fullstendig validert for dette eksemplet.

## Hva du skal gjøre

Kjør en klient som starter en lokal server, finner verktøyet og ber det om å
oppsummere, filtrere og konvertere CSV (kommadelte verdier) tekst. Endre deretter
klientens filter og forutsi resultatet. Du trenger grunnleggende kunnskap om Python, JSON,
terminalen og MCP-verktøykall fra
[fellesskapsleksjonen](../../README.md).

Du trenger en lokal kopi av dette repositoriet, CPython `3.13.17`, en terminal
og nettverkstilgang for å installere de fastlåste pakkene. Du trenger ingen konto eller API-nøkkel.
Bruk syntetiske data: Ikke legg personlige eller konfidensielle CSV-data i
eksempelkode, offentlige saker eller logger.

## Konfigurer og kjør

Gå til eksempelkatalogen fra roten av repositoriet, og opprett et isolert
Python-miljø. Pakkeinstallasjon krever nettverkstilgang, men det gjør ikke
kjøring av eksemplet.

I Windows PowerShell, med den valgte CPython-versjonen på `PATH`:

```powershell
Set-Location 06-CommunityContributions\samples\python
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

På macOS eller Linux:

```bash
cd 06-CommunityContributions/samples/python
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

Kontroller versjonsutdataene før du fortsetter. Testene og klienten er kjørt på
Linux med CPython `3.13.17`. De nøyaktige trinnene for å opprette et nytt virtuelt miljø og
CPython `3.13.17` på macOS og Windows er **IKKE VERIFISERT** fordi de ikke har blitt
kjørt. På Windows med CPython `3.13.14`oppstod det sporadiske tidsavbrudd under verktøyoppdagelse og
avslutning; dette betyr ikke nødvendigvis at noe er feil med oppsettet.
For kun kjøretidsbruk installerer du `requirements.txt` i stedet; testkommandoen
krever `requirements-test.txt`.

Klienten starter `csv_server.py` med den samme tolken, sender faktiske
`server/discover`, kontrollerer og tar i bruk resultatet, lister opp verktøyet og kaller alle
tre operasjonene. Den låser til den moderne revisjonen; den faller ikke tilbake til en
eldre initialiseringshåndtrykk. Feil videreformidles i stedet for å bli skrevet ut
som vellykkede resultater. Serveren skriver protokollmeldinger bare til stdout;
SDK-diagnostikk går til stderr.

JSON-utdataene inneholder `protocol: "2026-07-28"`, et verktøy med navnet
`csv_processor`, en oppsummering med `rowCount: 2`, et filter som returnerer Grace i
New York og to konverterte poster. `supported_versions` er den faktiske
annonserte verktøylisten til serveren, ikke en forhåndsdefinert forventning om at den bare støtter
én revisjon.

## Prøv et annet filter

1. Åpne `client.py` i et tekstredigeringsprogram. Finn `filter_value="York"` og endre
   `York` til `London`. Lagre filen.
2. Kjør klienten på nytt fra eksempelkatalogen med den samme tolken:
   `.\.venv\Scripts\python.exe client.py` i PowerShell, eller
   `.venv/bin/python client.py` på macOS/Linux.
3. I `results.filter`forventes `filteredRowCount` å være `1` og `data` å være
   inneholde Ada i London i stedet for Grace i New York. Oppsummeringen og
   konverteringen inneholder fortsatt begge postene.
4. Endre `London` tilbake til `York` og lagre. Kjør klienten og testene på nytt for å
   gjenopprette og kontrollere det opprinnelige eksemplet.

Hvorfor samsvarte filteret med London? Det kontrollerer om filterverdien forekommer
som en literal, versalsensitiv delstreng i `city` feltet.

## Feilsøking

- **Python-versjonen er forskjellig, eller kommandoen ble ikke funnet:** Installer CPython
  `3.13.17` og sørg for at den versjonsspesifikke tolken er i terminalens søkesti.
  Opprett det virtuelle miljøet på nytt med denne tolken.
- **Pakkeinstallasjonen mislykkes:** Kontroller nettverkstilgangen, og kjør installasjons
  kommandoen på nytt fra denne katalogen. Testavhengighetene installerer også SDK-et.
- **`No module named mcp` eller `pytest`:** bruk Python fra det virtuelle miljøet
  som vist ovenfor, og installer `requirements-test.txt` i dette miljøet.
- **`server/discover` får tidsavbrudd:** Kontroller at det virtuelle miljøet bruker den
  dokumenterte Python-versjonen og avhengighetene, og prøv deretter på nytt. Klienten venter
  ti sekunder på et svar; en treg serveroppstart kan overskride denne grensen.
- **Det oppstår en feil om CSV-overskrifter eller radbredde:** Bruk unike, ikke-tomme overskrifter
  og like mange felt i hver rad. Se grensene nedenfor.
- **Klienten eller testene mislykkes etter filtereksperimentet:** Gjenopprett `York` i
  `client.py`; testen av den dokumenterte klienten forventer det opprinnelige eksemplet.

## Verktøykontrakt

Alle kall krever `csv_data` (CSV-tekst) og `operation`.

| Operasjon | Flere argumenter | Strukturert resultat |
| --- | --- | --- |
| `summary` | Ingen | Kolonner, antall, de fem første eksempelradene |
| `filter` | `filter_column`, `filter_value` | Antall og samsvarende poster |
| `convert` | Ingen | `columns`, `rowCount`, alle rader i `data` |

Oppsummeringsfeltene er `columns`, `columnCount`, `rowCount`og `sampleRows`.
Filterfeltene er `originalRowCount`, `filteredRowCount`og `data`.

Filtrering bruker samsvar med en **literal delstreng** , ikke et regulært
uttrykk. En tom filterverdi samsvarer med alle rader. Filterargumenter for
andre operasjoner gir feil. Konvertering bevarer verdier som strenger,
inkludert identifikatorer som `"001"`. En CSV-fil som bare inneholder overskrifter, er gyldig og returnerer
ingen datarader.

Serveren godtar maksimalt 16 384 UTF-8-byte, 100 datarader og 32 kolonner.
Overskrifter må være ikke-tomme og unike, og hver post må ha samme bredde som
overskriftene. Siterte kommaer og linjeskift støttes. Tomme poster uten felt
avvises fordi bredden ikke samsvarer. Manglende inndata, operasjoner som ikke støttes,
ugyldig CSV og overskridelse av grensene gir synlige feilresultater fra verktøyet.

Serveren godtar ikke URL-er, åpner ikke filer, evaluerer ikke formler og utleder ikke
numeriske datatyper. Konvertering returnerer JSON-kompatible poster; den
eksporterer ikke et regneark. Dette er grenser på applikasjonsnivå, ikke grenser for
meldingsstørrelse eller forespørselsfrekvens på transportnivå. En vert bør likevel begrense innkommende meldinger,
samtidighet og samlede prosessressurser. Denne lokale øvelsen
demonstrerer ikke ekstern HTTP-distribusjon, autentisering, publisering i registre
eller integrering med vertens brukergrensesnitt.

## Tester

`python -m pytest -q` tester det installerte offisielle SDK-et med ekte underprosesser og
stdio, ikke en simulert transport. Den dekker oppdagelse, det genererte inndataskjemaet,
alle tre operasjonene, literal filtrering, siterte felt, bevarte
strengverdier, tomme resultater, ugyldige inndata, nøyaktige grenser og brudd på grensene,
samt den dokumenterte klienten. En råprotokolltest kontrollerer moderne
metadata, komplette resultatomslag og avvisning av versjoner som ikke støttes,
uten å sende `initialize`.

Det finnes ikke noe kompilerings-/eller byggesteg for disse Python-kildefilene. Installasjon,
importer, tester og en ende-til-ende-kjøring av klienten er de relevante kjørbare
kontrollene; dette er ikke en bygging av en pakket distribusjon.

## Referanser

CSV-funksjonaliteten er læreplankode, ikke et innebygd MCP-standardbibliotek.
Se følgende for å utforske SDK-API-ene som brukes her:

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`, typeskjemaer utledet fra typer og det offisielle pakkenavnet.
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  registrering av verktøy og servering via stdio.
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` for synlige applikasjonsfeil.
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  fastlåst klientmodus og typet oppdagelse/liste/kallresultater.
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` og `adopt`.

Protokollreferanse:
[MCP-versjonering og kompatibilitet](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## Viktige poenger

Klienten finner et lokalt verktøy og kaller det med CSV-tekst. Serveren
returnerer strukturerte resultater, bevarer strenger og avviser ugyldige inndata.

## Hva nå?

Gå tilbake til [fellesskapsleksjonen](../../README.md), eller fortsett til
[Lærdommer fra tidlig bruk](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->