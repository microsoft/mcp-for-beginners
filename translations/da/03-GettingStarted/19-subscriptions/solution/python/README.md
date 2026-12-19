# Abonnementer i Python

Denne lektion tager udgangspunkt i [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lyt efter ændringer på tavlen, hent data igen ved hver hændelse, og genopret forbindelsen, når serveren
lukker strømmen. Læs [lektionsoversigten](../../README.md) først.

## Forudsætninger og opsætning

Brug Python 3.13.17. I denne mappe:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

På macOS/skal du på Linux aktivere med `source .venv/bin/activate` i stedet.
Den eneste fastlåste afhængighed er MCP SDK 2.3.0.

## Kør

```powershell
python -W error client.py
```

Klienten starter `server.py` via stdio, gennemgår én
livscyklus for et abonnement og udskriver en JSON-rapport. Sammenlign den med det
[forventede output](../../README.md#run-the-lab).

## Bekræft

```powershell
python -W error -m unittest -v test_subscriptions
```

Forvent 14 beståede tests. De fleste opretter direkte forbindelse til en server i processen.
Testen af transporttab kører i stedet SDK'ets JSON-RPC-dispatcher over strømme i hukommelsen
lukker serverens output uden et fuldførelsesresultat og åbner en
ny forbindelse. Den kontrollerer `SubscriptionLost`, genoptaget lytning, et nyt snapshot
efter en overset ændring, ingen genafspilning af hændelser og levering af nye hændelser.
Genforsøgstestene dirigerer serveren gennem `recording_relay` fra
`wire_recorder.py`, dropper det første `add_task` svar og prøver igen med og uden
et `operation_key`. Testen af den dokumenterede klient kører stdio-klienten som en
underproces med `--record`, og kontrollerer derefter det optagede spor.

## Optag et spor på ledningen

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

For at optage en hvilken som helst stdio-server, uanset sprog, skal du placere optageren foran dens
kommando: `python wire_recorder.py --out trace.jsonl -- <server command>`.
Se [Skeln mellem lyttestrømmen og kaldstrømmen](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->