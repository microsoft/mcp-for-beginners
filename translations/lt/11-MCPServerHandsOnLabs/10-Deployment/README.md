# Diegimo strategijos

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naudokite CPython **3.13.17**, **mcp 2.3.0**, ir pasirenkamą Inspector **2.18.0**.
Šiame etape supakuojama [bendra vietinė programa](../solution/README.md), tada
apibrėžiamas atskiras nuotolinio diegimo priėmimo pratimas.
Skirkite 45–90 minučių, neįskaitant parengimo ir išteklių parūpinimo. Pirmiausia perskaitykite
[testavimą](../08-Testing/README.md) pirmiausia. Pasirenkamam atvaizdui sukurti reikia
Docker; norint pasiekti tikrą duomenų bazę, reikia laboratorinio darbo 04. Nuotolinio diegimo projektavimo
pratimui reikia papildomai įgyvendinti sprendimą ir turėti patvirtintus Azure išteklius.

## Mokymosi tikslai

- Supakuoti serverį naudojant kelių etapų konteinerio kūrimą.
- Suplanuoti Azure Container Apps diegimą su saugiu tinklu.
- Konfigūruoti PostgreSQL pasiekiamumą ir atkūrimą.
- Suprojektuoti diegimo konvejerius ir skatinimo vartus.
- Keisti mastelį atsižvelgiant į išmatuotus išteklių apribojimus.
- Stebėti diegimus ir išbandyti grąžinimą į ankstesnę versiją.

## Supakuokite stdio programą

Perskaitykite [Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) ir
[.dockerignore](../../../../11-MCPServerHandsOnLabs/solution/.dockerignore). Kūrimo procese naudojama CPython 3.13.17,
kūrimo etapo virtualiojoje aplinkoje įdiegiamos užfiksuotos tiesioginės priklausomybės,
o į galutinį ne root naudotojo atvaizdą nukopijuojamas tik vykdymo šaltinio kodas. Neįtraukiami `.env`,
testų failai, talpyklos ir vietinė virtualioji aplinka.

Vykdykite `solution`, kompiuteryje, kuriame pasirinkote įdiegti Docker:

```powershell
docker build --tag zava-mcp:lab .
docker run --rm --interactive --env DATABASE_URL --env ALLOWED_STORES zava-mcp:lab
```

Antroji komanda yra stdio procesas, laukiantis MCP kliento. Ji
nepublikuoja prievado ir nesukuria HTTP tarnybos. Pasirūpinkite, kad suderinamas pagrindinis kompiuteris ją paleistų
`docker run --rm --interactive` perduodamas aplinkos kintamuosius, arba siųskite jai užklausas
per bandomąjį klientą. Nenaudokite pseudo-TTY, nes jis gali sugadinti stdio kadravimą.

Duomenų bazės ryšys turi būti pasiekiamas **iš konteinerio**; konteineris
`localhost` nepasiekia pagrindinio kompiuterio PostgreSQL klausyklio. Naudokite patvirtintą privatų
ryšį ir tinkamą TLS konfigūraciją. Neatskleiskite bendros duomenų bazės
visoms sąsajoms vien tam, kad pavyzdys prisijungtų.

Pardavimo/schemos/būsenos tikrinimo įrankiams nereikia teikėjo kredencialų. Konteinerio
paieškai taip pat reikia patvirtintų neinteraktyvių Entra kredencialų arba
valdomosios tapatybės tinkamame pagrindiniame kompiuteryje. Kūrėjo prisijungimas prie Azure CLI pagrindiniame kompiuteryje
automatiškai neatsiranda atvaizde. Niekada neįterpkite kredencialų į atvaizdo sluoksnius.

Savo aplinkoje sukurkite, paleiskite ir nuskaitykite konteinerį. Sintaksiškai taisyklingas
Dockerfile neįrodo, kad bazinis atvaizdas, dvejetainiai paketai ar konteinerio tinklas
veiks kiekvienoje platformoje.

## Suprojektuokite nuotolinį Container Apps diegimą

Azure Container Apps tikisi įeinančių ryšių/klausyklio apkrovos; stdio procesas
nėra tinklo serveris. Nediekite šio atvaizdo už viešos įeinančių ryšių sąsajos ir
nevadinkite jo veikiančiu MCP galiniu punktu. **Įeinančių ryšių sąsaja** yra maršrutas, kuriuo tinklo
užklausos pasiekia tarnybą; **klausyklis** priima šias užklausas prievade.

Nuotolinio išplėtimo pratimui pirmiausia įgyvendinkite ir išbandykite
[HTTP autorizavimo ribą](../02-Security/README.md#design-a-remote-http-authorization-boundary).
Naudokite dabartinę oficialaus SDK būsenos neturinčią Streamable HTTP programą su užklausos apimties
tapatybe. Pagal reikalavimus palikite autorizavimo metaduomenis viešus, apsaugokite įrankių maršrutus,
ir tinkamame lygmenyje patikrinkite Host/Origin. Nenaudokite ryšio
afiniteto, sesijos slapuko ar visam egzemplioriui bendro nuomininko tapatybei perduoti.

Naudodamiesi patvirtintais Azure įrankiais ir peržiūrėtu infrastruktūros šablonu:

1. Pasirinkite numatytąją prenumeratą/išteklių grupę, regioną, privatų tinklą,
   registrą ir biudžetą. Prieš kurdami išteklius peržiūrėkite siūlomus pakeitimus.
1. Sukurkite/ir nuskaitykite atvaizdą, skirtą autentifikuotam HTTP plėtiniui; užregistruokite nekintamą jo
   santrauką, priklausomybių sprendimą, šaltinio reviziją ir protokolo įrodymus.
1. Parūpinkite PostgreSQL Flexible Server su privačiu ryšiu ir TLS,
   įjunkite patvirtintą pgvector plėtinio versiją ir atskirkite parūpinimo,
   duomenų įkėlimo bei tik skaitymo vykdymo tapatybes.
1. Konfigūruokite valdomąją tapatybę Azure OpenAI prieigai ir slaptųjų duomenų nuorodas
   visiems likusiems kredencialams. Nelaikykite prisijungimo eilučių šaltinio kode.
1. Konfigūruokite Container Apps klausyklį,/tikslinį prievadą, aiškią įeinančių ryšių politiką,
   užklausų skirtąjį laiką, išteklių apribojimus ir autorizavimo serverio metaduomenis.
1. Įdiekite į ribotos prieigos parengimo aplinką ir atlikite protokolo, žetono,
   Origin,/Host, nuomininkų izoliavimo, atšaukimo ir priklausomybių gedimų testus.
1. Atnaujinkite versiją tik sėkmingai atlikę šiuos patikrinimus; išsaugokite ankstesnio atvaizdo/konfigūraciją
   grąžinimui į ankstesnę versiją. Pagal patvirtintą procesą pašalinkite nenaudojamus pratimo išteklius.

Tai operatoriaus vadovaujamos užduotys, o ne vykdomos išteklių parūpinimo komandos ar
parengtas naudoti gamybinės aplinkos infrastruktūros šablonas. Pagal numatytuosius laboratorinio darbo
testus nesukuriami jokie Azure ištekliai ar mokamas diegimas.

## Apribokite mastelio keitimą ir užtikrinkite pasiekiamumą

Bendrą galimų ryšių skaičių apskaičiuokite kaip **egzempliorių skaičiaus ir maksimalaus telkinio dydžio sandaugą,**,
palikdami atsargą administravimui, migracijoms ir duomenų įkėlimui. Mastelį keiskite atsižvelgdami
į išmatuotą lygiagrečių užduočių skaičių, laukimą telkinyje, delsą ir teikėjo kvotą, o ne vien į
CPU skaičių. Venkite pakartotinių bandymų audrų teikėjui ribojant užklausas ar sutrikus duomenų bazei.

Įjunkite organizacijos reikalaujamą PostgreSQL aukštąjį pasiekiamumą (HA,),
atkūrimą iki konkretaus laiko momento,
priežiūros laikotarpį ir atsarginių kopijų saugojimo trukmę. Išbandykite atkūrimą ir perjungimą į atsarginį serverį
naudodami tikrąjį paslaugos lygį; HA pasiekiamumas negarantuoja programos
teisingumo. Net ir tik skaitymo programos operacijoms reikia saugaus pakartotinio bandymo ir
atšaukimo politikos.

## Apibrėžkite diegimo konvejerį

Naudokite CI programai įdiegti,/išbandyti, SQL/konfigūracijai išanalizuoti, atvaizdui sukurti ir nuskaityti,
o tada paskelbti nekintamą artefaktą. Diegimą laikykite apsaugotame etape
su aiškiu aplinkos patvirtinimu, ribotos apimties tapatybe ir grąžinimo kriterijais.
Neleiskite nepatikimo kodo vykdomoms užduotims pasiekti apsaugotų slaptųjų duomenų.

Po diegimo stebėkite įrankių klaidų dažnį, p95 delsą, laukimą duomenų bazės telkinyje,
teikėjo užklausų ribojimą ir saugyklos izoliavimo atsisakymus. Dar kartą patikrinkite protokolo versiją
tikrojoje įeinančių ryšių sąsajoje; vietinis SDK testas neįrodo šliuzo veikimo.

## Praktinė užduotis

Parenkite parengimo aplinkos diegimo priėmimo įrašą: šaltinio revizija, atvaizdo
santrauka, tarnybos parametrai, autentifikavimo teikėjas/auditorija,/apimtys, duomenų bazės vaidmuo, egzempliorių
ir ryšių apribojimai, atlikti neigiamieji testai, atkūrimo įrodymai ir grąžinimo
atsakingas asmuo. Nevadinkite diegimo parengtu gamybinei aplinkai, kol nebus atlikti visi reikalaujami
patikrinimai.

Pasitikrinkite: pateiktas atvaizdas naudoja stdio ir neturi HTTP
klausyklio. Vien vieša įeinančių ryšių sąsaja negali paversti jo autentifikuotu MCP serveriu.

## Pasirenkama: atlikite tą patį iškvietimą dviejose tikrose replikose

[Atlikite tą patį iškvietimą dviejose tikrose replikose](two-replicas/README.md) (45–60 min.)
paleidžia du atskirus serverio procesus už apkrovos balansavimo pagal apvalųjį ciklą tarpinio serverio su viena
bendra saugykla. Sekos viduryje iš naujo paleisite repliką, saugiai pakartosite užklausą naudodami
operacijos raktą, seksite vieną W3C seką per abi replikas ir išmatuotus
skaičius paversite sąnaudų įvesties duomenimis. Azure Container Apps šablonas yra pasirenkamas ir
jo biudžetas apribotas; vertinami patikrinimai atliekami vietoje.

## Ko išmokote

Pakavimas, tinklo paslaugos teikimas, autentifikavimas ir debesijos operacijos yra skirtingos
užduotys. [Ankstesnė: VS Code integracija](../09-VS-Code/README.md) |
[Kita: stebėsena](../11-Monitoring/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->