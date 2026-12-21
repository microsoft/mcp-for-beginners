# Første MCP-server i Python

Denne lektion følger [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Byg en lokal server, der tilbyder regneværktøjer og en hilsningsressource.
Serveren bruger standardinput og standardoutput (stdio) til at udveksle strukturerede
JSON-RPC-meddelelser med en klient.

## Det lærer du

Start en stdio-server, og forbind en klient til dens værktøjer og ressource.

## Forudsætninger

Brug CPython **3.13.17** og det officielle Python-SDK **mcp==2.3.0**.

## Opsætning og kørsel

Opret og aktivér et virtuelt miljø fra denne mappe:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

På macOS eller Linux aktiveres det med `source .venv/bin/activate` i stedet.
Serveren venter på JSON-RPC på stdin; det er forventet, at terminalen er inaktiv.
Tryk på Ctrl+C for at stoppe den. Åbn en anden terminal for at prøve eksemplet på klienten,
aktivér det samme virtuelle miljø, og kør følgende fra denne mappe:

```sh
python ../../../02-client/client_example_python.py
```

Klienten starter sin egen server, finder den og kalder `add` og `subtract`,
og læser `greeting://World`. Dens output indeholder resultater `8` og `6` og
hilsenen `Hello, World!`. Den finder serverstien uafhængigt af din
aktuelle mappe. Stop den første server separat, når du er færdig.

## Det lærer du

`MCPServer` udleder værktøjsskemaer fra typeangivelser og registrerer en dynamisk
ressourceskabelon. Et skema beskriver de forventede input til et værktøj; en ressourceskabelon
indeholder en variabel, såsom `{name}` i `greeting://{name}`. En type
angivelse, såsom `a: int`, angiver den forventede Python-værditype. SDK'et håndterer
opdagelse, anmodningsmetadata (oplysninger, der følger med en anmodning), og fejl.
Der er ikke brug for en brugerdefineret protokolstrømsadapter eller et initialiseringshåndtryk.

Følg
[de fælles instruktioner til Python-tests](../../../tests/python/README.md).
fra rodmappen i arkivet. De tester den faktiske stdio-server, begge værktøjer, ressourceskabelonen,
ugyldige argumenter, deterministiske lister, cachetip og ikke-understøttede versioner.

Kildemønster: [officielle første trin med SDK'et](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## Fejlfinding

Hvis klienten ikke kan importere `mcp`, skal du aktivere det miljø, hvor du installerede
afhængighederne. Hvis serveren ser inaktiv ud, er det forventet, indtil en klient
sender en anmodning via stdio.

## Tjek din forståelse

Har eksemplet på klienten brug for den server, du startede i den første terminal?
Nej. Den starter sin egen serverproces.

## Opsummering

Serveren leverer regneværktøjer og en hilsningsressource via stdio.

## Næste skridt

Fortsæt med [din første klient](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->