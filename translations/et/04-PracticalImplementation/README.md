# Praktiline teostus

[![MCP-rakenduste loomine, testimine ja juurutamine](../../../translated_images/et/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

Kasuta allolevat versioonitud lähtekoodi, kui videos näidatakse SDK vanemat süntaksit.

Selles peatükis rakendame MCP kontseptsioonid töötavate tööriistade, ressursside, viipade ja
klientidena. Alusta kohaliku näitega, katseta selle protokollikäitumist ja seejärel
kaalu kaugjuurutuseks vajalikke lisakaitsemeetmeid.

See õppetund käsitleb versiooni [MCP spetsifikatsioon 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tase:** Kesktase. **Eeldatav harjutamise aeg:** 60–120 minutit,
ilma seadistamisele, allalaadimisele ja pilveressursside ettevalmistamisele kuluva ajata.

## Enne alustamist

Läbi [testimise](../03-GettingStarted/08-testing/README.md) ja
[juurutamise](../03-GettingStarted/09-deployment/README.md) õppetunnid.
Peaksid oskama käivitada kohaliku serveri, kasutada klienti tööriista kutsumiseks ja
selgitada, miks kaugjuurdepääs vajab autentimist ja autoriseerimist. Vali
üks keel, mida oskad lugeda; kõiki käituskeskkondi pole vaja installida.

SDK ehk **tarkvaraarenduskomplekt** ((software development kit)) on teekide kogum tarkvara loomiseks.
Tarkvara. **stdio ehk** (standardne sisend/ja väljund) võimaldab kliendil vahetada sõnumeid
käivitatava protsessiga. Vahemälu ehk **cache** salvestab tulemuse võimaliku taaskasutamise jaoks;
vahemälu metaandmed annavad kliendile teada, kas ja kui kaua ta võib tulemust uuesti kasutada. Lüüs ehk
**gateway** asub kliendi ja serveri vahel ning saab võrgupäringuid kontrollida või suunata.
Päringud.

## Õpieesmärgid

Selle õppetunni lõpuks oskad:

- Rakendada MCP funktsioone ametliku SDK abil.
- Siluda ja testida tegelikku kliendi-serveri suhtlust.
- Luua korduskasutatavaid tööriistu, ressursse ja viipasid.
- Kavandada mitut tööriista ühendavat töövoogu.
- Selgitada lehekülgede kaupa laadimist, tõrgete käsitlemist ja kaugjuurutuse piire.

## Harjutus: vali üks näidis

1. Vali üks rida ja järgi selle seadistus- ning testimisjuhiseid. Python on
   hea lähtekoht, kui soovid näha serverit ja klienti koos.
2. Leia üks registreeritud tööriist ja jälgi selle sisendeid kliendikutses
   ning tulemuses. Seejärel leia ressurss või viip, kui näidis seda pakub.
3. Käivita näidise testides vigase sisendi kontroll. Tee kindlaks, kas
   tegemist on valideerimisvea, tööriista vea või ühenduse probleemiga.
4. Seejärel naase allpool oleva harjutuse ja teadmiste kontrolli juurde.

Näidiste README-failides kasutatakse PowerShelli käske; käivita need
juhistes märgitud kataloogidest. Seadistus ja sõltuvused olenevad keelest.

| Näidis | SDK siht | Käituskeskkonna siht | Fookus |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | .NET SDK `10.0.404` | HTTP-server ja kohalik Aspire'i orkestreerimine |
| [Java](samples/java/containerapp/README.md) | Java SDK `2.2.0`, Spring AI `2.1.0` | JDK `25.0.5.1+2`, Maven `3.9.16` | Springi integratsioon ja teenusepakkujate piirid |
| [JavaScript](samples/javascript/README.md) | Modulaarne server/klient `2.4.0` | Node.js `26.14.0` | Lõpetamistööriist, ressursimall, sündmused |
| [TypeScript](samples/typescript/README.md) | Modulaarne server/klient `2.4.0` | Node.js `26.14.0` | Tüübistatud vaste ja jagatud protokollitestid |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Tööriistad, ressursid, viibad, täielik klient |
| [Lehekülgede kaupa laadimine](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Piiratud kataloogilehed ja valideeritud kursorid |
| [Vahemällu salvestamine](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | `ttlMs` ja `cacheScope` vihjed, vahemälurežiimid, jagatud salvestid |

Need on valideerimise sihid, mitte lubadus, et iga väline host või
teenus seda versiooni toetab. SDK väljalasete ja protokolli versiooninumbrid on
erinevad. Järgi iga näidise enda seadistusjuhiseid ja kontrolli tõendusmaterjali.

Node'i ja Pythoni lõpetamistööriistad kasutavad `demo-model` ja simuleeritud vastuseid.
Need ei pöördu teenusepakkuja poole ega tõesta tegeliku mudeli kvaliteeti, latentsust või märgiloendust.
Testides kasutatakse asjakohastel juhtudel teenusepakkuja piiride asemel testasendusi; reaalajas pilvekutsed
on eraldi kontrollid.

Ametlikud viited:

- [SDK ülevaade](https://modelcontextprotocol.io/docs/sdk)
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Kehtiv spetsifikatsioon](https://modelcontextprotocol.io/specification/2026-07-28/)

## Serveri põhielementide rakendamine

**Ressursid** avaldavad konteksti URI-de kaudu. Loetle ressursid või ressursimallid,
seejärel loe konkreetset URI-d. Pythoni näidis avaldab `models://` ja
`greeting://{name}` malli. Ressursile juurdepääs vajab endiselt autoriseerimist, kui
andmed pole avalikud.

**Viibad** pakuvad korduskasutatavaid sõnumeid, mida rakendus saab mudelile esitada.
Pythoni viip `review_code` lisab esitatud koodi ülevaatuspäringusse; see ei käivita koodi ega tee
ülevaatust ise.

**Tööriistad** avaldavad sisendskeemidega kutsutavaid toiminguid. Mudel võib teha
kutsumise ettepaneku, kuid host juhib täitmist, kasutaja heakskiitu ja juurdepääsu. Valideeri
argumendid, autoriseeri soovitud toiming ja tagasta tõrke korral nähtav veateade.
Ainuüksi skeemi valideerimine ei anna toiminguks luba.

Kopeerimise asemel vaata lingitud lähtekoodi, mitte ära kasuta vanemaid `.tool(...)`, lähtestamise
või serverilt kliendile tagasihelistamise fragmente. Node'i näidetes kasutatakse SDK modulaarset
registreerimist ja tänapäevast `serveStdio` sisendpunkti. Pythoni klient lukustab
versiooni ja saadab avastuspäringu selgesõnaliselt, vältides nii SDK sünteetilist
lukustatud avastuspäringu vahemälu.

## Protokolli käitumise testimine

Tänapäevane protokoll ei kasuta `initialize`,
`notifications/initialized`ega `Mcp-Session-Id`. Iga päring sisaldab oma
versiooni ja kliendi metaandmeid. Serverid rakendavad `server/discover`, tagastavad
serveri metaandmed ja lükkavad toetamata versioonid tagasi.

Testid käivitavad päris kliendid ja serverid. Mõned vahetavad sõnumeid
stdio kaudu protsesside vahel; teised saadavad HTTP-päringuid loopback-aadressile, mis
jääb sinu enda arvutisse. Mõnes testis vaadatakse üle ka algsed sõnumid,
sealhulgas tulemuse tüüp ja vahemälu metaandmed, mitte ainult Inspectori
vormindatud kuva.

Node'i jagatud testikomplekt paigaldab mõlemad keelevariandid, koostab TypeScripti
ja käivitab JavaScriptist ühe korra. Pythoni testikomplekt käivitab ka lehekülgede kaupa laadimise
ja vahemällu salvestamise programmid. Täpsed käsud leiad nende README-failidest.

stdio-serverite logid peavad jääma stdout'ist välja. Enne uuesti proovimist tuvasta tõrke põhjus;
kirjutustoimingu kordamine ilma rakenduse toimingu võtme ja lepitamiseta võib
kõrvalmõju uuesti käivitada. Toimingu võti on identifikaator, mille abil rakendus
tunneb ära sama kirjutustoimingu korduspäringud; server peab kaitse toimimiseks võtit kontrollima ja salvestama.
Lepitamine tähendab kontrollimist, kas kirjutustoiming jõudis juba rakenduda, enne kui otsustad, mida edasi teha.
Suuremate kirjete
loendite puhul järgi [lehekülgede kaupa laadimise harjutust](pagination/README.md).

## Inspectori CLI seadistus

Inspector on valikuline tööriist MCP-serverile päringute saatmiseks; näidiste testid
ei vaja seda. Järgi [lähtekoodist koostamise juhiseid](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
Inspectori koostamiseks `2.18.0`, seejärel määra CLI tee PowerShellis:

```powershell
$env:INSPECTOR_CLI = $inspector
```

Naase valitud näidise kataloogi ja käivita dokumenteeritud CLI-käsud.
Määra alati `--protocol-era modern`: muidu kasutavad ajutised käsud vaikimisi
pärandversiooni. `--connect-timeout 15000` väärtus on millisekundites. Kasuta üht mitmeväärtuselist
`--tool-arg` suvandit mitme `key=value` argumendi jaoks.

See koostab CLI, mitte interaktiivse veebirakenduse. Kasuta ainult
mittetundlikke näidisandmeid ja vaata sõltuvused üle enne privaatsete andmete kasutamist.

## Kaugjuurutuse turvamine

Kohalikud stdio-näited eeldavad usaldusväärselt käivitatud protsessi. Kui paigutad ühe neist
võrgukuulaja taha, ei lisandu sellega automaatselt autentimine ega autoriseerimine.
Streamable HTTP puhul peavad iga päringuga kaasas olema sobivad `Mcp-Method` ja vajaduse korral
nõutavad `Mcp-Name` päised. Lüüs peab säilitama päringu sisu ja nõutud
metaandmed, valideerima või edastama sobiva autentimisväljakutse ning
mitte tooma tagasi eemaldatud seansi ID-d ega pärandversiooni `/sse` voogu.

Üks lüüsi näide on Azure API Management. See saab rakendada poliitikaid ja
piirata päringusagedust, kuid server peab endiselt kontrollima, kas luba anti
selle serveri jaoks ja kas helistajal on õigus soovitud toimingut teha. Ära edasta
teisele ressursile mõeldud luba muutmata kujul allavoolu teenusele.
Eemalda logidest mandaadid ja tundlikud päringukehad.

Pärast kohaliku näidise edukat läbimist tee järgmine juurutusharjutus:

1. Vali HTTP-näidis ja dokumenteeri selle tegelik port, lõpp-punkt ning käituskeskkond.
2. Paki praegune lähtekood, mitte pärandversiooni väline mall, mille protokolliga ühilduvust eeldatakse.
   Hoia saladusi platvormi saladuste hoidlas.
3. Seadista HTTPS ja autoriseerimine enne avaliku juurdepääsu avamist. Kontrolli, et
   luba oleks mõeldud sellele serverile ja annaks ainult õigused, mida
   helistaja vajab.
4. Seadista lüüsi päringu/päiste käsitlemine ja päringute suuruse piirangud,
   täitmisaeg ning päringusageduse piirangud.
5. Kontrolli päris SDK-kliendiga lüüsi kaudu avastamist ja lubatud toimingut.
   Kontrolli ka, et puuduvad load, vale sihtaadress, ebapiisavad
   õigused ja vastuolulised meetodi/nime päised põhjustavad tõrke.
6. Katseta puhastamist, mandaatide vahetamist ja jälgitavust ilma
   lubasid või töötlemata privaatset sisu logimata.

Kohalikud näited ei seadista kaugjuurutust, identiteedipakkujat
ega lüüsi poliitikat. Kontrolli neid eraldi enne teenuse avalikustamist.
Ressursside ettevalmistamine võib põhjustada kulusid; kasuta testtellimust ja kustuta
ressursid pärast kasutamist.

Enne juurutamist tutvu [autoriseerimise spetsifikatsiooni](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ja [turvalisuse õppetundidega](../02-Security/README.md) .

## Harjutus

Kavanda oma valdkonna probleemi jaoks töövoog:

1. Määra kolm või neli kasulikku toimingut ja nende jaoks vajalikud õigused.
2. Joonista, kuidas host, mudeliteenuse pakkuja, MCP-klient ja server suhtlevad.
3. Rakenda üks toiming, kasutades käivitatava näidise tegelikku SDK-mustrit.
4. Lisa viip, mis kirjeldab selle kasutamist lisavolitusi andmata.
5. Testi edukat täitmist, vigast sisendit, keelamist ja korduspäringut.
6. Otsusta, milline olek vajab selgesõnalist tunnust, aegumist või toimingu võtit.

## Kontrolli oma arusaamist

1. Mis vahe on tööriistal, ressursil ja viibal?
2. Miks ei anna ainuüksi skeemi valideerimine tööriistakutseks luba?
3. Mida peab klient lehekülgede kaupa laadimisel kursoriga tegema?

**Kontroll:** Tööriist sooritab toimingu, ressurss annab konteksti ja
viip pakub korduskasutatavaid sõnumeid. Autoriseerimine otsustab eraldi, kas
helistajal on õigus toimingut teha. Saada kursor muutmata kujul tagasi, kuni
server järgmist kursorit enam ei tagasta.

## Kokkuvõte ja järgmised sammud

Oled jälginud kohalikku MCP-toimingut ja kaalunud, mis muutub võrgu
piiril. Jätka harjutustega [lehekülgede kaupa laadimise](pagination/README.md) ja
[vahemällu salvestamise](caching/README.md) kohta ning rakenda seejärel õpitut
jaotistes
[parimad tavad](../08-BestPractices/README.md) ja
[juhtumiuuringud](../09-CaseStudy/README.md). Põhjalikuma valikulise suuna jaoks vaata
[edasijõudnute teemasid](../05-AdvancedTopics/README.md).

**Eelmine õppetund:** [MCP-serverite juurutamine](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->