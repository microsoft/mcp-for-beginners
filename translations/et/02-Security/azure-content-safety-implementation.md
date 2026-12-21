# Azure Content Safety rakendamine MCP-ga

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28][mcp-spec].
Järgige kehtivaid [autoriseerimisnõudeid](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ja [ametlikke turvalisuse parimaid tavasid](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
Kirjeldatakse integratsioonimustrit, mitte käivitatavat Azure SDK teostust.
Kaasasolev kohaliku autoriseerimise näidis ei juuruta Azure’i ressursse.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Tase:** Kesktaseme disainijuhend. **Eeldatav kestus:** 20 minutit,
ilma seadistamisele kuluva ajata.

**Eeltingimused:** Lugege läbi [Azure Content Safety kontseptsioonid](./azure-content-safety.md)
ja läbige [turvalisuse õppetund](./README.md). **Vahevara** on kood, mis
käivitatakse päringutöötluse osana; **klassifikaator** analüüsib sisu, et tuvastada
võimalikke riske. Klassifikaatori tulemus ei anna autoriseerimist. Vt
[täpsemaid termineid](./README.md#terms-for-the-advanced-references) OAuthi
päringuterminite kohta. Sellel lehel kirjeldatakse, kuhu kontrollid paigutada; see pole käivitatav
Azure SDK teostus. Teenuse seadistamiseks kasutage lingitud Azure’i kiirjuhendit.

## Õpieesmärgid

Pärast selle disainijuhendi lugemist oskate:

- Paigutada sisu kontrollimise ja autoriseerimise päringuvoogu.
- Kirjeldada, mida teha, kui nõutava kontrolli ajalõpp saabub.

> **Käsitletav OWASP MCP risk**: [MCP06 – kavatsusvoo väärkasutamine](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

MCP turvalisuse tugevdamiseks prompt-süstimise, tööriistade mürgitamise ja muude AI-spetsiifiliste haavatavuste vastu on Azure Content Safety integreerimine väga soovitatav. See rakendusjuhend on kooskõlas dokumendiga [MCP turvalisuse tippkohtumise töötuba (Sherpa)](https://azure-samples.github.io/sherpa/) laager 3: I/O turvalisus.

## Integreerimine MCP-serveriga

Azure Content Safety integreerimiseks MCP-serveriga lisage sisuturbe filter päringutöötluse konveierisse vahevarana:

1. Initsialiseerige filter serveri käivitamisel.
2. Autentige iga päring, valideerige ulatused ja argumendid ning kontrollige selle
   `Host`, `Origin`, reserveeritud `_meta`ja peegeldatud HTTP-päiseid.
3. Kontrollige ebausaldusväärset sisu enne tööriista käivitamist. Hoidke toiminguõigused
   sisuklassifikaatori otsusest sõltumatuna.
4. Kontrollige väljaminevat sisu enne selle tagastamist, sealhulgas sisu, mis pärineb
   allavoolu tööriistadelt. Säilitage protokolli `resultType` ümbrik.
5. Salvestage redigeeritud turvasündmused ja andke poliitikarikkumistest märku, kuid ärge
   logige tokeneid, isikuandmeid ega tundlikku algsisu.
6. Kui kontrollimine ebaõnnestub, peatage kaitstud toiming ja tagastage selgesõnaline
   tõrge. Ärge kunagi jätkake nii, nagu oleks turvakontroll läbitud.

MCP `2026-07-28` -l puudub lähtestamise käepigistus ja protokolliseanss. Kasutage
`server/discover` ning selgesõnalisi argumente või identiteediga seotud viiteid. MRTR-i korral
autoriseerige uuesti ja kontrollige sisu iga korduskatse puhul; kontrollige kaitstud
`requestState` enne selle kasutamist. Vt
[päringumudeli kontroll-loendit](./README.md#secure-the-current-request-model).

Sisu kontrollimine võib aidata tuvastada ohtlikku või vaenulikku teksti, kuid see ei saa
tagada tööriistade mürgitamise, andmete väljaviimise ega kahjuliku sisu tuvastamist.
Kasutage eraldi kaitsemeetmetena tööriistade tervikluse kontrolle, juurdepääsu
piiranguid ja väljundi töötlemist.

## Tõrkeolukorra kontrollimine

Oletame, et kontrolliteenus aegub enne, kui tööriist teeb toimingu, mida teie poliitika nõuab kontrollida.
Peatage see toiming ja tagastage selgesõnaline tõrge, selle asemel et käsitleda ajalõppu lubava tulemusena.
Korrake päringut alles siis, kui uus päring on autoriseeritud ja kontrollimine õnnestub.
Uut päringut saab korrata alles pärast selle autoriseerimist ja kontrolli edukat läbimist.

## Azure Content Safety integreerimise parimad tavad

1. **Kohandatud blokeerimisloendid**: Looge spetsiaalselt MCP-süstimismustrite jaoks kohandatud blokeerimisloendid
2. **Raskusastme häälestamine**: Kohandage raskusastme lävendeid vastavalt oma kasutusjuhtumile ja riskitaluvusele
3. **Põhjalik katvus**: Rakendage sisuturbe kontrolle kõigile sisenditele ja väljunditele
4. **Vahemällu salvestamine**: Siduge kontrollitulemused sisu, poliitika,/mudeliversiooni ja
   rentniku piiriga. Järgige `ttlMs`/`cacheScope` MCP tulemuste puhul; ärge kasutage uuesti
   teise põhisubjekti vahemällu salvestatud sisu ega autoriseerimisotsuseid.
5. **Tõrke käsitlemine**: Nõudke kontrollimist eeldavate toimingute korral tõrke korral sulgemist
   kui teenuse ajalõpp saabub või teenus pole saadaval; tagastage selgesõnaline tõrge
6. **Kasutajate tagasiside**: Andke kasutajatele selget tagasisidet, kui sisu turvaprobleemide tõttu blokeeritakse
7. **Pidev täiustamine**: Uuendage blokeerimisloendeid ja mustreid regulaarselt, lähtudes esilekerkivatest ohtudest

Klassifikaatorid ei hoia usaldusväärselt ära igasugust prompt-süstimist. Käsitlege heaks kiidetud
sisu ebausaldusväärsena, rakendage vähimate õiguste põhimõtet, piirake pärast sümbollinkide
lahendamist failisüsteemile juurdepääsu ning nõudke tundlike toimingute puhul inimese heakskiitu.

## Lisaressursid

### OWASP MCP turvajuhised
- [OWASP MCP Azure’i turvajuhend](https://microsoft.github.io/mcp-azure-security-guide/) – põhjalik OWASP MCP Top 10 koos Azure’i rakendusjuhistega
- [MCP06 – prompt-süstimine](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) – üksikasjalikud prompt-süstimise leevendusmustrid
- [MCP turvalisuse tippkohtumise töötuba](https://azure-samples.github.io/sherpa/) – praktilises laagris 3 käsitletakse I/O turvalisuses sisuturvet

### Azure’i dokumentatsioon
- [Azure Content Safety ülevaade](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Prompt Shields dokumentatsioon](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure AI Content Safety kiirjuhend](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)

## Kokkuvõte

Kontrollige sisu eraldi kihina ja peatage kaitstud toimingud, kui nõutav
kontroll ebaõnnestub. Jätkake päringute autoriseerimist ja piirake tööriistade juurdepääsu.

## Järgmised sammud

- Eelmine: [Azure Content Safety kontseptsioonid](./azure-content-safety.md)
- Tagasi: [Turvalisuse õppetund](./README.md)
- Jätkake põhiõpperada: [Lihtne autentimine](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->