# Abonnementer i Python

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lytt etter endringer på tavlen, hent data på nytt ved hver hendelse, og gjenopprett etter at serveren
lukker strømmen. Les [leksjonsoversikten](../../README.md) først.

## Forutsetninger og oppsett

Bruk Python 3.13.17. I denne katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

På macOS/Linux, aktiver med `source .venv/bin/activate` i stedet.
Den eneste versjonslåste avhengigheten er MCP SDK 2.3.0.

## Kjør

```powershell
python -W error client.py
```

Klienten starter `server.py` over stdio, går gjennom én
livssyklus for abonnement og skriver ut en JSON-rapport. Sammenlign den med
[forventet utdata](../../README.md#run-the-lab).

## Verifiser

```powershell
python -W error -m unittest -v test_subscriptions
```

Forvent 14 beståtte tester. De fleste kobler seg direkte til en server i prosessen.
Testen for transporttap kjører i stedet SDK-ens JSON-RPC-dispatcher over strømmer i minnet,
lukker serverens utdata uten et fullføringsresultat og åpner en
ny tilkobling. Den kontrollerer `SubscriptionLost`, ny lytting, et nytt øyeblikksbilde
etter en oversett endring, ingen avspilling av hendelser og levering av nye hendelser.
Retrytestene ruter serveren gjennom `recording_relay` fra
`wire_recorder.py`, forkaster det første `add_task` svaret og prøver på nytt med og uten
en `operation_key`.
Testen av den dokumenterte klienten kjører stdio-klienten som en `--record`underprosess med

## Ta opp en wire-sporing

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

For å ta opp en hvilken som helst stdio-server, på et hvilket som helst språk, plasserer du opptakeren foran kommandoen dens
kommando: `python wire_recorder.py --out trace.jsonl -- <server command>`.
Se [Skill lyttestrømmen fra kallstrømmen](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->