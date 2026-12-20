# Laboratorijske vaje MCP za baze podatkov in pridobivanje podatkov

Ta učna enota temelji na [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ta izbirna, zahtevna učna pot sledi modulu 10 in uporablja prejšnje koncepte MCP
v maloprodajnem scenariju. Izdelajte strežnik za analitiko v maloprodaji, ki omogoča samo branje, s PostgreSQL,
varnostjo na ravni vrstic (RLS), ter pridobivanje izdelkov z Azure OpenAI v Microsoft
Foundry. Uporabite **CPython 3.13.17**, **mcp 2.3.0**, in po želji
**MCP Inspector 2.18.0**.
Odvisnosti [z zaklenjenimi različicami](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) in
[izvedljiva rešitev](./solution/README.md) so del tega učnega načrta.
Generiranje z razširjenim pridobivanjem (RAG) uporablja pridobljene podatke za utemeljitev modelovega
zahtevka z več povratnimi potovanji (MRTR) strežniku omogoča, da odjemalca zaprosi za
manjkajoče vhodne podatke, preden dokonča operacijo.

## Izberite naslednjo laboratorijsko vajo

Teh 13 vaj uporablja eno skupno aplikacijo; ne gre za ločene strežnike. Načrtujte
45–90 minut za vsako vajo, brez priprave, prenosov in zagotavljanja storitev v oblaku.
Zgodnje vaje pojasnijo zasnovo; poznejše gradijo na pripravi in delu z
zbirko podatkov. Vaje za oblak in gostitelja so izbirne ter zahtevajo dodatne storitve.
Ta učni primer ni potrdilo za produkcijsko okolje.

| Učna enota | Poudarek | Vir ali vaja |
| --- | --- | --- |
| [00 Uvod](./00-Introduction/README.md) | Prednosti MCP, maloprodajne zahteve, arhitektura, poslovni vzorci, tehnologije | Poslovni primer in meje zaupanja |
| [01 Arhitektura](./01-Architecture/README.md) | Plasti, večnajemništvo, združevanje povezav, življenjska doba virov, napake in kompromisi | `server.py`, `retail.py`, `schema.sql` |
| [02 Varnost](./02-Security/README.md) | RLS, identiteta Azure, avtorizacija, revizija, testiranje in odziv na grožnje | Preverjanje principalov, kontekst na ravni transakcije, trenutna zasnova avtorizacije HTTP |
| [03 Priprava](./03-Setup/README.md) | Orodja, zagotavljanje virov Azure, vsebniki, povezljivost, odpravljanje težav, potek dela | Najprej priprava brez povezave; izbirne storitve pod nadzorom operaterja |
| [04 Zbirka podatkov](./04-Database/README.md) | Maloprodajna shema, pgvector, RLS, sintetični podatki, zmogljivost, varnostno kopiranje in obnovitev | `schema.sql`, `seed.sql`, preverjanje z dejansko zbirko podatkov |
| [05 Strežnik](./05-MCP-Server/README.md) | Strežnik SDK, združevanje povezav, introspekcija, izvajanje poizvedb, kontekst, stanje pripravljenosti, lokalno testiranje | Uradni `MCPServer`, odkrivanje, sestavljanje stdio |
| [06 Orodja](./06-Tools/README.md) | Preverjanje veljavnosti, varne poizvedbe, introspekcija, analitika, napake, optimizacija | Pet usmerjenih orodij in izbira trgovine z MRTR |
| [07 Iskanje](./07-Semantic-Search/README.md) | Vdelave, pgvector, semantično/hibridno iskanje, optimizacija, priporočila | Prilagojevalnik ponudnika, vnos, razvrščanje in orodja za priporočila |
| [08 Testiranje](./08-Testing/README.md) | Enotski/integracijski testi, odpravljanje napak, realistična obremenitev, spremljanje, CI | Testi SDK brez povezave/na ravni protokola ter izbirni preizkus RLS v živo |
| [09 VS Code](./09-VS-Code/README.md) | Nastavitve gostitelja, klepet, odpravljanje napak, pozivi, delovni prostor in več strežnikov | Trenutna konfiguracija stdio in izrecni argumenti zahtevka |
| [10 Uvajanje](./10-Deployment/README.md) | Večstopenjski vsebnik, Container Apps, omrežje, PostgreSQL HA, CI/CD, prilagajanje obsega, spremljanje | Vsebnik stdio in pogojno omogočena vaja oddaljenega uvajanja; izbirno [laboratorijska vaja z dvema replikama](./10-Deployment/two-replicas/README.md) |
| [11 Spremljanje](./11-Monitoring/README.md) | Application Insights, dnevniki, meritve, opozorila, nadzorne plošče, operativni priročniki | Lokalna telemetrija in izbirne vaje za spremljanje v oblaku |
| [12 Najboljše prakse](./12-Best-Practices/README.md) | Zmogljivost, utrjevanje varnosti, prilagajanje obsega, operacije, stroški, skupnost | Merljiv zaključni projekt in merila za odobritev produkcijske uvedbe |

## Začnite tukaj

**Prejšnja učna pot:** [modulu 10](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
Če že imate primerljive izkušnje z izvajanjem strežnika MCP in odjemalca,
nadaljujte s to izbirno stopnjo. Koristno je poznavanje Pythona, terminala, osnov
SQL-a in spremenljivk okolja.
Preberite [uvod](./00-Introduction/README.md), nato vaje opravite po vrsti
po vrsti. Začnite s [testi brez povezave](./solution/README.md#run-without-external-services)
preden karkoli pripravite. Potrebujete Python in prenose odvisnosti;
Azure, PostgreSQL, Docker in VS Code za teste brez povezave niso potrebni.

Aplikacija ponuja poimenovane operacije za branje s parametri, ne pa neomejenega
SQL-a, ki bi ga napisal model. Učna enota o varnih poizvedbah obravnava tudi introspekcijo in
analitiko, ne da bi namigovala, da je filter ključnih besed SQL varnostna meja.
Izbira trgovine je izrecna pri vsakem klicu; če izbira manjka, se uporabi zahtevek z
več povratnimi potovanji (MRTR), ne stanje povezave.

## Izberite ustrezne preizkuse

Testi brez povezave preverjajo **dejanski uradni SDK**, odkrivanje, stdio JSON-RPC,
obvezne `resultType`, zavrnitev različice, vseh pet orodij, MRTR, argumente
preverjanje veljavnosti, operatersko beleženje na stderr in vbrizgane meje/ponudnika zbirke podatkov.
Ne **dokazujejo** RLS v PostgreSQL, kakovosti razvrščanja pgvector, identitete Azure,
razpoložljivosti uvedbe Foundry, interoperabilnosti z VS Code, gradnje vsebnikov
ali infrastrukture Azure.

Preizkus zbirke podatkov v živo se izvede samo, če nastavitev `TEST_DATABASE_URL` označuje že
pripravljeno, napolnjeno s podatki in začasno laboratorijsko zbirko podatkov. Če ta nastavitev ni določena, pytest
preskoči preizkus v živo; za preverjanje RLS uporabite pravo zbirko podatkov. Privzeti ukaz za testiranje
ne uvaja virov v oblak, ne zažene Dockerja in ne povzroči stroškov v oblaku.

## Uradni viri

- [Dnevnik sprememb različic](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Python SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [Avtorizacija](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Najboljše prakse za varnost](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Skupnost MCP](https://modelcontextprotocol.io/community/communication)

Po zaključnem projektu nadaljujte z [modulom 12](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->