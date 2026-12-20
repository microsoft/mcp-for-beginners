# Zajednica i doprinosi

Ova se lekcija odnosi na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Razina:** Srednja. **Procijenjeno vrijeme:** 20–40 minuta, ne uključujući pripremu.
Neobavezna [praktična vježba s CSV-om](samples/python/README.md) traje procijenjenih
45–90 minuta, ne uključujući pripremu.

**Prije nego što počnete:** Dovršite [napredne teme modula 05](../05-AdvancedTopics/README.md),
ili po potrebi pregledajte njegove lekcije. Trebali biste znati kako MCP klijent poziva alat
poslužitelja i biti sigurni u čitanju Python funkcija i JSON-a. Za
neobaveznu vježbu trebat će vam i terminal i Python; ogledni README
sadrži upute za postavljanje.

[![Kako doprinijeti MCP-u: alati, dokumentacija, kod i drugo](../../../translated_images/hr/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

Odaberite sliku da biste pogledali lekciju. Upotrijebite verzionirani izvor u nastavku kada
videozapis prikazuje stariju sintaksu SDK-a ili postupke za doprinos.

## Pregled

Doprinesite projektu Model Context Protocol (MCP) putem dokumentacije, prijava
problema, kompleta za razvoj softvera (SDK) ispravcima i neovisno održavanim
poslužiteljima. Ova lekcija povezuje smjernice zajednice s alatom koji se može pokrenuti za
vrijednosti odvojene zarezima (CSV), tekstni format za tablične podatke.

SDK je biblioteka koja vam pomaže implementirati protokol. Primjer koristi
Python SDK `mcp==2.3.0` i CPython `3.13.17`. Njegova verzija paketa i
revizija protokola različiti su identifikatori.

## Ishodi učenja

Do kraja ove lekcije moći ćete:

- Pronađite odgovarajuću MCP zajednicu i kanal za doprinošenje.
- Razlikujte promjene specifikacije od doprinosa SDK-u i poslužitelju.
- Pokrenite prilagođeni MCP alat i istražite ga.
- Pripremite usredotočen doprinos s dokazima koje je moguće reproducirati.
- Objasnite kako dijeliti poslužitelj bez izmišljanja API-ja za pakete na razini protokola.

## Ekosustav zajednice MCP-a

Održavatelji protokola i SDK-ova, autori poslužitelja, pružatelji integracija,
i korisnici doprinose u različitim repozitorijima. Počnite s vodičem za
doprinos projektu, umjesto da pretpostavite kako se svugdje primjenjuje isti postupak.
Jedna **prijava** opisuje problem ili prijedlog; **zahtjev za spajanje (PR)** predlaže
konkretnu promjenu koju drugi mogu pregledati. Poslužitelj izlaže operacije koje se nazivaju
**alati**, a klijent traži te operacije u ime svojeg domaćina.

### Službeni kanali i resursi

- [Organizacija MCP-a na GitHubu](https://github.com/modelcontextprotocol)
- [Dokumentacija MCP-a](https://modelcontextprotocol.io/)
- [Specifikacija MCP-a](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Komunikacijski kanali MCP-a](https://modelcontextprotocol.io/community/communication)
- [Radne i interesne skupine](https://modelcontextprotocol.io/community/working-interest-groups)
- [Referentni poslužitelji](https://github.com/modelcontextprotocol/servers)
- [Pregled službenih SDK-ova](https://modelcontextprotocol.io/docs/sdk)
- [Registar MCP-a](https://modelcontextprotocol.io/registry/about)

### Resursi zajednice

Direktoriji koje održava zajednica, kao što su
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) i
[PulseMCP](https://www.pulsemcp.com/) pomažu vam otkriti projekte. Oni nisu
dokaz da je poslužitelj siguran, održavan ili kompatibilan s vašim hostom.
Pregledajte njegov izvorni kod, povijest izdanja, zatražena dopuštenja i dokaze testiranja.
Upotrijebite službenu stranicu za komunikaciju kako biste pronašli aktualne kanale za raspravu
umjesto da se oslanjate na neprovjereni poziv ili oznaku.

## Doprinos MCP-u

### Odaberite pravi doprinos

Jedna **shema** opisuje strukturu podataka. Jedan **regresijski test** otkriva
prethodno uočeni problem ako se ponovno pojavi.

| Doprinos | Dokazi koje treba priložiti |
| --- | --- |
| Specifikacija ili shema | Problem, revizija, rasprava u grupi, prototip |
| Ispravak pogreške u SDK-u | Točno izdanje, koraci za reprodukciju, neuspjeli regresijski test |
| Dokumentacija | Ispravak potkrijepljen izvorima, poveznice, izvršivi primjeri |
| Novi alat ili poslužitelj | Verzije, sheme, ograničenja, testovi, instalacija |
| Podrška zajednici | Pojedinosti za reprodukciju bez privatnih podataka |

Za promjene protokola koristite vodič za doprinos specifikaciji, a za odgovarajući
SDK-ov alat za praćenje problema za pogreške u SDK-u, a vodič repozitorija dokumentacije
za ispravke dokumentacije. Novi poslužitelji mogu se nalaziti u vlastitim repozitorijima.

Dokumentacija, trijaža problema, testiranje, mentoriranje i poboljšanja pristupačnosti
također su vrijedni doprinosi. Slijedite kodeks ponašanja svakog repozitorija,
licencu, zahtjeve za doprinos i pravila o otkrivanju pomoći umjetne inteligencije.

### Postupak doprinosa specifikaciji

Službeni [vodič za doprinos](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
zahtijeva konkretne dokaze o implementaciji i usmjerava prijedloge kroz
[Prijedlog za poboljšanje specifikacije (SEP) postupak](https://modelcontextprotocol.io/community/sep-guidelines).
Razgovarajte o prijedlogu s nadležnom radnom skupinom prije nego što ga počnete sastavljati, a
osigurajte sponzorstvo prije nego što označite zahtjev za povlačenje za SEP kao spreman za pregled.

Na datum provjere, samo članovi `modelcontextprotocol` GitHub
organizacije mogu slati zahtjeve za povlačenje u repozitorij specifikacije.
Nečlanovi bi trebali upotrijebiti njezine predloške za prijavu problema ili radne skupine kako bi se promjena
razmotrila. Ovo ograničenje nije opće pravilo za SDK-ove ili neovisne
poslužiteljske repozitorije; pročitajte njihove vlastite upute.

### Postavite ciljni repozitorij

Za rad na specifikaciji slijedite trenutačne
[upute za postavljanje](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
Koristite njegov `.nvmrc` (verzija Node.js-a) i datoteku zaključavanja (verzije ovisnosti), a ne
zahtjeve za izvođenje nepovezanog SDK-a. Nazivi skripti u nastavku provjereni su prema
[`package.json` u `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| Zadatak | Izvorna skripta |
| --- | --- |
| Provjerite izvor TypeScript sheme | `npm run check:schema:ts` |
| Ponovno generirajte artefakte sheme | `npm run generate:schema` |
| Provjerite dokumentaciju | `npm run check:docs` |
| Oblikujte izvorni kod i dokumentaciju | `npm run format` |
| Pregledajte dokumentaciju | `npm run serve:docs` |

Lokalna CSV vježba ne izvršava ove naredbe iz izvornog projekta. Neke od njih zahtijevaju
ljusku kompatibilnu s POSIX-om, kao što je Bash; za svoje okruženje pogledajte vodič izvornog projekta.
Nemojte ručno uređivati generirane artefakte sheme.

## Vježba doprinosa: lokalni CSV poslužitelj

MCP alat je operacija koju izlaže poslužitelj, a ne podklasa iz
protokolom definirane „standardne biblioteke”. Ovaj primjer izrađen za kurikulum koristi
službeni Python SDK: `MCPServer` i `@mcp.tool()` API-je.

Otvorite [izvedivi primjer i upute za postavljanje](samples/python/README.md).
Vježba nije obavezna: možete pročitati smjernice za doprinos i nastaviti
do modula 07 bez instaliranja ičega. Komunicira putem standardnog
ulaza i izlaza (stdio), lokalnog kanala između procesa.
Cjelokupni izvorni kod nalazi se:

- [Poslužitelj](../../../06-CommunityContributions/samples/python/csv_server.py): sažeti CSV, filtrirati retke prema doslovnom podnizu ili pretvoriti retke u zapise kompatibilne s JSON-om.
  doslovnom podnizu ili pretvoriti retke u zapise kompatibilne s JSON-om.
- [Klijent](../../../06-CommunityContributions/samples/python/client.py): pokrenuti poslužitelj putem stdio sučelja, poslati
  zahtjev za otkrivanje, izlistati njegov alat i isprobati svaku operaciju.
- [Testovi](../../../06-CommunityContributions/samples/python/test_csv_server.py): provjeriti ponašanje CSV-a, ograničene
  ulaze, vidljive pogreške i stvarne protokolarne zahtjeve.

Vježba prihvaća samo CSV tekst. Ne dohvaća URL-ove, ne čita lokalne datoteke,
ne učitava modele niti zahtijeva pandas. Unos je ograničen na 16 384 bajta UTF-8
(kodiranje znakova), 100 redaka podataka i 32 stupca. Odbacuje
duplicirana ili prazna zaglavlja i nedosljedan broj stupaca u redcima. CSV vrijednosti ostaju
nizovi znakova: pretvorba ne zaključuje
numeričke tipove, ne izvršava formule niti mijenja datoteke.

### Doprinesi ispravku programske pogreške

Pretpostavimo da CSV filtar pogrešno tretira korisnikovu vrijednost pretraživanja kao regularni
izraz. Doslovni `.` tada bi odgovarao gotovo svakom retku umjesto
točke. Primjer
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) odražava željeno
ponašanje stvarnim pozivom alata. Ovo je vježba u sklopu nastavnog programa, a ne tvrdnja
da službeni SDK sadrži tu pogrešku.

Za doprinos postojećem projektu:

1. Ponovite prijavljeno ponašanje na točno određenom izdanju.
2. Dodajte ciljani regresijski test koji pada prije ispravka.
3. Napravite najmanji mogući ispravak i pokrenite propisane provjere projekta.
4. Opišite uzrok, očekivano ponašanje i uočene rezultate u svom PR-u.

### Proširite alat

Odaberite jedno poboljšanje, primjerice odabir podskupa stupaca. Definirajte
ulazni/izlazni ugovor, sačuvajte postojeća ograničenja, odbijte nepoznate stupce,
i dodajte stvarni test klijenta prije promjene implementacije. Nemojte vraćati
poruku o uspjehu za operaciju koja nije implementirana.

Poslužitelj već implementira sažimanje, filtriranje i pretvorbu. Transformacijska
operacija namjerno se ne oglašava; njezino dodavanje zadatak je proširenja,
a ne nedovršena putanja skrivena iza uspješnog odgovora.

### Razumijevanje trenutačnog ponašanja protokola

MCP `2026-07-28` prenosi verziju, identitet i mogućnosti u svakom zahtjevu;
ne koristi početno rukovanje ni ID MCP sesije. Pogledajte
[verzioniranje i kompatibilnost](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

Primjer klijenta traži `server/discover` kako bi upitao poslužitelj koje verzije protokola
i mogućnosti podržava. Provjerava odgovor i odabire
ciljanu reviziju. Python klijent s fiksiranom verzijom inače može upotrijebiti lokalno stvoren
rezultat otkrivanja, pa izričiti zahtjev provjerava stvarni poslužitelj. Zatim
izlista alat i upućuje stvarne stdio pozive.

SDK generira i provjerava ulaznu shemu alata (opis
prihvaćenih argumenata) na temelju njegova anotiranog potpisa funkcije. Aplikacijska
validacija i dalje provodi ograničenja broja UTF-8 bajtova i redaka.
Nevaljani CSV vraća rezultat alata s pogreškom, a ne izmišljene podatke ni uspješan
odgovor bez sadržaja. Testovi također provjeravaju odbacivanje nepodržane revizije protokola.

## Izrada i dijeljenje MCP poslužitelja

### Koristite službeni SDK

Ovaj [pregled SDK-a](https://modelcontextprotocol.io/docs/sdk) povezuje jezične
implementacije i njihove razine podrške. Za drugi jezik započnite s
njegovim trenutačnim primjerima i manifestima paketa, umjesto prevođenja naziva Python
klasa u nagađene API-je.

Izvršivi primjer ovog modula napisan je u Pythonu. Za drugi jezik slijedite njegov
vodič za doprinos SDK-u i provjerite odabrano izdanje prije objavljivanja.

### Podijelite kod i upute za instalaciju

Podijelite repozitorij poslužitelja s licencom, zaključanim ovisnostima i izvršivim
izvornim kodom, testovima i datotekom README. Dokumentirajte njegov transport, podržane protokolske
revizije, ulazne/izlazne sheme, slučajeve pogrešaka, dopuštenja i ograničenja resursa.
Razlikujte lokalni proces stdio od udaljene usluge.

Ako distribuirate Python paket, slijedite
[Vodič za pakiranje Pythona](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
Upotrijebite njegov trenutačni `pyproject.toml` tijek rada i testirajte instalaciju izgrađenog
artefakta u čistom okruženju. Nemojte pretpostaviti da uvoz izmišljenog
`mcp_tools` ili `mcp_server` paket implementira MCP SDK. Službeni SDK
koji se ovdje navodi kao ovisnost jest `mcp`.

Ova vježba ne objavljuje paket, ne podnosi unos u registar niti implementira
udaljenu uslugu. Za objavu su potrebni vlastiti identitet paketa, vjerodajnice,
i pregled izdanja. Nikada ne stavljajte vjerodajnice u izvorni kod ili zapisnike.

### Upotrijebite postojeći MCP Registry

Taj [službeni MCP registar](https://modelcontextprotocol.io/registry/about)
već omogućuje otkrivanje metapodataka poslužitelja. Upućuje na pakete ili udaljene
poslužitelje; nije domaćin paketa niti registar pojedinačnih poziva alata.
Trenutačno je dokumentiran kao pretpregled, stoga provjerite trenutačnu shemu i
[vodič za objavljivanje](https://modelcontextprotocol.io/registry/quickstart)
prije slanja metapodataka.

Za projekt zajednice razmotrite poboljšanje dokumentacije ili izradu
direktorija samo za čitanje prema njegovu dokumentiranom API-ju. Nemojte zamijeniti demonstraciju
CRUD-a u memoriji za produkcijski registar. Objavljivanje i brisanje zahtijevaju provjeru identiteta
autorizaciju, trajnu pohranu, mjere za sprječavanje zloupotrebe i
osobu odgovornu za rad. Popis u registru ne zamjenjuje pregled poslužitelja.

### Vježba: otkriti nije isto što i vjerovati

[Otkrivanje nije isto što i povjerenje](discover-vs-trust/README.md) (45–60 min,
uz dodatni izborni modul od 15 minuta) uspoređuje unos u registar, poslužiteljsku
karticu, `server/discover`, i `tools/list`. Provjeravate lokalni `server.json`
prema fiksnoj shemi i metapodacima njegova paketa, zaključavate definicije alata tako da
promijenjeni opis zahtijeva novo odobrenje, a otkrivanje držite odvojenim od
dopuštenja. Usporedba [proširenja](discover-vs-trust/extensions-comparison.md)
navodi Vještine, Kartice poslužitelja i Događaje te njihovu objavljenu fazu životnog ciklusa.
Ništa se ne objavljuje u stvarni registar.

## Najbolje prakse za suradnju i dijeljenje

Neka zahtjevi za povlačenje budu usredotočeni i konstruktivno odgovarajte na komentare u pregledu. Koristan
pregled provjerava:

- **Jasnoća:** može li drugi suradnik instalirati i razumjeti primjer?
- **Ispravnost:** pokrivaju li testovi stvarno ponašanje protokola i slučajeve pogreške?
- **Kompatibilnost:** jesu li SDK, okruženje izvođenja i verzija protokola jasno navedeni?
- **Dozvole:** jesu li pristup podacima, vanjski pozivi i nuspojave jasni?
- **Potpunost:** jesu li ovisnosti, ograničenja i naredbe dokumentirani?

Sigurnosne probleme prijavite privatno putem sigurnosnih
pravila. Nemojte objavljivati neotkrivene pojedinosti, tokene, privatne CSV podatke ni osjetljive
zapise za reprodukciju u javnom issueu ili PR-u.

## Ključne napomene

- Odaberite odgovarajući repozitorij i slijedite njegov trenutačni postupak doprinosa.
- Koristite službene API-je SDK-a i iskreno označite primjere iz kurikuluma.
- Testirajte uspješne operacije i pogreške putem stvarnog transporta.
- Podijelite dokaze koje je moguće reproducirati, a ne tvrdnje da neizvršeni primjeri rade.
- Razlikujte distribuciju paketa, otkrivanje poslužitelja i pozivanje alata.

## Provjerite svoje razumijevanje

1. Poslužitelj vraća pogrešne retke za filtar s doslovnom vrijednošću. Gdje biste prijavili
   problem i koji bi dokazi pomogli održavatelju da ga reproducira?
2. Zašto popis u registru nije dokaz da je poslužitelj siguran za pokretanje?
3. Zašto primjer izričito traži `server/discover`?

<details>
<summary>Predloženi odgovori</summary>

1. Upotrijebite alat za praćenje problema tog poslužitelja i navedite njegovu verziju, mali neosjetljiv
   ulaz, očekivani rezultat, stvarni rezultat i korake za reprodukciju.
2. Popis opisuje poslužitelj; ne potvrđuje neovisno njegov kôd,
   dopuštenja, održavanje ili kompatibilnost.
3. Zahtjev provjerava verzije i mogućnosti koje stvarni poslužitelj oglašava,
   umjesto da se oslanja na rezultat otkrivanja koji je klijent izradio lokalno.

</details>

Za vježbu pokrenite [neobaveznu CSV vježbu](samples/python/README.md), a zatim
isprobajte poboljšanje u odjeljku [Proširite alat](#extend-the-tool). Ako podijelite
promjenu, slijedite pravila za doprinos ciljnom projektu.

## Dodatni resursi

- [Python SDK `v2.3.0` izvorni kod](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Vodič za doprinos Python SDK-u](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [MCP projekti zajednice](https://github.com/topics/model-context-protocol)

## Što slijedi

Prethodno: [Napredne teme](../05-AdvancedTopics/README.md) |
Neobavezna vježba: [Lokalni primjer CSV-a](samples/python/README.md) |
Sljedeće: [Lekcije iz ranog usvajanja](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->