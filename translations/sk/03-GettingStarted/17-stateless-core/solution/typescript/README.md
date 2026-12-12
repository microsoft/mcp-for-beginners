# Bezstavové jadro v TypeScripte

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučte sa moderné vyjednávanie, metadáta pre jednotlivé volania, explicitné handly a smerovanie
Prečítajte si [lekciu a upozornenie na identitu dostupnú iba lokálne](../../README.md)
pred spustením režimu HTTP.

## Predpoklady a nastavenie

Pre štandardný testovací nástroj zo štandardnej knižnice použite Node.js 26.14.0 a Python 3.13.17.
V tomto adresári:

```powershell
npm ci
npm run build
```

Modulárny klient/servera/a jadra sú pripnuté k verzii 2.4.0, adaptér Node k verzii
2.1.2, Zod k verzii 4.6.7 a TypeScript k verzii 6.0.3. Minimálna podporovaná verzia modulárneho SDK
je 2.0.0; ukážka používa novší cieľ repozitára.

Príkaz `cross-spawn` override pripína upstream commit vydania 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, podľa konvencie repozitára
pre opravenú závislosť, ktorá spúšťa procesy vo Windowse. npm overuje integritu archívu v súbore
lockfile; obchádzanie TLS nie je potrebné.

## Spustenie

```powershell
npm run client
```

Klient sonduje skutočný STDIO server pomocou automatického vyjednávania, ktoré podporuje iba moderný protokol.
Očakávajte zistenie, názvy dvoch nástrojov a výsledok obsahujúci `guide`.

Pri HTTP nechajte tento server spustený:

```powershell
npm start -- --http
```

V ďalšom termináli:

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

Očakávajte `guide` vo výsledku. Testy overujú, že vrátená replika sa líši
od repliky vytvorenej pri inicializácii. Server zastavte stlačením Ctrl+C.

## Overenie

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

Očakávajte päť úspešne absolvovaných testov z `test_protocol.py`, potom jeden úspešne absolvovaný test z
zdieľaného `test_transcript.py`a dva vypísané nástroje. Testy spúšťajú a zastavujú
vlastné servery. Pôvod API a obmedzenia dôkazov sú uvedené v [lekcii](../../README.md#inspector-and-source-provenance).

## Prečo server obaluje transport STDIO

Špecifikácia hovorí, že server **MUST** odpovedať na požiadavku s verziou protokolu, ktorú
neimplementuje, pomocou `UnsupportedProtocolVersionError` (`-32022`), a že
každú požiadavku prijíma alebo odmieta nezávisle
([Vyjednávanie verzie protokolu](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
V SDK 2.4.0 sa `serveStdio` verzia kontroluje iba pri otváraní pripojenia.
Po prvej modernej požiadavke sa ďalšie požiadavky odovzdávajú ďalej bez kontroly.

`server.ts` preto odovzdáva malý `VersionCheckedStdio` transport do
`serveStdio`. Vráti `-32022` pri každej požiadavke, ktorá uvádza nepodporovanú
verziu, a všetko ostatné odovzdá ďalej. Bez neho zlyhá krok
`unsupported-version` zdieľaného prepisu. Obslužný program HTTP už kontroluje každú
požiadavku, preto nepotrebuje obal. Podrobnosti obsahuje
[migračná karta pre TypeScript](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->