# Uvod u integraciju MCP-a s bazom podataka

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Upotrijebite CPython **3.13.17**, službeni Python SDK **mcp 2.3.0**, i neobavezni
Inspector **2.18.0**. Započnite sa [zajedničkim rješenjem](../solution/README.md).
Ovaj napredni praktični laboratorij traje 45–90 minuta, ne računajući postavljanje i preuzimanja. Prije
početka dovršite [modul 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
ili steknite odgovarajuće iskustvo s MCP klijentom/i poslužiteljem. Osnovno poznavanje Pythona i SQL-a korisno je.

## Ciljevi učenja

- Definirati MCP i njegove prednosti za integraciju s bazom podataka.
- Prepoznati komponente MCP poslužitelja koji koristi bazu podataka.
- Razumjeti poslovne zahtjeve fiktivne tvrtke Zava Retail.
- Prepoznati sigurne i skalabilne obrasce pristupa podacima.
- Prepoznati alate i tehnologije koji se upotrebljavaju u ovom programu učenja.

## Zašto povezati asistenta s bazom podataka?

Podaci na kojima je model treniran ne sadrže današnju prodaju trgovina. MCP host može
modelu ponuditi alate povezane sa sustavima koji sadrže aktualne podatke, zatražiti od korisnika da odobri njihovu upotrebu
i prikazati rezultate. Host **sadrži** MCP **klijenta** koji otkriva
i poziva **poslužitelj**. Odgovor na prirodnom jeziku rezultat je rada modela/domaćina;
poslužitelj baze podataka vraća strukturirane činjenice, a ne agenta bez ograničenja.

Zava Retail fiktivni je lanac s voditeljima trgovina, regionalnim voditeljima i
internetskom trgovinom. Voditelju trgovine potrebni su podaci o vlastitoj prodaji i zalihama. Regionalnom
voditelju može biti dopušten pristup većem broju trgovina. Nijedna od tih uloga ne smije dobiti pristup samo
navođenjem druge trgovine u upitu.

Tijekom laboratorijskih vježbi koristite ova pitanja:

1. Koji su proizvodi ostvarili prihod u Seattleu tijekom ograničenog razdoblja?
1. Koji odobreni proizvodi nalikuju na „vodootpornu odjeću za rad u vrtu”?
1. Može li principal s pristupom samo Seattleu čitati podatke za Redmond, čak i nakon neuspjelog upita?

## Pojmovi za laboratorijske vježbe

Pouzdani **principal** identitet je ili konfiguracija čije se dozvole
provjeravaju. Uloga **baze podataka** identitet je ili grupa u PostgreSQL-u s određenim
privilegijama. Skup **veza** ponovno upotrebljava ograničen broj veza s bazom podataka; svaka operacija i dalje zahtijeva vlastitu autorizaciju.
veza s bazom podataka; svaka operacija i dalje zahtijeva vlastitu autorizaciju.
**Standardni ulaz/i izlaz (stdio)** povezuje procese putem ulaznih i izlaznih
tokova. JSON-RPC je format poruka koji se upotrebljava za MCP zahtjeve i odgovore.

Ugradnja **vektorski prikaz** popis je brojeva koji predstavlja sadržaj radi usporedbe
sličnosti. **pgvector** dodaje PostgreSQL-u pohranu vektora i usporedbu vektora.
Generiranje potpomognuto dohvatom (RAG) koristi dohvaćene podatke za utemeljenje odgovora
modela. Microsoft Entra ID servis je za identitete koji se upotrebljava za dobivanje zasebne
vjerodajnice za neobaveznog davatelja usluge Azure OpenAI.

## Pratite jedan zahtjev

**Sigurnost na razini redaka (RLS)** značajka je PostgreSQL-a koja filtrira retke pomoću
pravila baze podataka. Klijent **zakupnik** je zasebno zaštićena skupina podataka; u
ovom primjeru svaka je trgovina zakupnik. Zahtjev s više **povratnih putovanja (MRTR)** omogućuje
poslužitelju da zatraži nedostajući unos, a klijentu da ponovi operaciju s njime.
Ti se pojmovi obrađuju u kasnijim laboratorijskim vježbama.

Klijent šalje `server/discover`, a zatim `tools/call` s aktualnim metapodacima za svaki zahtjev
. `sales_summary` provjerava datume i uspoređuje zatraženu trgovinu s pouzdanim principalom. Repozitorij preuzima vezu iz skupa veza, otvara
transakciju samo za čitanje i postavlja kontekst RLS-a za tu transakciju. PostgreSQL izvršava
fiksni agregatni upit s parametrima i primjenjuje svoja pravila. Poslužitelj vraća
rezultat
s strukturiranim recima. `complete` s strukturiranim recima.

Sljedeći zahtjev mora sadržavati vlastite argumente i autorizaciju. Otkrivanje
nije prijava, a prethodni odabir trgovine ne daje trajna prava pristupa. Trenutačni
protokol nema inicijalno rukovanje ni trajnu MCP sesiju koju bi se moglo koristiti kao
spremište identiteta.

Za pretraživanje proizvoda prilagodnik davatelja usluge dohvaća **zaseban** Microsoft Entra
token i traži vektorski prikaz od operatorove implementacije Azure OpenAI.
PostgreSQL uspoređuje taj vektor s pohranjenim vektorima proizvoda. Dohvaćeni opisi
proizvoda nepouzdan su sadržaj, a ne upute asistentu.

## Razumijevanje granica

| Sloj | Odgovornost | Nije zamjena za |
| --- | --- | --- |
| MCP SDK | Usmjeravanje, sheme, metapodaci zahtjeva, rezultati | Autorizaciju poslovnih operacija |
| Aplikacija | Popis dopuštenih trgovina i ograničene operacije | Dozvole baze podataka |
| PostgreSQL | Uloga samo za čitanje, složeni ključevi, RLS, vremenska ograničenja | Provjeru vanjskog pristupnog tokena |
| Prilagodnik davatelja usluge | Izričita krajnja točka/implementacija i zasebna vjerodajnica | Dozvolu za izlaganje korisnikovih podataka davatelju usluge |
| Host | Privolu za alate i prikaz rezultata | Izolaciju zakupnika unutar poslužitelja |

Aplikacija koju je moguće pokrenuti jest **lokalni proces stdio** koji konfigurira njegov operator.
Njegova je `ALLOWED_STORES` varijabla okruženja pouzdana konfiguracija procesa,
a ne shema HTTP autentifikacije. U [sigurnosnoj laboratorijskoj vježbi](../02-Security/README.md)
objašnjava se dodatna granica potrebna za HTTP implementaciju za više korisnika.

## Odabir tehnologije

Za pristup PostgreSQL-u iz skupa veza upotrijebite asyncpg, a za kosinusnu sličnost pgvector.
Za stvarne vektorske prikaze upotrijebite Azure OpenAI u okruženju Microsoft Foundry, uz naziv implementacije
koji navodi operator. Na temelju naziva implementacije ne zaključuje se o dostupnosti modela, cijeni, latenciji ni dimenziji
vektora.

Minimalna shema sadrži trgovine, proizvode,/zalihe, kupce, prodaju,
stavke retka i vektorske prikaze proizvoda. Početni zapisi sintetički su. Osjetljivi
profili kupaca i podaci o plaćanju nisu potrebni za ovu lekciju.

## Vježba

Pročitajte [pregled lekcije](../README.md#choose-your-next-lab).
Za svako poslovno pitanje odredite alat, provjeru autorizacije, SQL upit
i dokaze koji bi potvrdili ispravnost. Objasnite zašto izvanmrežni lažni odgovori
ne mogu dokazati da je PostgreSQL primijenio RLS.

Provjerite svoj odgovor: `sales_summary` provjerava popis dopuštenih trgovina prije izvršavanja
fiksnog upita o prodaji. Samo testiranje na PostgreSQL-u može utvrditi provode li njegova
stvarna pravila RLS-a izolaciju.

## Što ste naučili

MCP standardizira pristup alatima, a ne dozvolu za pristup svakom retku. Izričiti
argumenti, autorizacija aplikacije i izolacija baze podataka djeluju zajedno.
[Prethodno: modul 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) |
[Sljedeće: arhitektura](../01-Architecture/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->