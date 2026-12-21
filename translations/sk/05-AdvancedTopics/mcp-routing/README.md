# Smerovanie požiadaviek na nástroje MCP

Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použite Python **3.13.17** a `mcp` **2.3.0** z modulu
[requirements](../../../../05-AdvancedTopics/requirements.txt).

**Fáza 5 · Pokročilá úroveň · Odhadovaný čas 60–120 minút**, bez času na nastavenie, sťahovanie
a zriaďovanie cloudových služieb. Dokončite [modul 09](../../09-CaseStudy/README.md)
a pripravte [lokálne testovacie prostredie](../README.md#run-and-validate).
Smerovanie vyberá cieľ, ktorý spracuje požiadavku.
Spätný tlak spomaľuje alebo odmieta novú prácu, keď služba dosiahne svoju kapacitu.
Idempotentnú operáciu možno opakovať bez vyvolania ďalšieho účinku.

## Ciele vzdelávania

- Implementovať smerovanie podľa obsahu k známym službám.
- Rozlišovať smerovanie na úrovni aplikácie od smerovania podľa metódy HTTP/alebo názvu.
- Plánovať vyvažovanie záťaže s časovými limitmi, kontrolami stavu a spätným tlakom.
- Uplatniť autorizáciu pred výberom backendu.

## Spustenie príkladu

Rozšírený [server](../../../../05-AdvancedTopics/samples/advanced_server.py) sprístupňuje nástroj
`route_query` prostredníctvom oficiálneho SDK MCP. Jeho výčet tém vyberá
jeden z dvoch známych backendov, `weather` alebo `security`, a vracia text aj
identifikátor zdroja. Nepodporované ciele zlyhajú pri overovaní schémy.

Spustite `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Klient vypíše zisťovanie protokolu a dokumenty zo súborov s testovacími údajmi; nástroj však
nevolá `route_query`. Test zavolá tento nástroj s `security` a overí, že
výsledok `source` je `security`; overí tiež, že ľubovoľná URL adresa je
odmietnutá. Očakávajte súhrn úspešných a neúspešných testov pytest. Ak sa/nedá importovať, `mcp` aktivujte prostredie podľa pokynov v
nastavení modulu [modulu](../README.md#run-and-validate).

Most Foundry [Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
ukazuje model, ktorý vyberá tento nástroj, s výslovným zoznamom povolených nástrojov a schválením
pred vykonaním volania hostiteľom. Model nemôže zadať ľubovoľnú adresu URL
cieľa ani zmeniť povolené nástroje.

## Vrstvy smerovania

| Vrstva | Zodpovednosť |
| --- | --- |
| HTTP transport MCP | Priradiť `Mcp-Method`/`Mcp-Name` k operácii |
| Pravidlá aplikácie | Overiť identitu, oprávnenia, vstupy a ciele |
| Smerovač obsahu | Vybrať vhodný backend pre požadovanú tému |
| Vyvažovač záťaže | Vybrať zdravú repliku v rámci autorizovaného backendu |
| Klient poskytovateľa | Obmedziť počet požiadaviek; používať poverenia špecifické pre službu |

Hlavičky smerovania nie sú tvrdeniami o identite. Nepoužívajte hlavičky vytvorené modelom
na obchádzanie pravidiel. Téma alebo názov dokumentu vyberá kontext, nie oprávnenia.

## Bezpečné škálovanie rozhodovania

Pred zavedením klasifikátora založeného na modeli používajte výslovné pravidlá smerovania.
Merajte chyby klasifikátora, latenciu a náklady na základe označených požiadaviek. Ak
klasifikátor nedokáže s istotou vybrať, vráťte výslovnú informáciu o nepodporovanej požiadavke
alebo požiadajte o objasnenie prostredníctvom
[požiadavky s viacerými kolami komunikácie (MRTR)](../mcp-protocol-features/README.md). V rámci
MRTR server požiada o vstup a klient zopakuje požiadavku s odpoveďou.
Citlivé údaje neposielajte potichu inému poskytovateľovi.

V rámci autorizovaného backendu používajte na vyvažovanie nameranú dĺžku frontu, latenciu a stav
služby. Obmedzte súbežné požiadavky a počet opakovaní; volanie nástroja s externými
vedľajšími účinkami musí byť idempotentné ešte pred prepnutím na záložnú službu. Ističe musia hlásiť
nedostupnú službu, nie vracať vymyslené výsledky.

MCP už neposkytuje protokolovú reláciu na zachovanie afinity. Požadovaný
stav medzi volaniami uložte do autorizovaného zdieľaného backendu a odovzdajte
[identifikátor vytvorený serverom](../mcp-root-contexts/README.md). Zisťovanie a katalógy
nástrojov sa nesmú líšiť podľa pripojenia.

## Precvičenie

Pridajte tretiu tému do zoznamu povolených tém a otestujte jej smerovanie aj odmietnutie
ľubovoľnej adresy URL. Navrhnite backend s dvoma replikami a určite jeho časový limit,
limit súbežných požiadaviek, pravidlá kontroly stavu a pravidlá opakovania. Lokálny príklad nemeria
záťaž ani neoveruje distribuované prepnutie pri zlyhaní; otestujte ich v rámci svojho
nasadenia, skôr než sa na ne spoľahnete.

## Kontrola a zhrnutie

Môže model v tomto príklade vybrať ľubovoľnú URL adresu backendu? Nie. Nástroj
prijíma iba témy `weather` a `security` . Smerovanie vyberá
cieľ až po kontrole pravidiel; samotný výber smerovania nie je autorizáciou.

## Čo ďalej

**Predchádzajúce:** [výslovný kontext](../mcp-root-contexts/README.md) ·
**Nasledujúce:** [priame volanie modelu](../mcp-sampling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->