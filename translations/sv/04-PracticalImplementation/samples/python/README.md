# Praktisk Python-server och klient

Den här lektionen följer [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Använd CPython `3.13.17`, det officiella `mcp` SDK:t `2.3.0`och pytest `9.2.0`.
Det här är ett alternativ i den [praktiska implementeringslektionen](../../README.md):
Avsätt 60–120 minuter för lektionen, exklusive installation och nedladdningar. Du
bör vara bekväm med att köra Python och förstå verktyg och resurser.
Du kör klienten, följer ett verktygsanrop och skiljer en prompt från ett
modellsvar.
Ett SDK är ett bibliotek för att bygga en MCP-applikation. En resursmall
beskriver en familj av resursadresser, till exempel `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) exponerar följande funktioner:

| Typ | Namn eller URI | Syfte |
| --- | --- | --- |
| Verktyg | `completion` | Returnera ett simulerat svar från `demo-model` |
| Verktyg | `add` | Lägg ihop två heltal |
| Resurs | `models://` | Beskriv den lokala demonstrationsmodellen |
| Resursmall | `greeting://{name}` | Returnera en personlig hälsning |
| Prompt | `review_code` | Skapa en prompt för kodgranskning |

Ingen modellleverantör kontaktas. Temperatur- och tokenparametrar är
illustrativa indata, inte bevis på faktisk modellgenerering eller användning.
Token är textdelar som används av en modell; temperatur påverkar vanligtvis
hur varierade modellens svar är. Ingen av inställningarna ändrar den här simuleringen.

## Installera och kör

Från den här katalogen, med mål-Python-tolken:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) startar och stänger sin egen serverunderprocess med hjälp av
samma Python-tolk. Starta inte en annan server i en separat terminal.
Den skriver ut JSON med den upptäckta versionen, verktygsnamnen, summan, `12`,
en simulerad komplettering, modellbeskrivningen, hälsningen och granskningsprompten.
Hitta till exempel `"sum": "12"` och `"greeting": "Hello, MCP Explorer!"`.

Om aktiveringen blockeras kör du
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
kör sedan `.\.venv\Scripts\python.exe client.py` utan att aktivera. Använd
samma tolk för testerna nedan. Om en import misslyckas kontrollerar du att
installationen lyckades för tolken som kör klienten.

**Begränsning i Windows:** Upptäckten nådde tidsgränsen under testning med Python
`3.13.14` och `mcp` `2.3.0`. Inställningen ovan gör att klienten inte buffrar utdata, men
SDK:t vidarebefordrar inte `PYTHONUNBUFFERED` till serverunderprocessen. Om du vill att
den processen inte ska buffra utdata konfigurerar du uttryckligen `env={"PYTHONUNBUFFERED": "1"}` i
`StdioServerParameters` eller lägger till `-u` före serverskriptet i dess Python-
argument. Ingen av ändringarna är en verifierad lösning på tidsgränsproblemen vid sidnumrering.

Om en annan stdio-klient ska kunna starta servern konfigurerar du `python server.py`.
Om du startar det kommandot direkt väntar det på MCP-meddelanden via standard-
indata/utdata (stdio). Serverloggar skrivs till standardfelströmmen (stderr), aldrig till
standardutdata (stdout), som innehåller protokollmeddelanden. Det finns ingen fjärr-
lyssnare eller OAuth i det här exemplet. OAuth är ett ramverk för att ge åtkomst till
tjänster.

## Förstå upptäckt med det aktuella protokollet

Med upptäckt kan en klient ta reda på vad servern stöder. Klienten väljer
`mode="2026-07-28"` så att den inte i tysthet kan använda en äldre
version. I SDK:t `2.3.0`förifylls ett lokalt upptäcktsresultat också när en version väljs
Resultat. Att anropa `session.discover()` ensamt kan returnera det sparade resultatet
utan att fråga servern. För att kontrollera den faktiska servern skickar klienten
`session.send_discover`validerar svaret och kontrollerar den erbjudna versionen,
och använder sedan det svaret.

Efterföljande begäranden innehåller protokollversionen och klientmetadata,
information som identifierar klienten. Det finns inget `initialize` /
`notifications/initialized` utbyte i det här moderna flödet.

## Kör testerna

```powershell
python -m pytest -q tests
```

De fem kontrollerna startar riktiga SDK-servrar, testar alla funktioner, avvisar
modeller som inte stöds och felaktiga argument, kör båda dokumenterade klienterna
och verifierar metadata för råa stdio-resultat samt fel för versioner som inte stöds.
Testsviten omfattar även
[servern och klienten för sidnumrering](../../pagination/README.md), inklusive alla
sidor, inaktuella och ogiltiga markörer samt saknade resurser.

## Granska servern

Följ [installationsanvisningarna för Inspector CLI](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Låt den virtuella miljön vara aktiv så att Inspector startar samma tolk
och installerade SDK.

## Kontrollera och fortsätt

Hitta `add` i [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) och dess anrop i [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
Varför är inte `review_code` i sig en kodgranskning? Den returnerar en prompt; den
anropar inte en modell.

Klienten upptäcker servern och använder dess verktyg, resurser och prompt.
Kompletteringssvaret är simulerat, inte genererat av en modell. Gå tillbaka till
övningen i [lektionen](../../README.md#exercise) eller prova
[sidnumrering](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->