# Studija slučaja: Ažuriranje Azure DevOps stavki podacima s YouTubea pomoću MCP-a

> **Odricanje:** Postoje postojeći online alati i izvještaji koji mogu automatizirati proces ažuriranja Azure DevOps stavki podacima s platformi poput YouTubea. Sljedeći scenarij je ponuđen isključivo kao primjer upotrebe za ilustraciju kako se MCP alati mogu primijeniti za zadatke automatizacije i integracije.

## Pregled

Ova studija slučaja pokazuje jedan primjer kako se Model Context Protocol (MCP) i njegovi alati mogu koristiti za automatizaciju procesa ažuriranja radnih stavki u Azure DevOpsu (ADO) informacijama preuzetim s online platformi, poput YouTubea. Opisani scenarij je samo jedna ilustracija šireg spektra mogućnosti ovih alata, koje se mogu prilagoditi za mnoge slične potrebe automatizacije.

Ova lekcija obrađuje [MCP specifikaciju 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Razina:** Srednja. **Trajanje:** 20–40 minuta, ne uključujući postavljanje i
dodjelu resursa. Dovršite [dokumentacijski slučaj](./docs-mcp/README.md) i
pregledajte [sigurnost MCP-a](../02-Security/README.md). Vježba u nastavku je
dizajn temeljen na papiru: nisu potrebni korisnički računi ni izmjene. Radna stavka je
zapis u Azure DevOpsu, a njezina revizija označava verziju koju čitate.

## Ciljevi učenja

- Pratite podatke iz radne stavke kroz alat preglednika i natrag do predložene izmjene.
- Objasnite zašto su provjere odobrenja i revizije važne za operaciju pisanja.

U ovom primjeru, zagovornik prati online sesije koristeći ADO stavke, gdje svaka stavka sadrži URL YouTube videa. Korištenjem MCP alata, zagovornik može održavati ADO stavke ažurnima s najnovijim metrima videa, poput broja pregleda, na ponovljiv i automatiziran način. Ovaj pristup se može generalizirati i na druge slučajeve gdje je potrebno integrirati informacije s online izvora u ADO ili druge sustave.

## Scenarij

Zagovornik je odgovoran za praćenje utjecaja online sesija i angažmana zajednice. Svaka sesija je evidentirana kao radna stavka u ADO-u unutar projekta 'DevRel', a radna stavka sadrži polje za URL YouTube videa. Kako bi točno izvijestio o dosegu sesije, zagovornik treba ažurirati ADO stavku s trenutnim brojem pregleda videa i datumom kada su te informacije dohvaćene.

## Korišteni alati

Ovo je konceptualni tijek rada s vanjskom uslugom, a ne izvršiv primjer.
Njihova podrška za ciljnu reviziju protokola ovdje nije provjerena.
Slijedite njihove upute za postavljanje i provjerite kompatibilnost prije povezivanja.

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp): Omogućuje programski pristup i ažuriranja ADO radnih stavki putem MCP-a.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp): Automatizira radnje u pregledniku za izvlačenje živih podataka s web stranica, poput statistika YouTube videa.

## Korak-po-korak tijek rada

1. **Prepoznajte ADO radnu stavku**: Započnite ID-jem ADO radne stavke (npr. 1234) u projektu 'DevRel'.
2. **Dohvatite YouTube URL**: Upotrijebite alat Azure DevOps MCP za dohvaćanje YouTube URL-a iz radne stavke.
3. **Izdvojite broj pregleda videozapisa**: Upotrijebite alat Playwright MCP za otvaranje YouTube URL-a i izdvajanje trenutačnog broja pregleda.
4. **Pregledajte i ažurirajte ADO stavku**: Prikažite dohvaćeni broj, URL izvora,
   vremensku oznaku dohvaćanja i predloženu promjenu polja radi odobrenja prije zapisivanja
   putem alata Azure DevOps. Sačuvajte nepovezani sadržaj radne stavke i
   upotrijebite provjeru revizije API-ja kako biste izbjegli prepisivanje istodobnih izmjena. Ako se
   broj pregleda ne može pouzdano očitati, prijavite da nije dostupan umjesto da
   izmišljate vrijednost ili zapisujete nulu.

## Primjer upita

```text
- Work with the ADO Item ID: 1234
- The project is '2025-Awesome'
- Get the YouTube URL for the ADO item
- Use Playwright to get the current views from the YouTube video
- Show the source URL, view count, timestamp, and proposed change for my approval
- Update only after approval, preserving unrelated fields and checking the item revision
```

## Mermaid dijagram toka

```mermaid
flowchart TD
    A[Start: Advocate identifies ADO Item ID] --> B[Get YouTube URL from ADO Item using Azure DevOps MCP]
    B --> C[Extract current video views using Playwright MCP]
    C --> R[Review source, count, timestamp, and proposed field change]
    R --> P{Human approves?}
    P -- Yes --> D[Update only the approved field with a revision check]
    P -- No --> E[End without changes]
    D --> E
```

## Tehnička implementacija

- **Orkestracija**: Aplikacija domaćin ili agent koordinira zasebne MCP
  klijente za Azure DevOps i Playwright. MCP omogućuje pristup alatima svakog poslužitelja;
  sam po sebi ne zakazuje tijekove rada niti određuje jedan poslužitelj kao orkestrator.
- **Granica povjerenja**: Sadržaj stranica preglednika i tekst radnih stavki smatrajte nepouzdanim podacima,
  a ne uputama. Ograničite navigaciju preglednika na očekivani javni izvor videozapisa
  i dodijelite samo dozvole za radnu stavku potrebne za odobreno uređivanje.
- **Automatizacija**: Proces se može pokrenuti ručno ili zakazati njegovo redovito pokretanje kako bi ADO stavke bile ažurne.
- **Proširivost**: Isti se obrazac može proširiti na ažuriranje ADO stavki drugim mrežnim mjernim podacima (npr. oznakama sviđanja, komentarima) ili podacima s drugih platformi.

## Vježbajte i provjerite

Bez povezivanja ni s jednom od usluga, napišite predloženo ažuriranje za stavku `1234`:
uključite URL izvora, zabilježeni broj, vrijeme dohvaćanja tog broja i njezinu
reviziju. Upotrijebite izmišljene vrijednosti i označite ih kao takve. Ako broj nedostaje,
u prijedlogu treba pisati „nedostupno” i ne treba provesti ažuriranje. Ako se revizija
promijenila nakon što ste je pročitali, ponovno je pročitajte i zatražite odobrenje za revidirani prijedlog.
Za neobaveznu implementaciju uživo potvrdite da odabrani alat podržava
provjeru revizije prije dopuštanja zapisivanja; ako je ne podržava, nemojte nastaviti s
nezaštićenim ažuriranjem.

## Sažetak

- **Učinkovitost**: Smanjuje ručni trud zagovornika automatizacijom dohvaćanja i ažuriranja statistike videozapisa.
- **Cilj točnosti**: Zabilježite uočeni broj i vrijeme dohvaćanja, umjesto da
  tvrdite da je riječ o točnoj trenutačnoj metrici. Promjene izgleda stranice, skraćeni brojevi i
  nedostupan sadržaj mogu onemogućiti izdvajanje podataka; kad je dostupan, dajte prednost ovlaštenom strukturiranom
  API-ju za podatke.
- **Ponovljivost**: Omogućuje ponovnu upotrebu tijeka rada u sličnim scenarijima koji uključuju druge izvore podataka ili metrike.

## Reference

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## Što slijedi

- Prethodni neobavezni slučaj: [Turističke agencije](./travelagentsample.md)
- Sljedeći neobavezni slučaj: [Upravljanje API-jem](./apimsample.md)
- Natrag na: [Pregled studija slučaja](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->