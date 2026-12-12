# Smerovanie požiadaviek na nástroje MCP

Táto lekcia sa zameriava na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použite Python **3.13.17** a `mcp` **2.3.0** z modulu
[požiadavky](../../../../05-AdvancedTopics/requirements.txt).

**Fáza 5 · Pokročilá úroveň · Odhadovaný čas: 60–120 minút**, bez započítania nastavenia, sťahovania
a zriaďovania cloudových zdrojov. Dokončite [Modul 09](../../09-CaseStudy/README.md)
a pripravte [lokálne testovacie prostredie](../README.md#run-and-validate).
Smerovanie vyberá cieľ, ktorý spracuje požiadavku.
Spätný tlak spomaľuje alebo odmieta novú prácu, keď služba dosiahne svoju kapacitu.
Idempotentnú operáciu možno zopakovať bez toho, aby sa vyvolal ďalší účinok.

## Ciele vzdelávania

- Implementovať smerovanie podľa obsahu na známe služby.
- Rozlišovať smerovanie na úrovni aplikácie od smerovania podľa názvu metódy HTTP/a názvu.
- Plánovať vyvažovanie záťaže pomocou lehôt, kontrol stavu a spätného tlaku.
- Uplatňovať autorizáciu pred výberom backendu.

## Spustenie príkladu

Pokročilý [server](../../../../05-AdvancedTopics/samples/advanced_server.py) sprístupňuje
`route_query` nástroj prostredníctvom oficiálneho MCP SDK. Jeho enum tém vyberá
jeden z dvoch známych backendov, `weather` alebo `security`a vracia text aj
identifikátor zdroja. Nepodporované ciele neprejdú validáciou schémy.

Z `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Klient vypisuje zisťovanie protokolu a dokumenty prípravného súboru; nástroj však
nevolá `route_query`. Test zavolá tento nástroj s `security` a overí, že
hodnota výsledku `source` je `security`; overí tiež, že ľubovoľná adresa URL je
odmietnutá. Očakávajte súhrn úspešných a/neúspešných testov pytestu. Ak `mcp` sa nedá importovať,
aktivujte prostredie v časti [nastavenie modulu](../README.md#run-and-validate).

Most [Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
znázorňuje výber tohto nástroja modelom, s explicitným zoznamom povolených nástrojov a schválením
pred vykonaním volania hostiteľom. Model nemôže zadať ľubovoľnú
cieľovú adresu URL ani zmeniť, ktoré nástroje sú povolené.

## Vrstvy smerovania

| Vrstva | Zodpovednosť |
| --- | --- |
| HTTP transport MCP | Priradiť `Mcp-Method`/`Mcp-Name` k operácii |
| Zásady aplikácie | Overovať identitu, oprávnenia, vstupy a ciele |
| Smerovač obsahu | Vybrať vhodný backend pre požadovanú tému |
| Vyvažovač záťaže | Vybrať zdravú repliku v rámci autorizovaného backendu |
| Klient poskytovateľa | Obmedzovať požiadavky; používať poverenia špecifické pre danú službu |

Hlavičky smerovania nie sú tvrdeniami o identite. Nepoužívajte hlavičky vytvorené modelom
na obchádzanie zásad. Téma alebo názov dokumentu vyberá kontext, nie oprávnenia.

## Bezpečné škálovanie rozhodovania

Pred zavedením klasifikátora založeného na modeli používajte explicitné pravidlá smerovania.
Merajte chybovosť, latenciu a náklady klasifikátora na označených dopytoch. Ak
klasifikátor nedokáže spoľahlivo vybrať, vráťte explicitnú požiadavku, ktorá nie je podporovaná,
alebo požiadajte o objasnenie prostredníctvom
[požiadavky s viacerými kolami komunikácie (MRTR)](../mcp-protocol-features/README.md). V rámci
MRTR server požiada o vstup a klient zopakuje požiadavku s odpoveďou.
Citlivé údaje neposielajte potichu inému poskytovateľovi.

V rámci autorizovaného backendu používajte na vyvažovanie nameranú hĺbku frontu, latenciu a stav
služby. Obmedzte súbežnosť a opakovania; volanie nástroja s externými
vedľajšími účinkami musí byť pred prepnutím na záložnú službu idempotentné. Ističe musia hlásiť
nedostupnosť služby, nie vracať vymyslené výsledky.

MCP už neposkytuje protokolovú reláciu na zachovanie afinity. Požadovaný
stav medzi volaniami uložte do autorizovaného zdieľaného backendu a odovzdajte
[identifikátor vytvorený serverom](../mcp-root-contexts/README.md). Zisťovanie a katalógy nástrojov
sa nesmú meniť v závislosti od pripojenia.

## Praktické cvičenie

Pridajte tretiu tému do zoznamu povolených a otestujte jej smerovanie aj odmietnutie
ľubovoľnej adresy URL. Navrhnite backend s dvoma replikami a určte jeho lehotu,
limit súbežnosti, pravidlá kontroly stavu a opakovania. Lokálny príklad nemeria
záťaž ani neskúša distribuované prepnutie pri zlyhaní; otestujte ich vo svojom
nasadení skôr, než sa na ne spoľahnete.

## Kontrola a zhrnutie

Môže model v tomto príklade vybrať ľubovoľnú adresu URL backendu? Nie. Nástroj
prijíma iba `weather` a `security` témy. Smerovanie vyberá
cieľ po kontrolách zásad; samotný výber smerovania nepredstavuje autorizáciu.

## Čo ďalej

**Predchádzajúce:** [explicitný kontext](../mcp-root-contexts/README.md) ·
**Ďalšie:** [priame volanie modelu](../mcp-sampling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->