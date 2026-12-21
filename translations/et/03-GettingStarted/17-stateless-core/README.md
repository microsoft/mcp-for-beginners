# Olekuta päringud ja selgesõnalised käepidemed

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Loo serveris A ostukorv ja lisa seejärel serveris B dokument. Lihtne
ringjaotusega lüüs vahetab päringute vahel serverit, kasutamata kleepuvat marsruutimist. Ostukorv on
rakenduse andmed, mitte protokolliseanss.

## Õpieesmärgid

- Avasta server STDIO kaudu ja vali toetatud protokolliversioon.
- Saada sõltumatud päringu metaandmed ja vastavad HTTP-marsruutimise päised.
- Edasta serveri loodud käepide päringute vahel ja volita iga kasutuskord.
- Asenda Roots lubatud dokumentide loendist pärit argumendiga.
- Jälgi `resultType`, privaatse vahemälu vihjeid ja versioonivigu juhtmes.

## Eeldused

Läbi [oma esimese serveri](../01-first-server/README.md) ja
[oma esimese kliendi](../02-client/README.md). Vali üks kohalik teostus:

| Keel | Käituskeskkond | Lukustatud SDK | Juhised |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Pythoni lahendus](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modulaarsed paketid 2.4.0; Node'i adapter 2.1.2 | [TypeScripti lahendus](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` ja ASP.NET Core'i integratsioon 2.4.1 | [C# lahendus](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (kaasaegne API) | [Java lahendus](solution/java/README.md) |
| Rust | Rust 1.100.1, edition 2024 | `rmcp` 3.12.1 | [Rusti lahendus](solution/rust/README.md) |

Pilveressursse, mudeli API-t ega privaatseid mandaate pole vaja. Esimesed
toetavad stabiilsed SDK versioonid on kirjas
[toe miinimumversioonide tabelis](../../working/mcp-2026-07-28-migration.md#sdk-support).
Need näited kasutavad uuemaid hoidla sihtversioone, mitte ei alanda neid miinimumversioonideni. Kõik viis serverit läbivad samad
ja `test_protocol.py` juhtmetaseme kontrollid. Java ja Rusti pordid katavad ainult põhivahetuse: avastamise, päringupõhised
`test_transcript.py` , järjestatud
ja ostukorvi käepideme. Nende README-failides on loetletud, mida need ei hõlma. `_meta`, `-32022`ja `tools/list`,
ning ostukorvi käepideme. Nende README-failides on loetletud, mida need ei hõlma.

## Harjutuse käivitamine

Järgi valitud lahenduse kaustas selle häälestusjuhiseid. Käivita esmalt klient:
see käivitab päris STDIO-serveri ja kontrollib avastamist, selle asemel et eeldada, et
paketi versiooni lukustamine tõendab ühilduvust. HTTP-režiimis käivita server ühes terminalis
ja käivita klient käsuga `--url http://127.0.0.1:8017/mcp` teises.

HTTP-programm käivitab ühe protsessi sees kaks sõltumatut MCP-kuulajat ja lüüsi.
Mõlemad kuulajad kasutavad piiratud mahuga rakenduse andmehoidlat. Väljundis kuvatakse:

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

Klient loob ostukorvi ja edastab selle ettearvamatu `basket_id` väärtuse
`add_document` koos `document: "guide"`-ga. Väljund sisaldab `guide`; Python kuvab ka
selle, et `Created on A; continued on B` (järjekorda saab muuta).
Protokollitestid kinnitavad, et loomine ja jätkamine jõuavad igas keeles eri
koopiateni.

Iga HTTP-päring sisaldab `Mcp-Method`, `MCP-Protocol-Version`-t ning juhul, kui kasutatakse
`tools/call`, `Mcp-Name`-t. Lüüs säilitab need päised; SDK kontrollib
neid JSON-RPC ümbrisega. Metaandmed sisaldavad protokolliversiooni, kliendi
võimekust ja kliendi teavet igas **päringus** .

## Olulised piirangud

> [!WARNING]
> Avalikud stringid `Bearer local-alice` ja `Bearer local-bob` on õpetlikud
> identiteedid, mitte tootmiskeskkonna autentimine. Iga kohalik kasutaja, kes neid teab, saab
> esineda kummagi identiteedina. Kõik kuulajad seovad end loopback-aadressiga, piiravad Host-päist
> ja aktsepteerivad ainult `http` päiseid väärtusega `localhost` või `127.0.0.1`.
> Tühjad, vigased ja muud Origin-väärtused lükatakse tagasi. Ära avalda neid lõpp-punkte ega suuna nende liiklust tunneli kaudu.
> Ära avalda neid lõpp-punkte ega suuna nende liiklust tunneli kaudu.

STDIO protsessipiir tagab fikseeritud identiteedi `local-process`.
Ei `clientInfo` ega tööriista argument ei määra identiteeti. Tundmatu
HTTP õppeotstarbeline mandaat lükatakse tagasi enne SDK käitlejat.

Ostukorv kuulub selle loojale, aegub viie minuti pärast ja sisaldab ainult lubatud loendis olevaid dokumendivõtmeid. Teine identiteet ei saa seda kasutada. Mõtle
sellele kui nõude piletile, mitte võtmele kellegi teise ostukorvi juurde: see ütleb
`basket_id` serverile, millist ostukorvi sa mõtled, kuid see ei tõenda, et sul on luba seda kasutada. Server
kontrollib iga päringu puhul helistaja identiteedi vastavust ostukorvi omanikule.
Server kontrollib iga päringu puhul helistaja identiteedi vastavust ostukorvi omanikule.
`../private.txt`
ei ole avatav failitee, vaid tundmatu võti. Lisamise kordamine ei tekita duplikaate. Andmehoidlas on kuni 100 aktiivset ostukorvi ja see tühjeneb taaskäivitamisel.
Andmehoidlas on kuni 100 aktiivset ostukorvi ja see tühjeneb taaskäivitamisel.

See **ei ole** hajuspüsivuse näide: eri protsessid vajaksid
ühist andmebaasi, mis toetab atomaarset autoriseerimist ja uuendamist. Käepideme loomine
ei ole idempotentne; ära korda seda pimesi pärast ebaselget vastust.

## Ühilduvuse, vahemällu salvestamise ja tõrgete jälgimine

Tavalised tulemused sisaldavad `resultType: "complete"`-t. Avastamise/loenditulemused näitavad
SDK vahemäluvihjeid; selles harjutuses jäävad tööriistade loendid väärtusele `ttlMs: 0`,
`cacheScope: "private"`-ks. Harjutus ei teosta vahemälu ega taga vahemälust tabamiste
isoleeritust. Ära jaga kunagi helistajapõhiseid vahemällu salvestatud andmeid üksnes sellepärast, et meetodi
nimi kattub.

Testid saadavad uues STDIO protsessis toetamata versiooni ja eeldavad vastuseks
`-32022`-t, seejärel näitavad kehtivat HTTP-päringut pärast versiooni tagasilükkamist.
Pythoni klient demonstreerib lisaks seda kirjutuskaitstud taastumist otse.
TypeScripti automaatne läbirääkimine lubab ainult `2026-07-28`; C# fikseerib selle versiooni.
Ükski neist ei lange vaikselt tagasi pärandkäepigistusele.

Samad testid kontrollivad tööriistade stabiilset järjestust, puuduvad metaandmed (`-32602`),
ja nimega päiste mittevastavust (`-32020`), privaatset omandiõigust, keelatud dokumendi
võtmeid, korduvaid lisamisi ning tegelike SDK klientide HTTP metaandmeid. Läbipaistev
testisalvesti edastab päringud päris SDK serveritesse ega asenda neid
MCP serveri maketiga. Eraldi tükeldatud päringud läbivad lüüsi otse,
ilma salvestita. Päringu puhvrisse laadimisel eemaldab TypeScripti
lüüs sissetulevad raamimispäised, et `fetch` raamistaks järgmise hüppe.

## Inspector ja lähtekoodi päritolu

Kasuta keele README-failis olevaid Inspector 2.18.0 käske. Vali selgesõnaliselt
kaasaegne režiim: Inspectori vaikevalik on pärandrežiim. `tools/list` peaks näitama
`create_basket` ja `add_document`; `tools/call create_basket` tagastab käepideme.
Inspectori käsk käivitab uue STDIO protsessi, seega ei säili käepide
eraldi CLI käivituskordade vahel. Kasuta selle voo jaoks SDK klienti või teste.

Kasutatud API allikad:

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` ja
  `src/mcp/server/mcpserver/server.py`
  ([väljalase](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([lähtekood](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([lähtekood](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

Vaata [versioonimise reegleid](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
ja [aegunud funktsioonide registrit](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Salvestatud käivitused ja piirangud on kirjas [migratsiooniaruandes](../../working/mcp-2026-07-28-migration.md).

## Mis järgmiseks

Jätka teemaga [kasutaja sisend mitme edasi-tagasi suhtluse jooksul](../18-multi-round-trip/README.md),
naase [mooduli õpitee juurde](../README.md#your-learning-path), või uuri
[otse teenusepakkujaga suhtlevaid kliente](../03-llm-client/README.md) mudelite integreerimiseks.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->