# Eksempel på lokalt CSV-bidrag

Denne lektion er rettet mod [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mellemtrin. **Anslået tid:** 45–90 minutter, eksklusive opsætning og
download af afhængigheder.

Denne læseplanforfattede server bruger det officielle Python-SDK til at demonstrere
et nyttigt bidrag uden database, model, API-nøgle eller netværkstjeneste.
Den bruger `mcp==2.3.0` og CPython `3.13.17`. SDK'ets minimumsversion af Python
er 3.10; andre runtime-miljøer er ikke fuldt valideret til dette eksempel.

## Det skal du gøre

Kør en klient, der starter en lokal server, finder dens værktøj og beder den om at
opsummere, filtrere og konvertere CSV (kommaseparerede værdier) tekst. Skift derefter
klientens filter, og forudsig resultatet. Du skal have grundlæggende kendskab til Python, JSON,
terminalen og MCP-værktøjskald fra
[fællesskabslektionen](../../README.md).

Du skal have en lokal kopi af dette repository, CPython `3.13.17`, en terminal
og netværksadgang for at installere de fastlåste pakker. Du skal ikke bruge en konto eller API-nøgle.
Brug syntetiske data: Anbring ikke personlige eller fortrolige CSV-data i
eksempelkode, offentlige issues eller logfiler.

## Konfigurer og kør

Gå fra repository-roden til eksempelbiblioteket, og opret et isoleret
Python-miljø. Pakkeinstallationen kræver netværksadgang; det gør det ikke at køre
eksemplet.

I Windows PowerShell, med den valgte CPython på `PATH`:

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

Kontrollér versionsoutputtet, før du fortsætter. Testene og klienten er kørt på
Linux med CPython `3.13.17`. De præcise trin til at oprette et nyt virtuelt miljø og bruge
CPython `3.13.17` på macOS og Windows er **IKKE VERIFICERET** fordi de ikke er blevet
kørt. På Windows med CPython `3.13.14`opstod der lejlighedsvise timeouts under opdagelse og
nedlukning; det er ikke nødvendigvis tegn på en fejl i opsætningen.
Hvis du kun skal bruge runtime-miljøet, skal du i stedet installere `requirements.txt` ; testkommandoen
kræver `requirements-test.txt`.

Klienten starter `csv_server.py` med den samme fortolker, sender faktiske
`server/discover`, kontrollerer og overtager resultatet, viser værktøjet og kalder alle
tre handlinger. Den fastlåser en moderne revision; den falder ikke tilbage til et
ældre initialiseringshandshake. Fejl videreføres i stedet for at blive udskrevet
som vellykkede resultater. Serveren skriver kun protokolmeddelelser til stdout;
SDK-diagnostik sendes til stderr.

JSON-outputtet indeholder `protocol: "2026-07-28"`, et værktøj med navnet
`csv_processor`, et resumé med `rowCount: 2`, et filter, der returnerer Grace i
New York samt to konverterede poster. `supported_versions` er den faktiske
liste, som serveren annoncerer, ikke en hardkodet forventning om, at den kun understøtter
én revision.

## Prøv et andet filter

1. Åbn `client.py` i et tekstredigeringsprogram. Find `filter_value="York"` og skift
   `York` til `London`. Gem filen.
2. Kør klienten igen fra eksempelbiblioteket med den samme fortolker:
   `.\.venv\Scripts\python.exe client.py` i PowerShell eller
   `.venv/bin/python client.py` på macOS/Linux.
3. I `results.filter`skal du forvente, at `filteredRowCount` er `1` og `data` er
   indeholde Ada i London i stedet for Grace i New York. Resuméet og
   konverteringen indeholder stadig begge poster.
4. Skift `London` tilbage til `York` og gem. Kør klienten og testene igen for at
   gendanne og kontrollere det oprindelige eksempel.

Hvorfor matchede filteret London? Det kontrollerer, om filterværdien forekommer
som en literal, der skelner mellem store og små bogstaver, i feltet `city` .

## Fejlfinding

- **Python-versionen er forkert, eller kommandoen blev ikke fundet:** installer CPython
  `3.13.17` og sørg for, at den versionsspecifikke fortolker er i terminalens søgesti.
  Opret det virtuelle miljø igen med den pågældende fortolker.
- **Pakkeinstallationen mislykkes:** kontrollér netværksadgangen, og kør installationskommandoen igen
  fra denne mappe. Testafhængighederne installerer også SDK'et.
- **`No module named mcp` eller `pytest`:** brug det virtuelle miljøs Python
  vist ovenfor, og installér `requirements-test.txt` i det pågældende miljø.
- **`server/discover` får timeout:** bekræft, at det virtuelle miljø bruger den
  dokumenterede Python-version og de dokumenterede afhængigheder, og prøv derefter igen. Klienten venter
  ti sekunder på et svar; en langsom opstart af serveren kan overskride grænsen.
- **En fejl om CSV-headers eller rækkebredde:** brug entydige, ikke-tomme headers
  og det samme antal felter i hver række. Se begrænsningerne nedenfor.
- **Klienten eller testene mislykkes efter filtereksperimentet:** gendan `York` i
  `client.py`; testen af den dokumenterede klient forventer det oprindelige eksempel.

## Værktøjskontrakt

Alle kald kræver `csv_data` (CSV-tekst) og `operation`.

| Handling | Yderligere argumenter | Struktureret resultat |
| --- | --- | --- |
| `summary` | Ingen | Kolonner, antal, de første fem eksempelrækker |
| `filter` | `filter_column`, `filter_value` | Antal og matchende poster |
| `convert` | Ingen | `columns`, `rowCount`, alle rækker i `data` |

Resuméfelterne er `columns`, `columnCount`, `rowCount`, og `sampleRows`.
Filterfelterne er `originalRowCount`, `filteredRowCount`, og `data`.

Filtrering er et match med en **literal delstreng** , der skelner mellem store og små bogstaver, ikke et regulært
udtryk. En tom filterværdi matcher alle rækker. Filterargumenter ved en anden handling er fejl. Konvertering bevarer værdier som strenge,
herunder identifikatorer som
. En CSV-fil, der kun indeholder en header, er gyldig og returnerer `"001"`ingen datarækker.
Serveren accepterer højst 16.384 UTF-8-bytes, 100 datarækker og 32 kolonner.

Headers skal være ikke-tomme og entydige, og hver post skal have samme bredde som headeren.
Citerede kommaer og linjeskift understøttes. Tomme poster uden felter
afvises som uoverensstemmelser i bredden. Manglende input, ikke-understøttede handlinger,
ugyldig CSV og overskredne grænser resulterer i synlige værktøjsfejlresultater.
Serveren accepterer ikke URL'er, åbner ikke filer, evaluerer ikke formler og udleder ikke

numeriske datatyper. Konvertering returnerer JSON-kompatible poster; den
eksporterer ikke et regneark. Dette er begrænsninger på applikationsniveau, ikke transportniveauets
begrænsninger for meddelelsesstørrelse eller hastighed. En vært bør stadig begrænse indgående meddelelser,
samtidighed og de samlede procesressourcer. Denne lokale øvelse
demonstrerer ikke fjernimplementering via HTTP, godkendelse, offentliggørelse i et register
eller integration med værtens brugergrænseflade.
Test

## afprøver det installerede officielle SDK med ægte underprocessers

`python -m pytest -q` stdio, ikke en simuleret transport. Den dækker opdagelse, det genererede inputskema,
alle tre handlinger, literal filtrering, citerede felter, bevarede
strengværdier, tomme resultater, ugyldigt input, præcise grænser og overtrædelser af grænser,
samt den dokumenterede klient. En rå-wire-test verificerer moderne
metadata, komplette resultatomslag og afvisning af ikke-understøttede versioner
uden at sende
Der er ikke noget kompilerings- `initialize`.

eller byggetrin for disse Python-kildefiler. Installation,/importer, test og en klientkørsel fra start til slut er de relevante eksekverbare
kontroller; dette er ikke en bygning af en pakke til distribution.
Referencer

## CSV-adfærden er læseplankode, ikke et indbygget MCP-standardbibliotek.

Se følgende for at udforske de SDK-API'er, der bruges her:
— typeskemaer udledt fra typer og det officielle pakkenavn.

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`— registrering af værktøjer og betjening via stdio.
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  — synlige fejl på applikationsniveau.
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` — fastlåst klienttilstand og typet opdagelse
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  — liste/— kaldresultater./og
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` Protokolreference: `adopt`.

MCP-versionering og kompatibilitet
[Vigtige pointer](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## Klienten finder et lokalt værktøj og kalder det med CSV-tekst. Serveren

returnerer strukturerede resultater, bevarer strenge og afviser ugyldigt input.
Næste skridt

## Gå tilbage til

fællesskabslektionen [, eller fortsæt til](../../README.md)Lektioner fra den tidlige anvendelse
[Lektioner fra den tidlige anvendelse](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->