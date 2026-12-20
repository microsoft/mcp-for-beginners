# Laboratorijske vježbe za MCP bazu podataka i dohvat

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ovaj neobavezni napredni put slijedi nakon modula 10 i primjenjuje ranije koncepte MCP-a
na maloprodajni scenarij. Izradite poslužitelj za analitiku maloprodaje samo za čitanje koristeći PostgreSQL,
sigurnost na razini redaka (RLS), kao i dohvat proizvoda koristeći Azure OpenAI u okruženju Microsoft
Foundry. Koristite **CPython 3.13.17**, **mcp 2.3.0**, i, po želji,
**MCP Inspector 2.18.0**.
Ovisnosti [s fiksnim verzijama](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) i
[rješenje koje se može pokrenuti](./solution/README.md) dio su ovog kurikuluma.
Generiranje prošireno dohvaćanjem (RAG) koristi dohvaćene podatke kako bi utemeljilo
Odgovor s više razmjena (MRTR) omogućuje poslužitelju da zatraži od klijenta
nedostajući unos prije dovršetka operacije.

## Odaberite sljedeću laboratorijsku vježbu

Ovih 13 laboratorijskih vježbi koristi jednu zajedničku aplikaciju; nisu zasebni poslužitelji. Planirajte
45–90 minuta po vježbi, ne računajući postavljanje, preuzimanja i dodjelu resursa u oblaku.
U ranijim se vježbama objašnjava dizajn; kasnije se nadovezuju na postavljanje i rad s
bazom podataka. Vježbe za oblak i glavno računalo nisu obavezne i zahtijevaju dodatne usluge.
Ovaj nastavni primjer nije certifikat za produkcijsko okruženje.

| Lekcija | Fokus | Izvor ili vježba |
| --- | --- | --- |
| [00 Uvod](./00-Introduction/README.md) | Prednosti MCP-a, zahtjevi maloprodaje, arhitektura, poslovni obrasci, tehnologije | Poslovni slučaj i granice povjerenja |
| [01 Arhitektura](./01-Architecture/README.md) | Slojevi, više korisnika, udruživanje veza, životni vijek resursa, pogreške i kompromisi | `server.py`, `retail.py`, `schema.sql` |
| [02 Sigurnost](./02-Security/README.md) | RLS, identitet za Azure, autorizacija, revizijski trag, testiranje i odgovor na prijetnje | Provjere identiteta, kontekst lokalnog transakcijskog okruženja, trenutačni dizajn HTTP autorizacije |
| [03 Postavljanje](./03-Setup/README.md) | Alati, dodjela resursa u Azureu, spremnici, povezivost, rješavanje problema, tijek rada | Najprije postavljanje izvanmrežno; neobavezne usluge pod nadzorom operatera |
| [04 Baza podataka](./04-Database/README.md) | Maloprodajna shema, pgvector, RLS, sintetički podaci, performanse, sigurnosno kopiranje i oporavak | `schema.sql`, `seed.sql`, provjera stvarne baze podataka |
| [05 Poslužitelj](./05-MCP-Server/README.md) | SDK poslužitelj, udruživanje veza, introspekcija, izvršavanje upita, kontekst, stanje ispravnosti, lokalno testiranje | Službeni `MCPServer`, sastavljanje otkrivanja i stdio sučelja |
| [06 Alati](./06-Tools/README.md) | Provjera valjanosti, sigurni upiti, introspekcija, analitika, pogreške, optimizacija | Pet usmjerenih alata i odabir trgovine putem MRTR-a |
| [07 Pretraživanje](./07-Semantic-Search/README.md) | Ugradnje, pgvector, semantičko/hibridno pretraživanje, optimizacija, preporuke | Adaptersko sučelje davatelja usluge, unos podataka, rangiranje i alati za preporuke |
| [08 Testiranje](./08-Testing/README.md) | Jedinični/integracijski testovi, otklanjanje pogrešaka, realistično opterećenje, nadzor, CI | Izvanmrežni SDK/testovi protokola i neobavezni test RLS-a uživo |
| [09 VS Code](./09-VS-Code/README.md) | Postavke glavnog računala, čavrljanje, otklanjanje pogrešaka, upiti, radni prostor i više poslužitelja | Trenutačna konfiguracija stdio sučelja i izričiti argumenti zahtjeva |
| [10 Uvođenje](./10-Deployment/README.md) | Višestupanjski spremnik, Container Apps, umrežavanje, visoka dostupnost PostgreSQL-a, CI/CD, skaliranje, nadzor | Spremnik stdio sučelja i uvjetovana vježba uvođenja na udaljeno okruženje; izborno [laboratorijska vježba s dvije replike](./10-Deployment/two-replicas/README.md) |
| [11 Nadzor](./11-Monitoring/README.md) | Application Insights, zapisnici, metrike, upozorenja, nadzorne ploče, operativni priručnici | Lokalna telemetrija i neobavezne vježbe za nadzor u oblaku |
| [12 Najbolje prakse](./12-Best-Practices/README.md) | Performanse, učvršćivanje sigurnosti, skaliranje, operacije, troškovi, zajednica | Završni projekt s mjerljivim kriterijima i uvjetima za prihvaćanje u produkciju |

## Započnite ovdje

**Prethodni put:** [modul 10](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
Ako već imate odgovarajuće iskustvo s pokretanjem MCP poslužitelja i klijenta,
nastavite s ovom neobaveznom fazom. Korisno je poznavati Python, terminal, osnove
SQL-a i varijable okruženja.
Pročitajte [uvod](./00-Introduction/README.md), a zatim slijedite laboratorijske vježbe
redoslijedom. Započnite s [izvanmrežnim testovima](./solution/README.md#run-without-external-services)
prije dodjele bilo kakvih resursa. Potrebni su Python i preuzimanje ovisnosti;
Azure, PostgreSQL, Docker i VS Code nisu potrebni za izvanmrežne testove.

Aplikacija izlaže imenovane operacije čitanja s parametrima, a ne neograničeni SQL koji piše model.
U lekciji o sigurnim upitima obrađuju se i introspekcija i
analitika, bez sugeriranja da je filtar SQL ključnih riječi sigurnosna granica.
Odabir trgovine izričit je pri svakom pozivu; ako odabir nedostaje, koristi se
zahtjev s više razmjena (MRTR), a ne stanje veze.

## Odaberite odgovarajuće provjere

Izvanmrežni testovi provjeravaju **stvarni službeni SDK**, otkrivanje, stdio sučelje JSON-RPC-a,
obavezne `resultType`, odbijanje verzije, svih pet alata, MRTR, provjeru valjanosti
argumenata, zapisivanje operativnih poruka na stderr i ubrizgane granice/davatelja baze podataka.
Oni **ne** dokazuju RLS u PostgreSQL-u, kvalitetu rangiranja pgvectora, identitet za Azure,
dostupnost uvođenja na Foundry, interoperabilnost s VS Codeom, izradu spremnika
ni infrastrukturu Azurea.

Test baze podataka uživo pokreće se samo kada `TEST_DATABASE_URL` označava već postojeću
dodijeljenu, napunjenu početnim podacima i privremenu laboratorijsku bazu podataka. Bez te postavke pytest
preskače test uživo; za provjeru RLS-a upotrijebite stvarnu bazu podataka. Zadana naredba za testiranje
ne uvodi resurse u oblak, ne pokreće Docker niti stvara troškove za oblak.

## Službene reference

- [Dnevnik izmjena](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Python SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [Autorizacija](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Najbolje sigurnosne prakse](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Zajednica MCP-a](https://modelcontextprotocol.io/community/communication)

Nakon završnog projekta nastavite na [modul 12](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->