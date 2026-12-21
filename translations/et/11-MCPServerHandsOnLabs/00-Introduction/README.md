# Sissejuhatus MCP-i andmebaasiintegratsiooni

See õppetund põhineb [MCP spetsifikatsioonil 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kasuta CPythoni **3.13.17**, ametlikku Pythoni SDK-d **mcp 2.3.0**, ja soovi korral
Inspectori **2.18.0**. Alusta [ühislahendusest](../solution/README.md).
See edasijõudnute praktiline labor kestab 45–90 minutit, seadistamise ja allalaadimisteta. Enne
alustamist läbi [moodul 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
või omanda samaväärne MCP-kliendi/ja serveri kasutamise kogemus. Põhilised Pythoni ja SQL-i oskused tulevad kasuks.

## Õpieesmärgid

- Määratle MCP ja selle eelised andmebaasiintegratsioonis.
- Tuvasta andmebaasiga ühendatud MCP-serveri komponendid.
- Mõista väljamõeldud Zava Retaili ärinõudeid.
- Tunne ära turvalised ja skaleeritavad andmetele juurdepääsu mustrid.
- Tuvasta õpiteel kasutatavad tööriistad ja tehnoloogiad.

## Miks ühendada assistent andmebaasiga?

Mudeli treeningandmed ei sisalda tänase päeva kaupluste müügiandmeid. MCP-host saab
pakkuda mudelile tööriistu, mis kasutavad reaalajas süsteeme, küsida kasutajalt nende kasutamiseks nõusolekut
ja kuvada tulemusi. Host **sisaldab** MCP **klienti** mis otsib üles
ja kutsub välja **serveri.**. Loomulikus keeles vastuse koostab hosti/mudel;
andmebaasiserver tagastab struktureeritud andmeid, mitte piiranguteta agenti.

Zava Retail on väljamõeldud kett, millel on kaupluste juhid, piirkonnajuhid ja
veebipood. Kaupluse juht vajab juurdepääsu oma müügi- ja laoseisuandmetele. Piirkonna
juhil võib olla lubatud juurdepääs mitmele kauplusele. Kumbki roll ei tohiks saada juurdepääsu lihtsalt
selle kaudu, et ta nimetab viipas teise kaupluse.

Kasuta laborite jooksul järgmisi küsimusi:

1. Millised tooted tõid Seattle'is piiratud ajavahemiku jooksul tulu?
1. Millised lubatud tooted sarnanevad toodetega „veekindlad riided aiatöödeks“?
1. Kas ainult Seattle'ile juurdepääsu omav kasutaja saab lugeda Redmondi andmeid, ka pärast nurjunud päringut?

## Laborites kasutatavad mõisted

Usaldatud **identiteet** või konfiguratsioon, mille õigusi
kontrollitakse. Andmebaasi **roll** on kindlate
õigustega PostgreSQL-i identiteet või rühm. Ühenduste **kogum** kasutab piiratud arvu andmebaasiühendusi korduvalt; iga toimingu puhul on siiski vaja eraldi autoriseerimist.
ühendusi; iga toiming vajab endiselt omaette autoriseerimist.
**Standardne sisend/ja väljund (stdio)** ühendab protsesse sisend- ja väljundvoogude kaudu.
JSON-RPC on MCP päringute ja vastuste sõnumivorming.

Üks **vektorrepresentatsioon** on arvude loend, mis esitab sisu sarnasuse
võrdlemiseks. **pgvector** lisab PostgreSQL-ile vektorite salvestamise ja võrdlemise võimaluse.
Otsinguga täiendatud genereerimine (RAG) kasutab mudeli vastuse põhjendamiseks hangitud andmeid. Microsoft Entra ID on identiteediteenus, mida kasutatakse eraldi
mandaadi hankimiseks Azure OpenAI valikulise teenusepakkuja jaoks.
mandaadi hankimiseks Azure OpenAI valikulise teenusepakkuja jaoks.

## Jälgi üht päringut

**Reataseme turve (RLS)** on PostgreSQL-i funktsioon, mis filtreerib ridu
andmebaasipoliitikate abil. Rentnik **on eraldi kaitstud** andmerühm;
selles näites on iga kauplus rentnik. Mitme edasi-tagasi päringuga **päring (MRTR)** võimaldab
serveril küsida puuduvat sisendit ja kliendil toiming selle abil uuesti proovida.
Neid mõisteid käsitletakse järgmistes laborites.

Klient saadab `server/discover`, seejärel `tools/call` koos iga päringu ajakohaste
metaandmetega. `sales_summary` valideerib kuupäevad ja kontrollib, kas taotletud kauplus on usaldatud kasutajale lubatud.
Hoidla võtab ühenduste kogumist ühenduse, alustab kirjutuskaitstud tehingut ja määrab tehingupõhise RLS-i konteksti. PostgreSQL käivitab
fikseeritud parameetritega koondpäringu ja rakendab oma poliitikaid. Server tagastab
struktureeritud ridadega
tulemuse. `complete` struktureeritud ridadega tulemuse.

Järgmine päring peab sisaldama oma argumente ja autoriseerimist. Avastus
ei ole sisselogimine ning varasem kauplusevalik ei anna vaikimisi õigusi. Praegusel
protokollil ei ole identiteedihoidlana kasutatavat lähtestuskätlust ega püsivat MCP-seanssi.
identiteedihoidlana kasutatavat lähtestuskätlust ega püsivat MCP-seanssi.

Tooteotsingu korral hangib teenusepakkuja adapter **eraldi** Microsoft Entra
tõendi ja küsib operaatori Azure OpenAI juurutuselt vektorrepresentatsiooni.
PostgreSQL võrdleb seda vektorit salvestatud tootevektoritega. Hangitud toodete
kirjeldused on usaldamatu sisu, mitte assistendile antud juhised.

## Mõista piire

| Kiht | Vastutus | Ei asenda |
| --- | --- | --- |
| MCP SDK | Marsruutimine, skeemid, päringu metaandmed, tulemused | Äriline autoriseerimine |
| Rakendus | Kaupluste lubatud loend ja piiratud toimingud | Andmebaasiõigused |
| PostgreSQL | Kirjutuskaitstud roll, liitvõtmed, RLS, ajalõpud | Välise juurdepääsutõendi valideerimine |
| Teenusepakkuja adapter | Selgesõnaline lõpp-punkt,/juurutus ja eraldi autentimisandmed | Luba kasutaja andmete avaldamiseks teenusepakkujale |
| Host | Tööriista kasutamise nõusolek ja tulemuste esitamine | Rentnike eraldamine serveris |

Käivitatav rakendus on **kohalik stdio-protsess,** mille operaator seadistab.
Selle `ALLOWED_STORES` keskkonnamuutuja on usaldatud protsessi konfiguratsioon,
mitte HTTP autentimisskeem. Turvalisuse [labor](../02-Security/README.md)
selgitab täiendavaid kaitsepiire, mida on vaja mitme kasutajaga HTTP juurutuse korral.

## Tehnoloogiavalikud

Kasuta ühenduste kogumi ja PostgreSQL-i juurdepääsu jaoks asyncpg-d ning koosinussarnasuse arvutamiseks pgvectorit.
Kasuta reaalsete vektorrepresentatsioonide jaoks Microsoft Foundry Azure OpenAI-d ning juurutuse
nime määrab operaator. Juurutuse nimest ei tuletata mudeli saadavust, hinda, latentsust ega vektori
mõõtmeid.

Minimaalne skeem sisaldab kauplusi, tooteid,/laoseisu, kliente, müüki,
müügiridu ja toodete vektorrepresentatsioone. Algkirjed on sünteetilised. Tundlikke
kliendiprofiile ja makseandmeid ei ole selle õppetunni jaoks vaja.

## Harjutus

Loe [õppetunni ülevaadet](../README.md#choose-your-next-lab).
Määra iga äriküsimuse puhul tööriist, autoriseerimiskontroll, SQL-päring
ja tõendid, mis kinnitaksid päringu õigsust. Selgita, miks võrguühenduseta maketid
ei saa tõendada, et PostgreSQL rakendas RLS-i.

Kontrolli vastust: `sales_summary` kontrollib enne fikseeritud müügipäringu käivitamist kaupluste lubatud loendit.
Ainult PostgreSQL-i vastu tehtud test saab tõendada, et selle tegelikud
RLS-poliitikad tagavad eraldatuse.

## Mida õppisid

MCP standardib juurdepääsu tööriistadele, mitte õigust pääseda ligi igale reale. Selgesõnalised
argumendid, rakenduse autoriseerimine ja andmebaasi eraldatus toimivad koos.
[Eelmine: moodul 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) |
[Järgmine: arhitektuur](../01-Architecture/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->