# Vstup s viacerými spiatočnými výmenami v .NET

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučte sa pracovať s `InputRequiredException`, časovo obmedzeným chráneným stavom a obslužným mechanizmom SDK
na vyžiadanie, ktorý žiada používateľa o skutočné rozhodnutie. Prečítajte si
[hranice identity a opakovaného prehrávania](../../README.md#protect-continuation-state).

## Predpoklady a nastavenie

Použite .NET SDK 10.0.404 a Python 3.13.17 pre testovací nástroj zo štandardnej knižnice.
V tomto adresári:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` a `ModelContextProtocol.AspNetCore` sú pripnuté na verziu
2.4.1 s cieľovou verziou `net10.0`. Minimálna podporovaná verzia SDK je 2.0.0; táto ukážka používa
novší cieľ projektu v úložisku. Pri kompilácii sa upozornenia považujú za chyby.

## Spustenie

```powershell
dotnet run --no-build -- --client
```

Očakávajte `input_required: original request has ended`. Po zobrazení výzvy zadajte `brief` po zobrazení výzvy
a potom očakávajte `complete: brief note about MCP`. Zopakujte to s `decline`
alebo `cancel`; neočakávajte žiadnu poznámku. SDK zopakuje stav a skúsi to znova až po tom, čo
obslužný mechanizmus vráti rozhodnutie používateľa.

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

Očakávajte päť úspešne vykonaných testov a nástroj `preview_note` . Testy spúšťajú a zastavujú
vlastné servery. Inspector overuje vyhľadávanie; klientske testy SDK vykonávajú
celý spiatočný cyklus. Pozrite si [zdrojové kódy API a dôkazy](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->