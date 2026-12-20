# Prenumerationer i Python

Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lyssna efter ändringar på tavlan, hämta data igen vid varje händelse och återhämta dig efter att servern
stänger strömmen. Läs [lektionens översikt](../../README.md) först.

## Förkunskaper och konfiguration

Använd Python 3.13.17. I den här katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

På macOS/Linux aktiverar du med `source .venv/bin/activate` i stället.
Den enda låsta versionen är MCP SDK 2.3.0.

## Kör

```powershell
python -W error client.py
```

Klienten startar `server.py` via stdio, går igenom en prenumerations-
livscykel och skriver ut en JSON-rapport. Jämför den med det
[förväntade resultatet](../../README.md#run-the-lab).

## Verifiera

```powershell
python -W error -m unittest -v test_subscriptions
```

Räkna med 14 godkända tester. De flesta ansluter direkt till en server i processen.
Testet för transportförlust kör i stället SDK:ns JSON-RPC-dispatcher över minnesströmmar,
stänger serverns utdata utan ett slutföranderesultat och öppnar en
ny anslutning. Det kontrollerar `SubscriptionLost`, att börja lyssna igen, en ny ögonblicksbild
efter en missad ändring, att inga händelser spelas upp igen och att nya händelser levereras.
Återförsökstesterna dirigerar servern genom `recording_relay` från
`wire_recorder.py`, släpper det första `add_task` svaret och försöker igen med och utan
en `operation_key`. Testet med den dokumenterade klienten kör stdio-klienten som en
underprocess med `--record`och kontrollerar sedan den registrerade spårningen.

## Registrera en nätverksspårning

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Om du vill registrera valfri stdio-server, oavsett språk, placerar du inspelaren framför dess
kommando: `python wire_recorder.py --out trace.jsonl -- <server command>`.
Se [Så skiljer du lyssningsströmmen från anropsströmmen](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->