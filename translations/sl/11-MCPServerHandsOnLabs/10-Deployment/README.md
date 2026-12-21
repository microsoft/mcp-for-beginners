# Strategije uvajanja

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uporabite CPython **3.13.17**, **mcp 2.3.0**, in izbirni Inspector **2.18.0**.
V tej fazi zapakiramo [skupno lokalno aplikacijo](../solution/README.md), nato pa
opredelimo ločeno vajo za preverjanje uvajanja v oddaljeno okolje.
Predvidite 45–90 minut, brez časa za nastavitev in pripravo virov. Najprej preberite
[testiranje](../08-Testing/README.md) . Za izdelavo izbirne slike potrebujete
Docker; za dostop do prave zbirke podatkov potrebujete laboratorijsko vajo 04. Uvajanje v oddaljeno okolje je oblikovalska
vaja, ki zahteva dodatno implementacijo in odobrene vire Azure.

## Učni cilji

- Zapakirajte strežnik z večstopenjsko gradnjo vsebnika.
- Načrtujte uvajanje v Azure Container Apps z varnim omrežjem.
- Konfigurirajte razpoložljivost in obnovitev PostgreSQL.
- Oblikujte cevovode za uvajanje in vrata za promocijo.
- Prilagajajte obseg glede na izmerjene omejitve virov.
- Spremljajte uvajanja in vadite povrnitev na prejšnjo različico.

## Zapakirajte aplikacijo stdio

Preberite datoteki [Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) in
[.dockerignore](../../../../11-MCPServerHandsOnLabs/solution/.dockerignore). Gradnja uporablja CPython 3.13.17,
namesti neposredne odvisnosti z zaklenjenimi različicami v navidezno okolje v fazi gradnje,
v končno sliko pa kopira samo izvorno kodo za izvajanje. Izključi `.env`,
testne datoteke, predpomnilnike in lokalno navidezno okolje.

V računalniku, v katerega ste se odločili namestiti Docker, zaženite `solution`:

```powershell
docker build --tag zava-mcp:lab .
docker run --rm --interactive --env DATABASE_URL --env ALLOWED_STORES zava-mcp:lab
```

Drugi ukaz je proces stdio, ki čaka na odjemalca MCP. Ne
objavi vrat in ne ustvari storitve HTTP. Združljiv gostitelj naj ga zažene
`docker run --rm --interactive` s posredovanjem okolja ali pa mu pošiljajte zahteve
prek testnega odjemalca. Ne uporabite psevdo-terminala, saj lahko poškoduje uokvirjanje stdio.

Pot do zbirke podatkov mora biti dosegljiva **iz vsebnika**; Vsebnik
`localhost` ne uporablja poslušalnika PostgreSQL na gostitelju. Uporabite odobreno zasebno
povezavo in ustrezno konfiguracijo TLS. Ne izpostavljajte skupne zbirke podatkov na
vseh vmesnikih zgolj zato, da bi se primer lahko povezal.

Orodja za/shemo/sales ne potrebujejo poverilnic ponudnika. Iskanje v vsebniku
dodatno zahteva odobreno neinteraktivno poverilnico Entra ali
upravljano identiteto v ustreznem gostitelju. Prijava razvijalca v Azure CLI na gostitelju
ni samodejno na voljo v sliki. Poverilnic nikoli ne vdelajte v plasti.

V svojem okolju zgradite, zaženite in preglejte vsebnik. Sintaktično veljavna
datoteka Dockerfile ne dokazuje, da bodo osnovna slika, binarni paketi wheel ali omrežje vsebnika
delovali na vseh platformah.

## Oblikujte uvajanje v oddaljeno okolje Container Apps

Azure Container Apps pričakuje delovno obremenitev s poslušalnikom za/vhodni promet; proces stdio
ni omrežni strežnik. Te slike ne uvajajte za javnim vhodnim prometom in je
ne predstavljajte kot delujoče končne točke MCP. **Vhodni promet** je pot, po kateri omrežne
zahteve vstopajo v storitev; **poslušalnik** pa te zahteve sprejema na vratih.

Za vajo z razširitvijo za oddaljeno okolje najprej implementirajte in preizkusite
[mejo avtorizacije HTTP](../02-Security/README.md#design-a-remote-http-authorization-boundary).
Uporabite trenutno brezstanj­sko aplikacijo Streamable HTTP uradnega SDK-ja z identiteto,
vezano na posamezno zahtevo. Metapodatke avtorizacije pustite javne, kot je zahtevano, zaščitite poti orodij
in na ustrezni ravni preverjajte Host in/Origin. Za prenos pooblastil ne uporabljajte
lepljivosti povezave, piškotka seje ali najemnika, globalnega za instanco.

Z odobrenimi orodji Azure in pregledano predlogo infrastrukture:

1. Izberite želeno naročnino,/skupino virov, regijo, zasebno omrežje,
   register in proračun. Pred ustvarjanjem virov preglejte predlagane spremembe.
1. Zgradite/sliko za razširitev HTTP z avtentikacijo in jo preglejte; zabeležite njen nespremenljivi
   povzetek, razrešene odvisnosti, revizijo izvorne kode in dokaze o protokolu.
1. Pripravite PostgreSQL Flexible Server z zasebno povezljivostjo in TLS,
   omogočite odobreno različico razširitve pgvector ter ločite identitete za pripravo,
   vnos podatkov in izvajanje samo za branje.
1. Konfigurirajte upravljano identiteto za dostop do Azure OpenAI in sklice na skrivnosti za
   vse preostale poverilnice. Nizov za povezavo ne shranjujte v sistemu za nadzor različic.
1. Konfigurirajte poslušalnik Container Apps,/ciljna vrata, izrecni pravilnik za vhodni promet,
   časovne omejitve zahtev, omejitve virov in metapodatke strežnika za avtorizacijo.
1. Uvedite v omejeno pripravljalno okolje in izvedite preizkuse protokola, žetonov,
   Origin,/Host, izolacije najemnikov, preklicev in napak odvisnosti.
1. Promovirajte šele, ko so ta preverjanja uspešna; za povrnitev na prejšnjo različico ohranite prejšnjo sliko/in konfiguracijo
   . Neuporabljene vire vaje odstranite po odobrenem postopku.

To so naloge, pri katerih upravljavca vodijo navodila; ne gre za izvedene ukaze za pripravo virov ali
predlogo infrastrukture, pripravljeno za produkcijo. Privzeti laboratorijski preizkusi ne ustvarijo nobenega vira Azure ali
plačljivega uvajanja.

## Omejite skaliranje in zagotovite razpoložljivost

Skupno možno število povezav izračunajte kot **število replik, pomnoženo z največjo velikostjo področja**,
ter pustite prostor za skrbniška opravila, migracije in vnos podatkov. Skalirajte na podlagi izmerjenega števila sočasnih opravil, čakanja na povezavo v področju, zakasnitve in kvote ponudnika, ne le
števila procesorskih jeder. Po omejevanju hitrosti pri ponudniku ali preklopu zbirke podatkov preprečite viharje ponovnih poskusov.
Ne zanašajte se zgolj na število procesorskih jeder. Po omejevanju hitrosti pri ponudniku ali preklopu zbirke podatkov preprečite viharje ponovnih poskusov.

Omogočite zahtevano visoko razpoložljivost PostgreSQL v organizaciji (HA,),
obnovitev na določeno časovno točko,
vzdrževalno okno in hranjenje varnostnih kopij. Obnovitev in preklop preizkusite
na dejanski ravni storitve; visoka razpoložljivost ne zagotavlja pravilnega delovanja aplikacije. Transakcije aplikacije, ki omogočajo samo branje, še vedno potrebujejo varne pravilnike
za ponovne poskuse in
preklic.

## Določite cevovod za uvajanje

V CI namestite/odvisnosti, preizkusite aplikacijo, razčlenite konfiguracijo SQL/ter zgradite in preglejte
sliko, nato pa objavite nespremenljiv artefakt. Uvajanje izvedite v zaščiteni fazi
z izrecno odobritvijo okolja, omejenim obsegom identitete in merili za povrnitev na prejšnjo različico.
Zaščitenih skrivnosti ne posredujte opravilom, ki izvajajo nezaupanja vredno kodo.

Po uvajanju spremljajte stopnjo napak orodij, zakasnitev p95, čakanje na povezavo v področju zbirke podatkov,
omejevanje hitrosti pri ponudniku in zavrnitve zaradi izolacije shrambe. Znova preverite revizijo protokola
na dejanskem vhodnem mestu; lokalni preizkus SDK-ja ne dokazuje delovanja prehoda.

## Preizkusite

Zapišite poročilo o sprejemu uvajanja v pripravljalno okolje: revizijo izvorne kode, povzetek slike,
nastavitve storitve, izdajatelja avtentikacije,/ciljno občinstvo,/obsege, vlogo zbirke podatkov, omejitve replik
in povezav, izvedene negativne preizkuse, dokaze o obnovitvi ter odgovorno osebo za povrnitev na prejšnjo različico. Uvajanja ne označite za pripravljeno za produkcijo, dokler niso
opravljena vsa zahtevana
preverjanja.

Preverite razumevanje: priložena slika uporablja stdio in nima
poslušalnika HTTP. Sam javni vhodni promet je ne more spremeniti v overjen strežnik MCP.

## Izbirno: izvedite isti klic na dveh pravih replikah

[Izvedite isti klic na dveh pravih replikah](two-replicas/README.md) (45–60 min)
zažene dva ločena procesa strežnika za posredniškim strežnikom z izmeničnim usmerjanjem in skupno shrambo. Med zaporedjem ponovno zaženete eno repliko, varno ponovite zahtevo z
ključem operacije, sledite enemu sledenju W3C prek obeh replik in izmerjeno
število pretvorite v vhodne podatke za izračun stroškov. Predloga Azure Container Apps je izbirna in
omejena s proračunom; preverjani preizkusi se izvajajo lokalno.
Preverjani preizkusi se izvajajo lokalno.

## Kaj ste se naučili

Pakiranje, omrežno streženje, avtentikacija in upravljanje oblaka so različne
naloge. [Prejšnje: integracija z VS Code](../09-VS-Code/README.md) |
[Naprej: spremljanje](../11-Monitoring/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->