# Prispôsobenie transportu bez zmeny MCP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použite Python **3.13.17** a oficiálny `mcp` SDK **2.3.0**, uvedený v
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5. etapa · Pokročilá úroveň · Odhadovaný čas 60–120 minút**, bez času na nastavenie, sťahovanie
a zriaďovanie cloudových zdrojov. Dokončite [Modul 09](../../09-CaseStudy/README.md)
a pripravte [lokálne testovacie prostredie](../README.md#run-and-validate).
Transport prenáša správy MCP medzi klientom a serverom.
Poison správa opakovane zlyháva pri spracovaní a vyžaduje premyslenú
politiku spracovania namiesto nekonečného cyklu opakovaných pokusov.
Idempotentnú operáciu možno opakovať bez toho, aby spôsobila ďalší účinok.
Udalosti odosielané serverom (SSE) umožňujú serveru odosielať udalosti cez HTTP.
JSON-RPC je formát správ používaný pre požiadavky a odpovede.
Požiadavka s viacerými výmenami (MRTR) umožňuje serveru vyžiadať si vstup predtým, než klient
zopakuje operáciu s odpoveďou.

## Ciele vzdelávania

- Oddeľte JSON-RPC/sémantiku MCP od mechanizmu doručovania transportu.
- Implementujte obmedzené fronty, koreláciu odpovedí a čistenie po zrušení.
- Zachovajte metadáta jednotlivých požiadaviek a aktuálne správanie pri zisťovaní.
- Vyhodnoťte návrhy Event Grid/a Event Hubs bez vymýšľania rozhraní SDK.
- Ak sa má interoperabilný klient pripojiť, uprednostnite štandardné transporty.

## Spustenie príkladu

Ukážka [transportu fronty](../../../../05-AdvancedTopics/samples/queue_transport.py) demonštruje
hranice adaptéra. Používa verejne dostupné nízkoúrovňové `Server` spätné volania,
pamäťové prúdy oficiálneho SDK a `ClientSession`.

Z `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

Príklad fronty vypíše `echo` nástroj a zobrazí `Bounded queue transport`.
Testy oznámia súhrn úspešných/a neúspešných výsledkov. Ak `mcp` nemožno importovať, aktivujte
prostredie podľa nastavenia [modulu](../README.md#run-and-validate).

Dve obmedzené jednosprávové fronty prenášajú `SessionMessage` objekty medzi
klientom a serverom. SDK spracúva ID požiadaviek, zisťovanie, metadáta verzií,
schémy a obálky odpovedí. Adaptér spúšťa server v skupine úloh
a pri zatvorení spojenia ho zruší a/počkať na jeho ukončenie. Overovanie obsahu
obmedzuje vstup na echo na 1 000 znakov.

Ide o **výukový transport v rámci jedného procesu,**, nie o drôtový formát sprostredkovateľa,
perzistentný front ani distribuovaný mechanizmus autorizácie. Netvrdí, že
umožňuje pripojenie k Event Grid, Event Hubs, Kafka alebo Pulsar. Skutočný sieťový adaptér
musí nezávisle serializovať a overovať rámce a autentifikovať svojich partnerov.

## Zachovajte aktuálnu zmluvu

Každá požiadavka je samostatná; zisťovanie nevytvára reláciu.
Použite `server/discover`, verziu a možnosti klienta pre každú požiadavku a
`resultType` pri výsledkoch. Stabilné zoznamy obsahujú aktuálne rady týkajúce sa vyrovnávacej pamäte. Zachovajte odlišnú
identitu správy transportu a ID požiadavky JSON-RPC.

Doručujte oznámenia o priebehu a diagnostické oznámenia viazané na požiadavku spolu s
pôvodnou operáciou. Vráťte výsledky MRTR `input_required` a spracujte
opakovanie požiadavky klientom namiesto nevyžiadaných spätných volaní RPC. Overte akýkoľvek
stav pokračovania a nevyvodzujte autorizáciu z oddielu fronty.

Doručenie s aspoň jedným pokusom v trvalom sprostredkovateľovi nezaručuje, že nástroj s vedľajšími účinkami sa vykoná
presne raz. Definujte idempotenciu aplikácie, potláčanie duplikátov, obmedzenú
dobu uchovávania, termíny, rušenie a spracovanie poison správ. Opätovné doručenie
po neistom výsledku nesmie nepozorovane vykonať platenú operáciu dvakrát.

## Štandardná alternatíva HTTP

Ukážka [HTTP](../../../../05-AdvancedTopics/samples/http_server.py) používa oficiálny Streamable HTTP
transport a kontroly hlavičiek Host a/Origin pre loopback. Spustite ju z adresára modulu:

```powershell
python samples\http_server.py
```

Aktuálne požiadavky POST obsahujú `Mcp-Method` a `Mcp-Name` ak sa to vyžaduje.
`MCP-Protocol-Version` a metadáta tela sa musia zhodovať. Prúdy GET, ID udalostí SSE,
ID, `Last-Event-ID` opätovné doručenie a hlavičky relácie protokolu nie sú súčasťou
aktuálneho transportu. Dlhodobé oznámenia o zmenách používajú stream POST
`subscriptions/listen` po jeho výslovnom povolení.

Lokálny aritmetický server zámerne nepoužíva autentifikáciu a neobsahuje
chránené údaje. Pred [návrhom](../mcp-oauth2-demo/README.md) chráneného vzdialeného nasadenia použite
príklad OAuth.

## Návrhové cvičenie pre Event Grid a Event Hubs

Na okraji ponechajte štandardný koncový bod MCP a sprostredkovateľa použite za nástrojom,
pokiaľ klient aj server zámerne neimplementujú rovnaký vlastný
transport. Tak sa zachová interoperabilita klienta a oddelia sa sémantiky
doručovania sprostredkovateľom od správania protokolu.

Pri Event Grid rozhodnite, ako webhook potvrdí prijatie oddelene od
dokončenia nástroja, ako sa zisťujú duplicitné udalosti a kde možno
získať odpoveď. Pri Event Hubs definujte kľúče oddielov, kontrolné body konzumentov,
poradie a dobu uchovávania. V oboch návrhoch používajte spravované poverenia, minimálne
oprávnenia, šifrovanie, bezpečnú telemetriu a autorizáciu pre každú operáciu.

Testujte doručovanie mimo poradia, duplicitné doručovanie, príliš veľké správy,
zrušenie, exspirované požiadavky a stratené odpovede. Merajte latenciu a hĺbku fronty
pri obmedzenej záťaži. Testy ukážky fronty nepotvrdzujú živé doručovanie cez sprostredkovateľa
Azure, nasadenie ani výkon; na to sú potrebné zriadené
zdroje a samostatné testy.

## Kontrola a zhrnutie

Zabezpečuje príklad fronty v rámci jedného procesu trvalé doručovanie? Nie. Jeho obmedzené
fronty demonštrujú výmenu správ a čistenie v jednom procese. Distribuovaný
adaptér potrebuje nezávisle overenú autentifikáciu, doručovanie a správanie pri
opätovnom prehratí, pričom musí zachovať zmluvu požiadaviek a odpovedí MCP.

## Referencie

- [Požiadavky na transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Čo ďalej

**Predchádzajúce:** [kontextové inžinierstvo](../mcp-contextengineering/README.md) ·
**Nasledujúce:** [funkcie protokolu](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->