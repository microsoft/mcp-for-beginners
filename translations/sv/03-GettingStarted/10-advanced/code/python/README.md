# Registrera Python-verktyg med scheman

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kör en Python-server på låg nivå som beskriver och validerar ett verktygs argument.
Ett schema beskriver förväntade argumentnamn och typer.

## Det här lär du dig

Registrera ett verktyg med ett schema och anropa det från en MCP-klient.

## Förkunskaper

Använd CPython **3.13.17** och **mcp==2.3.0**.

## Konfigurera och kör

Från den här katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

På macOS eller Linux aktiverar du med `source .venv/bin/activate`.
Klienten startar stdio-servern på låg nivå och anropar `add(5, 3)`.
Utdata listar `add` verktyget och resultatets innehåll innehåller `8.0`.

## Vad du lär dig

`tools/schema.py` definierar indatamodellen med Pydantic, ett Python-bibliotek för
validering;
`tools/add.py` kopplar schemat till dess hanterare. Servern annonserar
det fullständiga `model_json_schema()` i stället för att återskapa ett schema med informationsförlust för hand.
Den registrerar SDK:ns `on_*` hanterare och returnerar verktygsfel för ogiltiga indata.

Kör de [delade Python-testerna](../../../tests/python/README.md) från
arkivets rotkatalog. De verifierar identifiering, giltiga och ogiltiga anrop, stabilitet i verktygslistan
och klientkörning utanför den här katalogen.

Källmönster: [den officiella serverguiden på låg nivå](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Felsökning

Om Python inte kan importera `mcp` eller `pydantic`, aktivera den virtuella miljön och
kör `python -m pip install -r requirements.txt` från den här katalogen.

## Kontrollera din förståelse

Varför ange ett fullständigt indataschema? Det talar om för klienter vilka argument verktyget
accepterar och möjliggör validering.

## Sammanfattning

Servern validerar verktygsargument mot ett schema och hanterar varje anrop.

## Nästa steg

Gå tillbaka till [lektionen om avancerade servrar](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->