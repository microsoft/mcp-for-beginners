# Vstup vo viacerých kolách v TypeScripte

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučte sa používať typované pomocné funkcie na elicitation, podpísaný stav, explicitný vstup používateľa a opakovanie
s novým ID. Prečítajte si [hranice identity a ochrany pred opakovaným prehratím](../../README.md#protect-continuation-state).

## Predpoklady a nastavenie

Na spustenie testovacieho nástroja zo štandardnej knižnice použite Node.js 26.14.0 a Python 3.13.17.
V tomto adresári:

```powershell
npm ci
npm run build
```

Modulárne klientské/serverové/a základné balíky sú pripnuté na verziu 2.4.0, adaptér Node na verziu
2.1.2, Zod na verziu 4.6.7 a TypeScript na verziu 6.0.3. Minimálna podporovaná verzia modulárnej SDK
je 2.0.0; táto ukážka používa novší cieľový stav repozitára.

Súbor `cross-spawn` override pripína upstream commit vydania 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, podľa konvencie repozitára
pre opravenú závislosť na spúšťanie procesov v systéme Windows. npm overuje integritu archívu v súbore
lockfile; obchádzanie TLS nie je potrebné.

## Spustite

```powershell
npm run client
```

Očakávajte `input_required: original request has ended`. Zadajte `brief` po
výzve. Pole `complete:` obsah obsahuje `brief note about MCP`.
Zopakujte to s `decline` alebo `cancel`; očakávajte výsledok s chybou a bez poznámky.

Pri použití HTTP nechajte tento server spustený:

```powershell
npm start -- --http
```

V inom termináli:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

Interakcia je rovnaká. Server zastavíte stlačením Ctrl+C.

## Overenie

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

Očakávajte päť úspešných testov a nástroj `preview_note` . Testy spúšťajú a zastavujú
vlastné servery. Inspector overuje vyhľadávanie; testy klienta SDK pokrývajú
celý postup od začiatku do konca. Pozrite si [zdrojové kódy API a dôkazy](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->