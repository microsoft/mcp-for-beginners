# Tööriistade arendus

See õppetund järgib [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kasuta CPythonit **3.13.17**, **mcp 2.3.0**, ja valikulist Inspectorit **2.18.0**.
Kõik tööriistad asuvad [kanoonilises serveris](../../../../11-MCPServerHandsOnLabs/solution/server.py); ära koosta
osalistest koodinäidetest teist rakendust.
Arvesta 45–90 minutiga, seadistusaega arvestamata. Lõpeta
[serveri teostus](../05-MCP-Server/README.md) ja installi
[testimisnõuded](../solution/README.md#run-without-external-services).

## Õpieesmärgid

- Kavanda valideeritud parameetritega tööriistu.
- Rakenda SQL-süstimise suhtes vastupidavat andmebaasipöördust.
- Paku kasulikku skeemi enesevaatlust.
- Koosta kohandatud müügianalüütika.
- Too vead selgelt esile ja toimi ilma väljamõeldud andmeteta.
- Piira tööriista töömahtu ja mõõda jõudlust.

## Vali kitsas leping

| Tööriist | Nõutavad ärilised argumendid | Tulemus |
| --- | --- | --- |
| `health` | `store_id` | Andmebaasi valmisolek |
| `schema` | `store_id` | Nähtava jaemüügi tabeli/veeru metaandmed |
| `sales_summary` | `start`, `end`; `store_id` MRTR-i kaudu esitatud või valitud | 50 suurima tootetulu koondnäitajad |
| `search_products` | `store_id`, `query`; valikuline piiratud `limit`, `mode` | Semantilised või hübriidsed tootete vasted |
| `recommend_products` | `store_id`, positiivne `product_id`; valikuline piiratud `limit` | Sarnased lubatud tooted, lähteproduksti kaasamata |

Kuupäevad määravad poolavatud ajavahemiku `[start, end)` kuni 366 päeva. Otsingu
tekst on 1–1000 tähemärki; tulemuste piirangud on 1–50. Poe identifikaatoritel on
piiratud kuju, kuid **juurdepääsu annab volitaja lubatud loend,**, mitte see kuju.

Ainult lugemiseks mõeldud tööriistade annotatsioonid aitavad hostidel otsuseid teha. Need ei jõusta
õigusi. Seda teevad autoriseerimine, kirjutuskaitstud tehingud, ainult SELECT-i lubavad õigused, RLS
ja parameetrite sidumine.

## Asenda suvaline SQL nimega päringutega

Rakendus toetab skeemi avastamist ja tulude analüüsi selgesõnaliste
toimingute kaudu. Mudel ei saa SQL-i esitada, ühenduse
rolli valida, RLS-i konteksti otse määrata ega suvalisi identifikaatoreid esitada.

Vaata üle `SALES_SQL` ja `SEARCH_SQL` failis [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Poe ID-d, kuupäevad, vektorid, tekst ja piirangud seotakse väärtustena. Märksõnade blokeerimisloend
või „ainult SELECT” stringikontroll pole SQL-i parser ega turvapiir.

Uue aruande lisamiseks määra selle äriparameetrid, kirjuta fikseeritud päring,
piira selle rentnikuühendusi ning testi enne tööriista registreerimist autoriseerimist ja SQL-i sidumist.
Kui identifikaatorid peavad muutuma, seo väike selgesõnaline enum fikseeritud SQL-i
fragmentidega; kohatäited seovad väärtusi, mitte SQL-i süntaksit.

## Järgi MRTR-i voogu

Kutsu `sales_summary` kuupäevadega, kuid ilma poeta:

```json
{
  "name": "sales_summary",
  "arguments": {
    "start": "2026-01-01",
    "end": "2027-01-01"
  }
}
```

See on tööriistakutse parameetriobjekt, mitte täielik töötlemata JSON-RPC ümbris.
SDK lisab praeguse päringu metaandmed.

Server tagastab `input_required` koos `inputRequests.store` kirjega, mille
meetod on `elicitation/create` ja mille `params.requestedSchema` on objekt
skeem. Ühilduv klient küsib valiku, seejärel kordab sama tööriista kutset
ja argumente koos `inputResponses`ga. Kajasta läbipaistmatud väärtused `requestState` muutumatuna, kui
SDK need tagastas.

Käitleja kasutab `ctx.input_responses` ja `types.ElicitResult` Pythonis,
mitte juhtmevormingus camelCase-atribuudi oletusi. See kontrollib aktsepteerimist/keeldumist/tühistamist,
valideerib valitud väärtuse ja autoriseerib enne päringu tegemist uuesti. Andmebaasi
toiminguid ei tehta küsimise ega tühistamise ajal.

Praegune voog ei vaja rakenduse jätkukäepidet: kuupäevad jäävad
selgesõnaliseks ning poe vastus pole volitus. Ära usalda taasesitatud ega
soovimatuid sisendvastuseid autoriseerimisena. Kui hilisem harjutus lisab
kinnitust nõudva töö, seo kinnituse/olek autentitud kutsujaga ja
täpse toiminguga; see poe valimise näide ei anna luba kõrvalmõjudeks.

## Tagasta faktid ja kasulikud veateated

Aruanne kasutab `CallToolResult` inimloetava sisuga
`structured_content`. Teised tööriistad tagastavad sõnastikke, mille SDK mähendab
praegustesse tulemustesse. Keelatud pood, vigane vahemik, puuduv manus või sõltuvuse
tõrge on viga, mitte edukas tühi asendus.

Otsing ei tagasta manusteenuse tõrke korral vaikselt märksõnaotsingu tulemusi.
Muuda tõrge nähtavaks, et host saaks seda selgitada, selgesõnalise ja
piiratud poliitika alusel uuesti proovida või valida teise tööriista. Ära leki mudelile teenusepakkuja vastuseid ega
andmebaasiühenduse üksikasju.

## Harjuta

Käivita `solution`alt MRTR-i ja valideerimistestid:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

Võrdle puuduva poe, tühistatud poe ja volitamata poe kutseid failis
[testi lähtekood](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py). Veendu
et Seattle’i-piiranguga kasutaja Redmondi valik ei puuduta ei
hoidlat ega teenusepakkujat.

Koosta piiratud laoseisu aruanne, kasutades olemasolevat toote laoseisu veergu.
Kirjelda enne lisamist autoriseerimis- ja väljundleping. Mõõda
päringut tegelikel andmetel, mitte ära käsitle väikseid võrguühenduseta testide aegu koormus-
testide tulemustena.

Kontrolli arusaamist: poe küsimine MRTR-i kaudu annab sisendi,
mitte õigusi. Server peab valitud poe autoriseerima enne hoidla või teenusepakkuja
kasutamist.

## Mida õppisid

Head tööriistad pakuvad äritoiminguid, mitte toorest volitust.
[Eelmine: serveri teostus](../05-MCP-Server/README.md) |
[Järgmine: semantiline otsing](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->