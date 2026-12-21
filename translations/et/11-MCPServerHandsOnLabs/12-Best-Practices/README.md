# Parimad tavad ja optimeerimine

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kasuta CPythonit **3.13.17**, **mcp 2.3.0**, ja valikulist Inspectorit **2.18.0**.
Lõpeta [ühine lahendus](../solution/README.md) enne lõputööd.
Arvesta 45–90 minutiga, millele ei lisandu seadistamine ja ettevalmistamine. Vaata enne läbi eelnevad
laborid. Reaalajas andmete otsingu, andmebaasi, pakendamise ja pilveülesanded nõuavad
vastavaid valikulisi sõltuvusi.

## Õpieesmärgid

- Rakenda mõõtmistel põhinevaid jõudluse optimeerimisi.
- Tugevda rakenduse, identiteedi, võrgu ja andmebaasi kaitsepiire.
- Kavanda skaleeritavaid juurutusmustreid.
- Loo seire-, hooldus- ja taastamisprotseduurid.
- Ohja kulusid, varjamata tõrkeid.
- Panusta MCP kogukonda viisil, mis võimaldab täiustusi korrata.

## Optimeeri tõendite põhjal

Hoia häälestamise käigus alles nimega päringute ja tenant'ite piirangud. Alusta
päringuplaanidest, ühendusekogu ooteajast ja teenusepakkuja latentsusest teadaoleva andmestiku korral. Säilita
indeksi, vahemälu või järjestusmuudatuse võrdlemisel täpsed tulemused ja tenant'ite eraldatus.

Ära keela järjestikuseid skaneeringuid globaalselt, ära määra tavaliste ühendusekogu päringute korral serveriõigusi nõudvaid seadeid ega
suurenda ühendusekogu limiite üksnes protsessorituumade arvu põhjal. Arvesta
kõigi replikate, andmete sissevõtuprotsesside, hooldustoimingute ja allavoolu teenuste kvootidega.
Aegumistähtaja ületamine ja tühistamine peavad ühenduse tagasi pöörama ja vabastama.

Vahemällu salvestamine loob uue andmepiiri. Seo tulemused tenant'i, autoriseerimise seisukohalt olulise
identiteedi/poliitika versiooni, päringuargumentide ja mudeli/korpuse versiooniga, kui see on asjakohane.
Piira vahemälu suurust ja säilitusaega. Juurdepääsu tühistamine ja andmete uuendamine vajavad vahemälu kehtetuks tunnistamist.
Õpperakendus väldib sihilikult protsessipõhist globaalset tulemuste/manuste vahemälu,
nii et varjatud vahemälu ei saa ühe andmelao tulemusi teise lekitada.

## Säilita turvamudel

Vaata [turvalisuse labor](../02-Security/README.md) üle enne mis tahes võrgupääsupunkti avalikustamist.
tootmiskeskkonna kontrollnimekiri hõlmab kehtivaid OAuthi metaandmeid,/PKCE-d,/ressursiindikaatoreid, väljastaja vastuse täpset valideerimist, sihtrühma kontrolli, tokenite
läbipääsu keelamist, Host- ja
Origin-päiste,/DNS-i/kaitset, vähimaid õigusi, parameetritega SQL-i,
tenant'ite suhtes ohutuid võtmeid ja tegelikke RLS-i negatiivseid teste.

Ükski mudeli/tööriistaargument ei anna andmelaole ligipääsu. Jätkutunnus peab olema
selgesõnaline, kutsujaga seotud, piiratud ulatusega, aeguv ja tühistatav ning õigused tuleb
iga kasutuskorra ajal uuesti kontrollida. Ära kunagi käsitle requestState'i, avastusmehhanismi, andmebaasi seadet
ega püsivat ühendust identiteeditõendina.

Hoia käituskeskkonna, andmete sissevõtu, migratsiooni, varunduse ja juurutuse identiteedid lahus.
Vaheta autentimisandmeid kinnitatud operaatori töövoo järgi ja kontrolli, et vanad
autentimisandmed/ega nendega seotud tunnused enam ei toimi. Ära vaheta päris autentimisandmeid ega nõrgenda
turvaseadeid õppetunni vaikimisi testikäskluse osana.

## Kavanda töökindel käitamine

Vii muutmatud artefaktid järgmisse keskkonda koos lähtekoodi versiooni, sõltuvuste lahenduse,
käivitatud testide tõendite ja teadaolevate puudujääkidega. Kontrolli SDK
uuendamise järel protokolli käitumist: avastamist, nõutavaid tulemusetüüpe, versioonivigu, MRTR-i ja päringu
metaandmeid tuleb käsitleda vaadeldava käitumisena, mitte pelgalt paketiversiooni kontrollruuduna.

Hoolda testitud varukoopia/taastamise juhendit, tõrkevaruplaani ja tagasipööramise artefakti,
valves olevat vastutajat, säilituspoliitikat ja piiratud korduspäringute poliitikat. Eelarves arvesta logide,
andmebaasi salvestusruumi,/indeksite, manuste, võrgunduse ja jõudeoleku võimsusega. Teenusepakkuja
tõrge ei anna õigust tagastada väljamõeldud manuseid ega väita, et tühi tulemus on
edukas.

Pilve juurutamine, hostide koostalitlus ja teenusetaseme eesmärgid nõuavad
kontrolle vastavas keskkonnas.

## Lõputöö hindamine

| Ülesanne | Vastuvõtutõendid |
| --- | --- |
| Käivita ametlik klient | Kehtiv avastamine ja struktureeritud aruanne eeldatavate seemneandmete koguarvudega |
| Näita MRTR-i | Küsimuste voor ilma andmebaasitööta; aktsepteerimise ja tühistamise tulemused |
| Keeldu volitamata andmelaost | ühtegi hoidlapakkuja/väljakutset ei tehta ja tagastatakse selgesõnaline viga |
| Kontrolli SQL-i sidumise/konteksti | Võrguta lepingutestid ja tegelik ühe ühendusega ühendusekogu RLS-test |
| Võrdle otsingutulemusi | volitatud semantilisi/hübriidtulemusi ning mõõdetud asjakohasuse kogumit päris manustega |
| Häälesta päring | Enne-/ja pärast-plaanid, sama korrektsus ja realistlikud latentsusandmed |
| Pakenda rakendus | Üle vaadatud tõmmise sisu, mittejuurkasutajana käitamine, manustatud autentimisandmete puudumine |
| Kavanda kaugjuurutus | Testitud tokeni,/Origin-päise ja/tenant'i piiri kaitse enne sissetuleva liikluse avamist |
| Harjuta käitamist | Taastamise tulemus, tagasipööramise kriteeriumid, häirete eest vastutaja ja tundlikest andmetest puhastatud telemeetria |

Enne lõputöö lõpetatuks lugemist tee ära kõik asjakohased kontrollid.
Ainuüksi võrguta testikomplekti läbimine ei tõenda andmebaasi ega/pilve käitumist
ega tootmiskõlblikkust.

## Panusta vastutustundlikult

Esita muudatused koos minimaalse taasesitusega, praeguse SDK/spetsifikatsiooni versiooniga, selgesõnaliste
testikäskluste ja iga näite allikaga. Järgi hoidla
[kaastöö juhendit](../../CONTRIBUTING.md) ning
[turvapoliitikat](../../SECURITY.md) sobiva teavituskanali leidmiseks.

Edasiarendusena lisa üks piiratud äriraport või hinda teistsugust
otsingustrateegiat. Ära muuda serverit suvaliste SQL-päringute jaoks paindlikumaks
pelgalt demo laiendamise eesmärgil.

## Mida õppisid

Kogu lahendustee ühendab tänapäevase MCP kasutuse, selgesõnalised õigused, ühtse
andmebaasimudeli, päris otsinguadapterid ja tõenduspõhise käitamise.
[Eelmine: seire](../11-Monitoring/README.md) |
[Järgmine: moodul 12](../../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->