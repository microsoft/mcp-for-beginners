# Vstup s viacerými spiatočnými výmenami v .NET

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučte sa `InputRequiredException`, časovo obmedzený chránený stav a SDK
obslužnú rutinu elicitation, ktorá si vyžiada skutočné rozhodnutie používateľa. Prečítajte si
[hranice identity a ochrany pred opakovaným prehratím](../../README.md#protect-continuation-state).

## Požiadavky a nastavenie

Pre štandardný testovací nástroj používajte .NET SDK 10.0.404 a Python 3.13.17.
V tomto adresári:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` a `ModelContextProtocol.AspNetCore` sú pripnuté na
2.4.1, pričom sa zameriavajú na `net10.0`. Minimálna podporovaná verzia SDK je 2.0.0; táto ukážka používa
novší cieľový rámec repozitára. Pri kompilácii sa upozornenia považujú za chyby.

## Spustenie

```powershell
dotnet run --no-build -- --client
```

Očakávajte `input_required: original request has ended`. Po výzve zadajte `brief` po zobrazení výzvy
a potom očakávajte `complete: brief note about MCP`. Zopakujte postup s `decline`
alebo `cancel`; neočakáva sa žiadna poznámka. SDK zopakuje stav a skúsi to znova až po tom, čo
obslužná rutina vráti rozhodnutie používateľa.

Pri použití HTTP nechajte tento server spustený:

```powershell
dotnet run --no-build -- --http
```

V ďalšom termináli:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

Interakcia je rovnaká. Server zastavte stlačením Ctrl+C.

## Overenie

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Očakávajte päť úspešných testov a nástroj `preview_note` nástroj. Testy spúšťajú a zastavujú
vlastné servery. Inspector overuje zisťovanie; testy klienta SDK preverujú
celý cyklus komunikácie. Pozrite si [zdrojové kódy API a dôkazy](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->