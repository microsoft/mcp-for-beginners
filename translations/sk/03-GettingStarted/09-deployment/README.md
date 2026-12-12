# Nasadzovanie serverov MCP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Stredne pokročilá. **Odhad trvania:** 60–120 minút bez započítania nastavenia
a zriaďovania. **Predpoklad:** [Testovanie](../08-testing/README.md) a
bezpečnostná fáza opísaná v [učebnej ceste](../README.md#your-learning-path).

**Cesta:** [Predchádzajúce: Testovanie](../08-testing/README.md) |
[Nasledujúce: Praktická implementácia](../../04-PracticalImplementation/README.md).

Zabaľte aktuálny MCP server pred výberom hostingovej platformy. Aktualizácia balíka
sama osebe nestačí: nasadení klienti musia používať moderné zisťovanie a
pri každom volaní odosielať metadáta požiadavky a hlavičky smerovania HTTP.

## Ciele vzdelávania

- Vyberte si medzi lokálnym podprocesom a sieťovou službou.
- Zabaľte aktuálny server uložený v repozitári do kontajnera.
- Určte, aké autorizačné a sieťové opatrenia sú potrebné pred nasadením do cloudu.

## Lokálne podprocesy

Hostiteľ stdio spúšťa server sám. Zostavte
[prvý server v TypeScripte](../01-first-server/solution/typescript/README.md)
pomocou Node.js 26.14.0 LTS:
Tieto príkazy spustite z `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

Nakonfigurujte hostiteľa na spustenie `node` s absolútnou cestou k `build/index.js`.
Použite hostiteľa podporujúceho `2026-07-28`; vlastné klienty musia zafixovať túto revíziu.
Diagnostiku pri spustení nevypisujte na stdout.

## Lokálne HTTP kontajnery

Použite v úložisku uloženú [Java kalkulačku](../samples/java/calculator/README.md),
ktorá implementuje moderné MCP, nie nesúvisiaci zastaraný server počasia.
Jej Dockerfile je založený na Java 25 a Maven 3.9.16.

Z `03-GettingStarted/samples/java/calculator`, spustite:

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

Prepísanie adresy umožňuje službe prijímať prevádzku **vnútri kontajnera**.
Port hostiteľa zostáva dostupný iba cez loopback. Nemeňte väzbu portu hostiteľa na
`0.0.0.0` ani ho nezverejňujte na internete: táto lokálna kalkulačka nie je
autentifikovanou vzdialenou službou.

Pripojte Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

Moderný protokol Streamable HTTP používa samostatné požiadavky POST, nie `/sse`,
`initialize`, ID relácií ani samostatný stream upozornení GET. SDK
nastavuje `MCP-Protocol-Version`, `Mcp-Method`, a pri pomenovaných operáciách
`Mcp-Name`v súlade s telom JSON-RPC.

## Nasadenie do cloudu

Kontajnerové služby, Kubernetes a vhodné bezserverové platformy môžu hostiť
rovnaký protokol. Pred sprístupnením tohto lokálneho príkladu implementujte a overte:

1. HTTPS a autorizácia podľa
   [aktuálnych požiadaviek na autorizáciu](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. Presné pravidlá dôveryhodných hodnôt Host a Origin pre nasadený koncový bod.
1. Ukladanie tajných údajov, overovanie publika tokenov a autorizácia pri každej operácii.
1. Limity požiadaviek, rušenie, časové limity, sondy stavu a zaznamenávanie do stderr alebo telemetrie.
1. Zdieľané trvalé úložisko explicitných aplikačných identifikátorov, ak je to potrebné, s
   väzbou na volajúceho, platnosťou a autorizáciou pri každej operácii.

Nepoužívajte relácie protokolu ako identitu ani na autorizáciu. Nakonfigurujte
klienta pre nasadený `/mcp` koncový bod a overte zisťovanie, každý sprístupnený
nástroj, odmietnutie smerovacej hlavičky a chybu nepodporovanej verzie `-32022`.

**Limity overovania:** lokálne testy protokolu Java sa spúšťajú bez cloudových zdrojov.
Zostavovanie obrazov Docker, zriaďovanie platformy, verejný ingress a autorizáciu v živom cloude
je stále potrebné overiť vo vašom prostredí.
Súčasťou tohto cvičenia nie je nasadenie do cloudu ani vytváranie zdrojov, za ktoré sa účtuje.

## Riešenie problémov

Ak sa lokálny kontajner nedá spustiť, skontrolujte výstup Dockeru a to, či sa port
8080 už používa. Ak sa Inspector nedokáže pripojiť, skontrolujte, či kontajner
beží a či je hostiteľský port naviazaný na loopback.

## Overte si svoje porozumenie

1. Prečo príklad kontajnera viaže port hostiteľa na `127.0.0.1`?
2. Je relácia protokolu MCP mechanizmom autentifikácie?

Naviazanie na adresu loopback obmedzuje prístup z iných hostiteľov. Protokolové relácie nie sú
mechanizmom autentifikácie; namiesto toho uplatňujte autorizáciu pri každej operácii.

## Zhrnutie

Spúšťajte lokálne servery s obmedzeným vystavením a overte transportné a autorizačné
opatrenia pred nasadením servera na vzdialený prístup.

## Ďalšie zdroje

- [Prehľad služby Azure Container Apps](https://learn.microsoft.com/azure/container-apps/overview)
- [Požiadavky na transport MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Osvedčené bezpečnostné postupy MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## Čo ďalej

Pokračujte na [praktickú implementáciu](../../04-PracticalImplementation/README.md).
Ak chcete preniknúť hlbšie, preskúmajte [pokročilé témy servera](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->