# Prispôsobenie transportu bez zmeny MCP

Táto lekcia vychádza z [špecifikácie MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použite Python **3.13.17** a oficiálny `mcp` SDK **2.3.0**, pripnutý vo verzii uvedenej v súbore
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fáza 5 · Pokročilá úroveň · Odhadovaný čas 60–120 minút**, bez započítania nastavenia, sťahovania
a zriaďovania cloudových zdrojov. Dokončite [Modul 09](../../09-CaseStudy/README.md)
a pripravte [lokálne testovacie prostredie](../README.md#run-and-validate).
Transport prenáša správy MCP medzi klientom a serverom.
Otrávená správa opakovane zlyháva pri spracovaní a vyžaduje si premyslenú
stratégiu spracovania, nie nekonečnú opakovaciu slučku.
Idempotentnú operáciu možno zopakovať bez toho, aby spôsobila ďalší účinok.
Udalosti odosielané serverom (SSE) sú spôsob, akým môže server odosielať udalosti cez HTTP.
JSON-RPC je formát správ používaný pri požiadavkách a odpovediach.
Požiadavka s viacerými spiatočnými cestami (MRTR) umožňuje serveru vyžiadať si vstup, ešte než klient
zopakuje operáciu s odpoveďou.

## Ciele výučby

- Oddeľte sémantiku/JSON-RPC a MCP od mechanizmu doručovania transportu.
- Implementujte ohraničené fronty, párovanie odpovedí a čistenie po zrušení.
- Zachovajte metadáta jednotlivých požiadaviek a aktuálne správanie zisťovania.
- Vyhodnoťte návrhy pre Event Grid/a Event Hubs bez vymýšľania rozhraní SDK.
- Ak sa má pripojiť interoperabilný klient, uprednostnite štandardné transporty.

## Spustenie príkladu

Transport [s frontom](../../../../05-AdvancedTopics/samples/queue_transport.py) demonštruje
hranicu adaptéra. Používa verejné nízkoúrovňové `Server` spätné volania,
pamäťové prúdy oficiálneho SDK a `ClientSession`.

Z `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

Príklad s frontom vypíše `echo` nástroj a jeho výstup `Bounded queue transport`.
Testy zobrazia súhrn úspešných a/neúspešných testov. Ak `mcp` nemožno importovať, aktivujte
prostredie nastavené pre [modul](../README.md#run-and-validate).

Dve ohraničené jednosprávové fronty prenášajú `SessionMessage` objekty medzi
klientom a serverom. SDK spracováva ID požiadaviek, zisťovanie, metadáta verzie,
schémy a obálky odpovedí. Adaptér spustí server v skupine úloh
a pri zatvorení spojenia ho zruší a/počkajú na jeho ukončenie. Overovanie platnosti obsahu
obmedzuje vstup pre echo na 1 000 znakov.

Ide o **výukový transport v rámci jedného procesu,**, nie o formát prenosu správ sprostredkovateľa,
trvalú frontu ani mechanizmus distribuovanej autorizácie. Netvrdí, že poskytuje
pripojenie k Event Grid, Event Hubs, Kafka ani Pulsar. Skutočný sieťový adaptér
musí samostatne serializovať a overovať rámce a overovať totožnosť svojich partnerov.

## Zachovanie súčasnej zmluvy

Každá požiadavka je samostatná; zisťovanie nevytvára reláciu.
Používajte `server/discover`, verziu a možnosti klienta pre každú požiadavku a
`resultType` pri výsledkoch. Stabilné zoznamy zahŕňajú aktuálne náznaky vyrovnávacej pamäte. Identitu správy
transportu odlišujte od ID požiadavky JSON-RPC.

Doručujte oznámenia o priebehu a diagnostike viazané na požiadavku spolu s
pôvodnou operáciou. Vráťte výsledky MRTR `input_required` a spracujte opakovaný pokus
klienta namiesto nevyžiadaných spätných volaní RPC. Overte všetky
údaje na pokračovanie a nevyvodzujte autorizáciu z oddielu fronty.

Doručenie s garanciou aspoň raz v trvalom sprostredkovateľovi neznamená, že nástroj s vedľajšími účinkami sa vykoná
presne raz. Definujte idempotenciu na úrovni aplikácie, potláčanie duplikátov, ohraničenú
dobu uchovávania, termíny, zrušenie a spracovanie otrávených správ. Opätovné doručenie
po neistom výsledku nesmie potichu druhýkrát spustiť spoplatnenú operáciu.

## Štandardná alternatíva HTTP

Ukážka [HTTP](../../../../05-AdvancedTopics/samples/http_server.py) používa oficiálny transport Streamable HTTP
a kontroly hlavičiek Host a/Origin na loopback rozhraní. Spustite ju z adresára modulu:

```powershell
python samples\http_server.py
```

Aktuálne požiadavky POST obsahujú `Mcp-Method` a `Mcp-Name` tam, kde sa to vyžaduje.
`MCP-Protocol-Version` Metadáta tela musia byť v súlade. Prúdy GET, ID udalostí SSE,
opätovné doručovanie `Last-Event-ID` ani hlavičky relácie protokolu nie sú súčasťou
aktuálneho transportu. Dlhodobé oznámenia o zmenách používajú výslovne povolený
`subscriptions/listen` prúd POST.

Lokálny aritmetický server zámerne nepoužíva autentifikáciu a neobsahuje žiadne
chránené údaje. Pred [návrhom](../mcp-oauth2-demo/README.md) chráneného vzdialeného nasadenia použite
príklad OAuth.

## Návrhové cvičenie pre Event Grid a Event Hubs

Na okraji ponechajte štandardný koncový bod MCP a sprostredkovateľa používajte za nástrojom,
pokiaľ klient aj server zámerne neimplementujú rovnaký vlastný
transport. Tak sa zachová interoperabilita klienta a oddelia sa sémantika doručovania
sprostredkovateľa od správania protokolu.

Pri Event Grid určite, ako webhook potvrdí prijatie nezávisle od dokončenia nástroja,
ako sa zisťujú duplicitné udalosti a kde možno
získať odpoveď. Pri Event Hubs definujte kľúče oddielov, kontrolné body konzumentov,
poradie a dobu uchovávania. V oboch návrhoch používajte spravované poverenia, minimálne
oprávnenia, šifrovanie, bezpečnú telemetriu a autorizáciu pre každú operáciu.

Testujte doručenie mimo poradia, duplicitné doručenie, príliš veľké správy,
zrušenie, expirované požiadavky a stratené odpovede. Merajte latenciu a hĺbku frontu
pri ohraničenej záťaži. Testy ukážky s frontom nepreukazujú živé
doručovanie cez sprostredkovateľa Azure, nasadenie ani výkon; na to sú potrebné zriadené
zdroje a samostatné testy.

## Kontrola a zhrnutie

Poskytuje príklad frontu v rámci jedného procesu trvalé doručenie? Nie. Jeho ohraničené
fronty demonštrujú výmenu správ a čistenie v jednom procese. Distribuovaný
adaptér potrebuje nezávisle overené správanie pri autentifikácii, doručovaní a prehrávaní
a zároveň musí zachovať zmluvu požiadaviek a odpovedí MCP.

## Referencie

- [Požiadavky na transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Čo ďalej

**Predchádzajúce:** [inžinierstvo kontextu](../mcp-contextengineering/README.md) ·
**Nasledujúce:** [funkcie protokolu](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->