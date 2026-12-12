# Bezstavové jadro s .NET

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučte sa skutočné zisťovanie, metadáta pre každú požiadavku, explicitné deskriptory a autorizáciu
naprieč replikami. Prečítajte si [lekciu a upozornenie na identitu platné iba lokálne](../../README.md)
pred spustením režimu HTTP.

## Predpoklady a nastavenie

Pre štandardný testovací program používajúci štandardnú knižnicu použite .NET SDK 10.0.404 a Python 3.13.17.
V tomto adresári:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` a `ModelContextProtocol.AspNetCore` sú pripnuté na
2.4.1, s cieľovou platformou `net10.0`. Minimálna podporovaná verzia SDK je 2.0.0; táto ukážka používa
novšiu cieľovú platformu repozitára. Pri kompilácii sa upozornenia považujú za chyby.

## Spustite

```powershell
dotnet run --no-build -- --client
```

Očakávajte `Discovered 2026-07-28`, názvy oboch nástrojov a výsledok obsahujúci `guide`.
Klient pripína revíziu a vykonáva skutočné zisťovanie bez záložného použitia staršej verzie.

Pri použití HTTP nechajte tento server spustený:

```powershell
dotnet run --no-build -- --http
```

V inom termináli:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

Očakávajte výsledok JSON obsahujúci `guide`. Testy overujú, že vytvorenie a
pokračovanie používajú rôzne repliky. Server zastavíte stlačením Ctrl+C.

## Overte

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

Očakávajte päť úspešných testov a dva vypísané nástroje. Testy spúšťajú a zastavujú svoje
vlastné servery. Pôvod API a limity dôkazov sú uvedené v [lekcii](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->