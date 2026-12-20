# Nasadzovanie serverov MCP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Stredne pokročilá. **Odhadovaný čas:** 60–120 minút, bez započítania nastavenia
a zriaďovania. **Predpoklad:** [Testovanie](../08-testing/README.md) a
bezpečnostná fáza opísaná v [učebnej ceste](../README.md#your-learning-path).

**Cesta:** [Predchádzajúce: Testovanie](../08-testing/README.md) |
[Nasledujúce: Praktická implementácia](../../04-PracticalImplementation/README.md).

Vytvorte balík s aktuálnym serverom MCP pred výberom hostingovej platformy. Aktualizácia balíka
sama osebe nestačí: nasadení klienti musia používať moderné zisťovanie a
odosielať metadáta požiadaviek a hlavičky smerovania HTTP pri každom volaní.

## Ciele vzdelávania

- Vyberte si medzi lokálnym podprocesom a sieťovou službou.
- Zabaľte aktuálny server zahrnutý v repozitári do kontajnera.
- Určte, aké autorizačné a sieťové kontroly sú potrebné pred nasadením do cloudu.

## Lokálne podprocesy

Hostiteľ stdio spúšťa server sám. Zostavte
[server najprv v TypeScripte](../01-first-server/solution/typescript/README.md)
s Node.js 26.14.0 LTS:
Spustite tieto príkazy z `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

Nakonfigurujte hostiteľa tak, aby spúšťal `node` s absolútnou cestou k `build/index.js`.
Použite hostiteľa podporujúceho `2026-07-28`; vlastné klienty musia pripnúť túto revíziu.
Diagnostické výpisy pri spúšťaní nevypisujte na stdout.

## Lokálne HTTP kontajnery

Použite v repozitári uloženú [kalkulačku v jazyku Java](../samples/java/calculator/README.md),
ktorá implementuje moderné MCP, a nie nesúvisiaci starší meteorologický server.
Jej Dockerfile zostavuje aplikáciu pomocou Javy 25 a Maven 3.9.16.

V `03-GettingStarted/samples/java/calculator`, spustite:

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

Prepísanie adresy umožňuje službe prijímať prevádzku **vnútri kontajnera**.
Port hostiteľa zostáva dostupný iba cez loopback. Nemeňte väzbu portu hostiteľa na
`0.0.0.0` ani ho nezverejňujte na internete: táto lokálna kalkulačka nie je
autentifikovaná vzdialená služba.

Connect Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

Moderné Streamable HTTP používa samostatné požiadavky POST, nie `/sse`,
`initialize`, ID relácie ani samostatný prúd notifikácií GET. SDK
nastavuje `MCP-Protocol-Version`, `Mcp-Method`, a pri pomenovaných operáciách,
`Mcp-Name`, v súlade s telom JSON-RPC.

## Nasadenie do cloudu

Kontajnerové služby, Kubernetes a vhodné bezserverové platformy môžu hostiť
rovnaký protokol. Pred sprístupnením tohto lokálneho príkladu implementujte a overte:

1. HTTPS a autorizácia podľa
   [aktuálnych požiadaviek na autorizáciu](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. Presné pravidlá dôveryhodných hlavičiek Host a Origin pre nasadený koncový bod.
1. Ukladanie tajomstiev, overovanie publika tokenu a autorizácia pri každej operácii.
1. Obmedzenia požiadaviek, rušenie, časové limity, sondy stavu a zaznamenávanie do stderr alebo telemetrie.
1. Zdieľané trvalé úložisko pre explicitné aplikačné identifikátory, ak je to potrebné, s
   naviazaním na volajúceho, uplynutím platnosti a autorizáciou pri každej operácii.

Nepoužívajte protokolové relácie ako identitu alebo autorizáciu. Nakonfigurujte
klienta pre nasadený `/mcp` koncový bod a overte zisťovanie, každý vystavený
nástroj, odmietnutie smerovacej hlavičky a chybu nepodporovanej verzie `-32022`.

**Limity overovania:** lokálne testy protokolu v Jave sa spúšťajú bez cloudových zdrojov.
Vytváranie obrazov Docker, zriaďovanie platformy, verejný prístup a živá cloudová
autorizácia sa vo vašom prostredí ešte musia overiť.
Nasadenie do cloudu ani vytváranie spoplatnených zdrojov nie je súčasťou tohto cvičenia.

## Riešenie problémov

Ak sa lokálny kontajner nedá spustiť, skontrolujte výstup Dockeru a či je port
8080 už používaný. Ak sa Inspector nedokáže pripojiť, skontrolujte, či kontajner
beží a či je port hostiteľa naviazaný na rozhranie loopback.

## Overte si, čo ste pochopili

1. Prečo príklad kontajnera mapuje port hostiteľa na `127.0.0.1`?
2. Je relácia protokolu MCP mechanizmom autentifikácie?

Väzba na loopback obmedzuje prístup z iných hostiteľov. Protokolové relácie nie sú
mechanizmom autentifikácie; namiesto toho uplatňujte autorizáciu pri každej operácii.

## Zhrnutie

Spúšťajte lokálne servery s obmedzenou mierou vystavenia a pred nasadením servera na vzdialený prístup overte prenosové a autorizačné
mechanizmy.

## Ďalšie zdroje

- [Prehľad služby Azure Container Apps](https://learn.microsoft.com/azure/container-apps/overview)
- [Požiadavky na prenos MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Osvedčené bezpečnostné postupy MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## Čo ďalej

Pokračujte k [praktickej implementácii](../../04-PracticalImplementation/README.md).
Ak chcete preniknúť hlbšie, preskúmajte [pokročilé témy servera](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->