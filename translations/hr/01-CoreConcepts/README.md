# Osnovni koncepti MCP-a: hostovi, klijenti i poslužitelji

**Prethodno:** [Uvod u MCP](../00-Introduction/README.md) ·
**Sljedeće:** [Revizija od 2026-07-28](./mcp-2026-07-28.md)

Ova je lekcija usmjerena na [MCP specifikaciju 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Osnovni pojmovi MCP-a](../../../translated_images/hr/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

Odaberite gornju sliku da biste pogledali neobavezni videozapis lekcije. Možda prikazuje
raniju reviziju protokola; za trenutačni model zahtjeva koristite ovu lekciju.

Protokol [konteksta modela (MCP)](https://github.com/modelcontextprotocol)
pruža standardni način na koji se aplikacije mogu povezati s vanjskim alatima i
podacima. Veliki jezični model (LLM) može predložiti upotrebu alata, ali
aplikacija odlučuje hoće li poslati zahtjev i što će podijeliti.

**Preduvjet:** Pročitajte [uvod](../00-Introduction/README.md). Nije
potrebno programsko okruženje, račun ni prethodno iskustvo s MCP-om za
konceptualnu vježbu.

**Procijenjeno vrijeme:** 20–40 minuta, ne uključujući postavljanje i preuzimanja. Pročitajte
arhitekturu, osnovne elemente poslužitelja, tijek informacija i ključne zaključke, a zatim
dovršite vježbu. Pojedinosti protokola i kod specifičan za pojedini jezik neobavezni su referentni materijal; vratite im se nakon prve lekcije o poslužitelju.
neobavezni su referentni materijal; vratite im se nakon prve lekcije o poslužitelju.

## Pojmovi koje treba poznavati

- **Protokol:** dogovorena pravila za razmjenu poruka.
- **Domaćin:** aplikacija koju upotrebljavate. Njezin **klijent** šalje MCP poruke
  **poslužitelju**, programu koji pruža mogućnosti.
- **Prijenos:** standardni ulaz/izlaz (stdio) povezuje
  lokalne procese; Streamable HTTP šalje poruke putem HTTP-a.
- **JSON-RPC:** format za zahtjeve i odgovore zapisane u JSON-u.
  **Shema** opisuje oblik i ograničenja podataka, kao što su ulazni podaci alata.
- **Mogućnost:** podržana značajka. **Otkrivanje** omogućuje klijentu da sazna što
  poslužitelj podržava; **URI** je identifikator resursa.
- **Zahtjev s više ciklusa razmjene (MRTR):** zahtjev pri kojem poslužitelj vraća
  rezultat koji zahtijeva unos, a klijent može ponoviti zahtjev sa zatraženim unosom.

## Ključni ciljevi učenja

Do kraja ove lekcije, naučit ćete:

- Razumjeti arhitekturu MCP klijent-poslužitelj.
- Prepoznati uloge i odgovornosti hostova, klijenata i poslužitelja.
- Analizirati ključne značajke koje MCP čine fleksibilnim slojem za integraciju.
- Naučiti kako informacije teku unutar MCP ekosustava.
- Opisati siguran zahtjev za alat i provjeriti svoje razumijevanje na primjeru.

## MCP arhitektura: detaljniji pogled

MCP ekosustav temelji se na klijent-poslužiteljskoj strukturi. Ova modularna struktura omogućava AI aplikacijama učinkovitu interakciju s alatima, bazama podataka, API-jima i kontekstualnim resursima. Razložimo ovu arhitekturu na njezine osnovne komponente.

U svojoj je srži, MCP usklađen s klijent-poslužiteljskom arhitekturom gdje domaćinska aplikacija može povezati više poslužitelja:

```mermaid
flowchart LR
    Model["Language model (local or remote)"]
    subgraph "Host application"
        Host["Orchestration, policy, and consent"]
        C1["MCP client A"]
        C2["MCP client B"]
        C3["MCP client C"]
        Host <--> C1
        Host <--> C2
        Host <--> C3
    end
    Host <-->|"Model provider API"| Model
    C1 <-->|"MCP"| S1["Local MCP server A"]
    C2 <-->|"MCP"| S2["Local MCP server B"]
    C3 <-->|"MCP"| S3["Remote MCP server C"]
    S1 <--> D1[("Local data source A")]
    S2 <--> D2[("Local data source B")]
    S3 <-->|"Web API"| D3[("Remote service")]
```

- **MCP domaćini**: Programi poput VSCode-a, Claude Desktopa, IDE-ova ili AI alata koji žele pristupiti podacima preko MCP-a
- **MCP klijenti**: Komponente protokola koje održavaju jednu logičku vezu
  s poslužiteljem; MCP `2026-07-28` zahtjevi ne ovise o jednoj trajnoj
  vezi ili sesiji

- **MCP poslužitelji**: Laki programi koji preko standardiziranog Model Context Protokola izlažu specifične mogućnosti
- **Lokalni izvori podataka**: Datoteke, baze podataka i servisi na vašem računalu koje MCP poslužitelji mogu sigurno pristupiti
- **Udaljene usluge**: Vanjski sustavi dostupni putem interneta kojima se MCP poslužitelji mogu povezati preko API-ja.

Specifikacija MCP-a standard je koji se razvija i koristi verzioniranje temeljeno na datumima
(format YYYY-MM-DD). Trenutačna stabilna verzija protokola je **2026-07-28**
(provjereno 3. prosinca 2026.). Pogledajte
[specifikaciju protokola 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/).

> **Trenutačno izdanje:** MCP `2026-07-28` čini protokol bezstanjskim na
> transportnom sloju uklanjanjem `initialize` rukovanja i ID-ova sesije na razini protokola
> . Također formalizira okvir Extensions i zastarjelima proglašava
> Roots, Sampling i Logging u korist novijih obrazaca. Pogledajte
> [Što je novo u MCP-u: specifikacija od 2026-07-28](./mcp-2026-07-28.md)
> za objašnjenje i upute za migraciju. Neobavezni primjeri koda u nastavku
> namijenjeni su `2026-07-28`; lekcija o izdanju tako označava povijesnu usporedbu.

### 1. Domaćini

U Model Context Protocolu (MCP), **Hostovi** su AI aplikacije koje služe kao primarno sučelje putem kojeg korisnici komuniciraju s protokolom. Hostovi koordiniraju više MCP poslužitelja putem namjenskih klijenata, s jednim logičkim odnosom klijenta po poslužitelju. Primjeri Hostova uključuju:

- **AI aplikacije**: Claude Desktop, Visual Studio Code, Claude Code
- **Razvojna okruženja**: IDE-i i uređivači koda s MCP integracijom  
- **Prilagođene aplikacije**: Specijalizirani AI agenti i alati

**Domaćini** su aplikacije koje koordiniraju interakcije s AI modelima. Oni:

- **Orkestriraju AI modele**: Izvršavaju ili komuniciraju s LLM-ovima za generiranje odgovora i koordinaciju AI tijekova rada
- **Upravljaju odnosima klijenata**: Stvaraju i upravljaju jednim MCP klijentom za svaki MCP
  poslužitelj kojeg domaćin koristi
- **Kontroliraju korisničko sučelje**: Rukovode tijekom razgovora, korisničkim interakcijama i prikazom odgovora  
- **Sprovode sigurnost**: Kontroliraju dozvole, sigurnosna ograničenja i autentifikaciju
- **Rukovode pristankom korisnika**: Upravljaju odobrenjem korisnika za dijeljenje podataka i izvršavanje alata

### 2. Klijenti

**Klijenti** su komponenti protokola koje stvara domaćin za određene MCP
poslužitelje. Ovo je logički odnos jedan-na-jedan, a ne zahtjev za
trajnom mrežnom vezom. U MCP `2026-07-28`, svaki zahtjev je
samostalno sadržan i može ga obraditi bilo koja instanca poslužitelja.

**Klijenti** su povezničke komponente unutar domaćinske aplikacije. Oni:

- **Komunikacija protokola**: Šaljite zahtjeve JSON-RPC 2.0, kao što su `tools/call`, `resources/read`, i `prompts/get`; korisnička poruka u chatu sama po sebi nije MCP zahtjev
- **Otkrivanje mogućnosti**: Upotrijebite `server/discover` za informacije o podržanim
  verzijama protokola, mogućnostima i proširenjima
- **Izvršavanje alata**: Šaljite pozive alata koje je ovlastio domaćin i vraćajte njihove rezultate domaćinu
- **Ažuriranja u stvarnom vremenu**: Omogućite primanje podržanih obavijesti o promjenama pomoću `subscriptions/listen`
- **Obrada odgovora**: Dekodirajte rezultate protokola; domaćin odlučuje što će dospjeti do modela i korisničkog sučelja

### 3. Poslužitelji

**Serveri** su programi koji pružaju kontekst, alate i mogućnosti MCP klijentima. Mogu se izvršavati lokalno (na istom računalu kao i Host) ili udaljeno (na vanjskim platformama) te su odgovorni za obradu zahtjeva klijenata i pružanje strukturiranih odgovora. Serveri izlažu specifične funkcionalnosti putem standardiziranog Model Context Protocol-a.

**Serveri** su servisi koji pružaju kontekst i mogućnosti. Oni:

- **Registracija značajki**: Registrirajte i izložite dostupne primitive (resursi, upiti, alati) klijentima
- **Obrada zahtjeva**: Primajte i izvršavajte pozive alata, zahtjeve za resursima i zahtjeve za upitima od klijenata
- **Pružanje konteksta**: Pružajte kontekstualne informacije i podatke kako biste poboljšali odgovore modela
- **Upravljanje stanjem**: Održavajte stanje aplikacije pomoću eksplicitnih identifikatora koji se prosljeđuju
  u zahtjevima kada je potrebno; MCP `2026-07-28` nema sesije na razini protokola
- **Obavijesti u stvarnom vremenu**: Šaljite obavijesti o promjenama samo klijentima koji su se uključili putem `subscriptions/listen`; napredak povezan sa zahtjevom ostaje u toku odgovora na izvorni zahtjev

Poslužitelji mogu biti razvijeni od strane bilo koga za proširenje mogućnosti modela specijaliziranim funkcionalnostima, i podržavaju scenarije lokalnog i udaljenog postavljanja.

### 4. Primitive poslužitelja

Poslužitelji u Model Context Protocolu (MCP) pružaju tri osnovna **primitiva** koja definiraju temeljne gradivne blokove za bogate interakcije između klijenata, hostova i jezičnih modela. Ti primitivni definiraju vrste kontekstualnih informacija i akcija dostupnih putem protokola.

MCP poslužitelji mogu izložiti bilo koju kombinaciju sljedeća tri osnovna primitiva:

#### Resursi 

**Resursi** su izvori podataka koji pružaju kontekstualne informacije AI aplikacijama. Predstavljaju statički ili dinamički sadržaj koji može poboljšati razumijevanje modela i donošenje odluka:

- **Kontekstualni podaci**: Strukturirane informacije i kontekst za korištenje AI modela
- **Baze znanja**: Spremišta dokumenata, članci, priručnici i znanstveni radovi
- **Lokalni izvori podataka**: Datoteke, baze podataka i informacije lokalnog sustava  
- **Vanjski podaci**: Odgovori API-ja, web servisi i podaci udaljenih sustava
- **Dinamički sadržaj**: Podaci u stvarnom vremenu koji se ažuriraju prema vanjskim uvjetima

Resursi se identificiraju URI-jevima i podržavaju otkrivanje kroz metode `resources/list` te dohvat kroz `resources/read`:

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

Ovi URI-jevi su ilustrativni identifikatori, a ne zahtjevi za pristup tim sustavima.
Resursi s parametrima oglašavaju se putem `resources/templates/list`.
Domaćin odabire koji će sadržaj resursa uključiti u kontekst modela.

#### Upiti

**Upiti** su predlošci za višekratnu uporabu koji pomažu strukturirati interakcije s jezičnim modelima. Pružaju standardizirane obrasce interakcije i predloške tijeka rada:

- **Interakcije temeljene na predlošcima**: Unaprijed strukturirane poruke i početne fraze za razgovor
- **Predlošci tijeka rada**: Standardizirani nizovi za uobičajene zadatke i interakcije
- **Primjeri s nekoliko pokušaja**: Predlošci temeljeni na primjerima za davanje uputa modelu
- **Upute koje odabire domaćin**: Predlošci koje domaćin može uključiti u kontekst modela, a ne način na koji poslužitelj može nadjačati sistemske upute domaćina
- **Dinamički predlošci**: Parametrizirani upiti koji se prilagođavaju određenim kontekstima

Upiti podržavaju zamjenu varijabli i mogu se pronaći putem `prompts/list` i dohvatiti s `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

Ovo je ilustrativni tekst predloška, a ne MCP poruka na žici niti obvezna
sintaksa interpolacije. Poslužitelj implementira zamjenu argumenata; korisnik
obično odabire prompt putem hosta.

#### Alati

**Alati** su izvršive funkcije koje model može predložiti za upotrebu. Domaćin primjenjuje provjere pravila i privole, a zatim njegov MCP klijent šalje poziv poslužitelju. Alati predstavljaju „glagole” MCP ekosustava:

- **Izvršne funkcije**: Pojedinačne operacije koje modeli mogu pozvati s određenim parametrima
- **Integracija vanjskih sustava**: Pozivi API-ja, upiti baza podataka, radnje nad datotekama, izračuni
- **Jedinstveni identitet**: Svaki alat ima jedinstveno ime, opis i shemu parametara
- **Strukturirani ulaz/izlaz**: Alati prihvaćaju validirane parametre i vraćaju strukturirane, tipizirane odgovore
- **Mogućnosti izvođenja radnji**: Omogućuju modelima izvođenje stvarnih radnji i dohvat podataka u stvarnom vremenu

Alati su definirani s JSON Shemom za validaciju parametara i otkrivaju se putem `tools/list` i izvršavaju putem `tools/call`. Alati također mogu uključivati **ikone** kao dodatne metapodatke za bolju prezentaciju korisničkog sučelja.

**Oznake alata**: Alati podržavaju oznake ponašanja (npr. `readOnlyHint`, `destructiveHint`) koje opisuju namjeravano ponašanje. To su nepouzdane naznake, a ne dodjele dopuštenja ni dokaz sigurnosti.

Ova definicija konceptualnog alata protokolarni je podatak, a ne poziv za registraciju u SDK-u:

```json
{
  "name": "search_products",
  "description": "Search the product catalog",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": { "type": "string", "minLength": 1 },
      "category": { "type": "string" },
      "max_results": { "type": "integer", "minimum": 1, "maximum": 100 }
    },
    "required": ["query"],
    "additionalProperties": false
  }
}
```

Poslužitelj provjerava argumente i primjenjuje zadane vrijednosti za izostavljene argumente u svojoj
implementaciji; JSON Schema `default` anotacija ne popunjava vrijednosti.
Pri prilagodbi MCP alata za pružatelja modela sačuvajte cijelu
`inputSchema`, uključujući `$defs`, reference i ključne riječi za sastavljanje. Nemojte
je rekonstruirati samo iz `properties` i `required`. Ako pružatelj ne
podržava neku značajku sheme, prijavite to ograničenje umjesto da je prešutno izostavite
ograničenja. Zadržite validaciju na strani poslužitelja čak i kada validaciju provodi i host.
Pogledajte završna [pravila za shemu alata](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## Primitivi klijenta

U Protokolu konteksta modela (MCP), **klijenti** mogu izložiti primitivce koji omogućuju poslužiteljima da zatraže dodatne mogućnosti od glavne aplikacije. Ovi klijentski primitivci omogućuju bogatiju, interaktivniju implementaciju poslužitelja koja može pristupiti mogućnostima AI modela i interakcijama korisnika.

### Uzorak (Sampling)

> **Zastarjelo u MCP-u `2026-07-28`:** Uzorak ostaje dostupan radi
> kompatibilnosti, ali nove implementacije trebaju se izravno integrirati s API-jem
> dobavljača LLM-a. Može biti uklonjen u prvoj reviziji specifikacije
> objavljenoj na ili nakon 28. srpnja 2027. Pogledajte
> [Što se promijenilo u MCP-u: Specifikacija 2026-07-28](./mcp-2026-07-28.md).

**Uzorak (Sampling)** omogućuje poslužiteljima da zatraže dovršetke jezičnog modela od AI aplikacije klijenta. Ovaj primitivac omogućuje poslužiteljima da pristupe mogućnostima LLM-a bez ugrađivanja vlastitih ovisnosti o modelu:

- **Pristup neovisan o modelu**: Poslužitelji mogu zatražiti dovršetke bez uključivanja SDK-ova za LLM-ove ili upravljanja pristupom modelima
- **AI ograničen na zahtjev**: Poslužitelj može zatražiti dovršetak dok obrađuje podržani zahtjev klijenta, u skladu s pravilima hosta
- **Rekurzivne interakcije s LLM-om**: Podržava složene scenarije u kojima je poslužiteljima potrebna pomoć AI-ja pri obradi
- **Dinamičko generiranje sadržaja**: Omogućuje poslužiteljima stvaranje kontekstualnih odgovora pomoću modela hosta
- **Podrška za pozivanje alata**: Poslužitelji mogu uključiti `tools` i `toolChoice` parametre kako bi omogućili modelu klijenta pozivanje alata tijekom uzorkovanja

U ovoj reviziji, uzorkovanje kompatibilnosti ugrađuje `sampling/createMessage` u
jedan `InputRequiredResult`; to nije zaseban RPC od poslužitelja prema klijentu.

### Korijeni (Roots)

> **Zastarjelo u MCP-u `2026-07-28`:** Korijeni ostaju dostupni radi
> kompatibilnosti, ali nove implementacije trebaju prosljeđivati direktorije ili datoteke putem
> parametara alata, URI resursa ili konfiguracije poslužitelja. Korijeni su
> podobni za uklanjanje u prvoj reviziji specifikacije objavljenoj na ili nakon
> 28. srpnja 2027. Pogledajte
> [Što se promijenilo u MCP-u: Specifikacija 2026-07-28](./mcp-2026-07-28.md).

**Korijeni (Roots)** pružaju standardizirani način da klijenti identificiraju lokacije u datotečnom sustavu
koje su relevantne za poslužitelje:

- **Naznake datotečnog sustava**: Identificiraju direktorije i datoteke relevantne za zahtjev
- **Odvojena autorizacija**: Ne daju pristup niti ne nameću sigurnosnu granicu
- **Sposobnost po zahtjevu**: Klijenti oglašavaju podršku za Korijene u metapodacima zahtjeva
- **Identifikacija bazirana na URI**: Korijeni koriste `file://` URI-je za identifikaciju dostupnih direktorija i datoteka

U MCP-u `2026-07-28`, poslužitelj zatraži `roots/list` putem
`InputRequiredResult` tijekom obrade podržanog klijentskog zahtjeva. Klijent
vraća korijene kad pokuša ponovno taj izvorni zahtjev.

### Prikupljanje (Elicitation)  

**Prikupljanje (Elicitation)** omogućuje poslužiteljima da zatraže dodatne informacije ili potvrdu od korisnika putem korisničkog sučelja klijenta:

- **Zahtjevi korisničkog unosa**: Poslužitelji mogu tražiti dodatne informacije kada su potrebne za izvođenje alata
- **Dijalozi za potvrdu**: Traže odobrenje korisnika za osjetljive ili važne operacije
- **Interaktivni tijekovi rada**: Omogućuju poslužiteljima kreiranje korak-po-korak korisničkih interakcija
- **Dinamičko prikupljanje parametara**: Prikupljaju nedostajuće ili opcionalne parametre tijekom izvođenja alata

Elicitacija koristi `elicitation/create` metodu unutar
`InputRequiredResult` za prikupljanje korisničkog unosa putem sučelja klijenta.
Domaćin mora oglasiti odgovarajuću mogućnost elicitationa. Može odbiti
ili otkazati, a poslužitelj ne smije pretpostaviti da će uslijediti ponovni pokušaj. Elicitacija obrasca
ne smije prikupljati lozinke, tokene ni druge osjetljive vjerodajnice.

**Elicitacija u načinu URL-a**: Poslužitelji mogu zatražiti izvanpojasnu web-interakciju.
Aplikacija domaćin prikazuje odredište korisniku na pregled; dovršetak te interakcije
sam po sebi nije ovlaštenje za izvršavanje nepovezane radnje alata. U ovoj
reviziji klijent saznaje ishod ponovnim pokušajem izvornog zahtjeva, a ne
putem `notifications/elicitation/complete`.

### Evidencija

> **Zastarjelo u MCP `2026-07-28`:** Evidencija ostaje dostupna radi
> kompatibilnosti, ali nove implementacije trebaju koristiti `stderr` sa stdio i
> OpenTelemetry za strukturiranu promatranost. Evidencija je predmet uklanjanja
> u prvom izdanju revizije specifikacije na ili nakon 28. srpnja 2027. Pogledajte
> [Što je promijenjeno u MCP-u: Specifikacija 2026-07-28](./mcp-2026-07-28.md).

**Evidencija** omogućava poslužiteljima slanje strukturiranih log poruka klijentima za otklanjanje pogrešaka, nadzor i operativni uvid:

- **Podrška za otklanjanje pogrešaka**: Omogućava poslužiteljima detaljne zapisnike izvršenja za rješavanje problema
- **Operativni nadzor**: Šalje statusne ažuriranja i metrike performansi klijentima
- **Izvještavanje o pogreškama**: Pruža detaljan kontekst pogreške i dijagnostičke informacije
- **Revizijski tragovi**: Stvara sveobuhvatne zapise operacija i odluka poslužitelja

Bilježenje kompatibilnosti zahtijeva `io.modelcontextprotocol/logLevel` u
izvornog zahtjeva `_meta`; bez toga poslužitelj ne smije emitirati
`notifications/message`. `logging/setLevel` je uklonjen. Nikada nemojte pisati dijagnostičke
zapise na stdout stdio poslužitelja, koji je rezerviran za poruke protokola.

## Tok informacija u MCP-u

Protokol Model Context (MCP) definira strukturirani protok informacija između domaćina, klijenata, poslužitelja i modela. Razumijevanje ovog protoka pomaže razjasniti kako se korisnički zahtjevi obrađuju i kako se vanjski alati i podaci integriraju u odgovore modela.

- **Domaćin stvara klijenta**
  Domaćin stvara protokolnog klijenta za poslužitelj koji upotrebljava stdio ili Streamable HTTP, dva standardna prijenosa. Prilagođeni prijenosi zahtijevaju izričit dogovor; WebSocket nije standardni MCP prijenos.

- **Otkrivanje verzije i mogućnosti**
  Klijent može pozvati `server/discover` kako bi saznao koje verzije i mogućnosti poslužitelj podržava. Svaki zahtjev sadrži svoju verziju i mogućnosti klijenta u `_meta`; inicijalizacijsko rukovanje ne uspostavlja sesiju.

- **Korisnički zahtjev**  
  Korisnik komunicira s domaćinom (npr. unosi upit ili naredbu). Domaćin koordinira razgovor s modelom; MCP klijent ne zamjenjuje domaćina niti poziva model u njegovo ime.

- **Upotreba resursa ili alata**  
  - Klijent može zatražiti dodatni kontekst ili resurse od poslužitelja (kao što su datoteke, zapisi u bazi podataka ili članci iz baze znanja) kako bi obogatio razumijevanje modela.
  - Ako model predloži alat (npr. za dohvaćanje podataka ili izvođenje izračuna), domaćin provjerava dopuštenja i sva potrebna odobrenja prije nego što njegov klijent pošalje naziv i argumente poslužitelju.

- **Izvršavanje na poslužitelju**  
  Poslužitelj prima zahtjev za resurs ili alat, izvršava potrebne operacije (kao što su pokretanje funkcije, postavljanje upita bazi podataka ili dohvaćanje datoteke), a zatim klijentu vraća rezultate u strukturiranom obliku.

- **Generiranje odgovora**  
  Klijent vraća rezultat protokola domaćinu. Domaćin tretira sadržaj poslužitelja kao nepouzdane podatke i odlučuje što uključiti u interakciju s modelom.

- **Prikaz rezultata**  
  Domaćin korisniku prikazuje odgovor modela i relevantne rezultate alata ili resursa. MCP ne standardizira API pružatelja modela ni korisničko sučelje domaćina.

Ovaj protok omogućava MCP-u podršku za napredne, interaktivne i kontekstualno svjesne AI aplikacije bešavnim povezivanjem modela s vanjskim alatima i izvorima podataka.

## Arhitektura protokola i slojevi

MCP se sastoji od dva različita arhitektonska sloja koja zajedno rade kako bi pružila potpuni komunikacijski okvir:

### Sloj podataka

**Sloj podataka** implementira osnovni MCP protokol koristeći **JSON-RPC 2.0** kao temelj. Ovaj sloj definira strukturu poruka, semantiku i obrasce interakcija:

#### Osnovne komponente

- **JSON-RPC 2.0 protokol**: Sva komunikacija upotrebljava standardizirani format poruka JSON-RPC 2.0 za pozive metoda, odgovore i obavijesti
- **Verzioniranje i otkrivanje**: Zahtjev navodi verziju protokola i mogućnosti klijenta; `server/discover` otkriva podršku poslužitelja
- **Primitivi poslužitelja**: Omogućuje poslužiteljima pružanje osnovnih funkcionalnosti putem alata, resursa i predložaka
- **Unos klijenta**: Upotrebljava MRTR za prikupljanje korisničkog unosa (traženje dodatnog unosa); uzorkovanje i korijeni ostaju zastarjele značajke kompatibilnosti
- **Obavijesti**: Razdvaja pretplate na promjene uz izričitu prijavu od napretka povezanog sa zahtjevima

#### Ključne značajke

- **Pregovaranje o verziji protokola**: Koristi verzioniranje temeljeno na datumu (YYYY-MM-DD) radi osiguravanja kompatibilnosti
- **Otkrivanje mogućnosti**: Klijenti mogu otkriti mogućnosti poslužitelja i navesti vlastite u svakom zahtjevu
- **Eksplicitno stanje aplikacije**: Stanje se specificira uobičajenim argumentima, kao što je identifikator košarice koji izdaje poslužitelj, a ne skrivenim sesijama protokola; identifikator nikad ne zamjenjuje autorizaciju

### Transportni sloj

**Transportni sloj** upravlja komunikacijskim kanalima, obrubom poruka i autentikacijom između sudionika MCP-a:

#### Podržani transportni mehanizmi

1. **Prijenos STDIO**:
   - Koristi JSON-RPC razdvojen znakom novog retka na standardnom ulazu/izlazu za izravnu komunikaciju između procesa
   - Prikladan za lokalne procese na istom računalu bez HTTP slušača
   - Često se koristi za implementacije lokalnih MCP poslužitelja

2. **Prijenos putem HTTP-a s podrškom za strujanje**:
   - Koristi HTTP POST za poruke od klijenta prema poslužitelju  
   - Vraća JSON ili odgovor ograničen na zahtjev s događajima koje šalje poslužitelj (SSE) odnosno tok događaja putem HTTP-a; HTTP klijenti moraju podržavati oboje
   - Omogućuje komunikaciju s udaljenim poslužiteljima preko mreža
   - Zaštićenim udaljenim poslužiteljima omogućuje primjenu MCP-ove specifikacije OAuth autorizacije
   - Nema samostalni GET tok događaja; promjene za koje se korisnik izričito prijavio koriste POST `subscriptions/listen` tok odgovora

#### Apstrakcija transporta

Transportni sloj apstrahira detalje komunikacije od sloja podataka, omogućujući isti JSON-RPC 2.0 format poruka na svim transportnim mehanizmima. Ova apstrakcija omogućava aplikacijama besprijekornu promjenu između lokalnih i udaljenih poslužitelja.

### Sigurnosna razmatranja

Implementacije MCP-a moraju se pridržavati nekoliko ključnih sigurnosnih načela kako bi osigurale sigurne, pouzdane i zaštićene interakcije tijekom svih operacija protokola:

- **Korisnička privola i kontrola**: Korisnici moraju dati izričitu privolu prije pristupa bilo kakvim podacima ili izvršavanja bilo kakvih operacija. Trebali bi imati jasnu kontrolu nad time koji se podaci dijele i koje su radnje odobrene, uz podršku intuitivnih korisničkih sučelja za pregled i odobravanje aktivnosti.

- **Privatnost podataka**: Korisnički podaci smiju biti dostupni samo uz izričitu privolu i moraju biti zaštićeni odgovarajućim kontrolama pristupa. Implementacije MCP-a moraju štititi od neovlaštenog prijenosa podataka i osigurati očuvanje privatnosti tijekom svih interakcija.

- **Sigurnost alata**: Učinite dostupne alate i njihove pozive vidljivima, omogućite korisnicima da ih odbiju i zatražite potvrdu za osjetljive operacije ili operacije s važnim posljedicama. MCP ne zahtijeva zaseban dijaloški okvir za potvrdu svakog poziva. Ovlaštenje na strani poslužitelja i dalje je obvezno, čak i ako je domaćin odobrio poziv.

To su odgovornosti implementacije, a ne jamstva koja se dobivaju samo
korištenjem MCP-a. Za HTTP provjerite `Origin`, razvojne slušatelje vežite uz
povratno sučelje, a zaštićene zahtjeve autentificirajte. Pogledajte
[zahtjeve za sigurnost prijenosa](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## Primjeri koda: ključne komponente

Ovi cjeloviti stdio poslužitelji izlažu `add` alat. Aritmetika čini primjer
determinističkim: nisu potrebni API za vremensku prognozu, vjerodajnice ni račun kod pružatelja modela.
Svaki SDK obrađuje uokvirivanje, otkrivanje, metapodatke za svaki zahtjev i omotnice rezultata.
Upotrijebite klijent konfiguriran za MCP `2026-07-28`, a ne `initialize`klijent namijenjen isključivo za taj protokol.
Ovo su referentne implementacije, a ne preduvjeti za konceptualnu
vježbu. Za vođeno postavljanje pokrenite
[prvu lekciju o poslužiteljima](../03-GettingStarted/01-first-server/README.md) umjesto toga;
ona pruža okruženje i tijek rada za testiranje.

### .NET: atributi i ubrizgavanje ovisnosti

Uz .NET SDK 10 izradite konzolni projekt i dodajte pakete s fiksnim verzijama:

```shell
dotnet new console -f net10.0 -n ConceptsServer
cd ConceptsServer
dotnet add package ModelContextProtocol --version 2.4.0
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

Zamijenite `Program.cs` s:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(options =>
    options.LogToStandardErrorThreshold = LogLevel.Trace);
builder.Services
    .AddMcpServer(options => options.ProtocolVersion = "2026-07-28")
    .WithStdioServerTransport()
    .WithTools<CalculatorTools>();

await builder.Build().RunAsync();

[McpServerToolType]
public sealed class CalculatorTools
{
    [McpServerTool(Name = "add"), Description("Add two numbers.")]
    public static double Add(double a, double b) => a + b;
}
```

Izgradite pomoću `dotnet build`. Konfigurirajte MCP klijent tako da pokrene `dotnet` s
s prevedenom `ConceptsServer.dll` putanjom kao argumentom. Upotrijebite prevedeni DLL
umjesto `dotnet run` kako izlazna datoteka međuverzije ne bi mogla pokvariti stdout.
Atributi opisuju alat; generički host .NET-a registrira ga i upravlja
gašenjem procesa poslužitelja. Ova apstrakcija hostinga .NET-a nije AI host
opisan ranije u lekciji.
Izričita verzija protokola odbacuje zastarjelu inicijalizaciju.

Izvori: [C# brzi početak za SDK v2.4.0](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
i [opcija verzije protokola](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java: moderne značajke poslužitelja

Java SDK razdvaja moderni protokol na
`io.modelcontextprotocol.modern`. Značajka alata pruža i operaciju popisa
i dohvat naziva; transport omogućuje protokol bez inicijalnog
rukovanja.

Uz JDK 25 i Maven izradite prazan direktorij projekta i stavite ovo
`pom.xml` u njega:

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>example</groupId>
  <artifactId>concepts-server</artifactId>
  <version>1.0.0</version>
  <properties>
    <maven.compiler.release>25</maven.compiler.release>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
  </properties>
  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-compiler-plugin</artifactId>
        <version>3.14.1</version>
      </plugin>
    </plugins>
  </build>
  <dependencies>
    <dependency>
      <groupId>io.modelcontextprotocol.sdk</groupId>
      <artifactId>mcp</artifactId>
      <version>2.2.0</version>
    </dependency>
  </dependencies>
</project>
```

Izradite `src/main/java` direktorije unutar projekta, a zatim ovo spremite kao
`src/main/java/AddServer.java`:

```java
import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.Implementation;
import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.McpSchema.Tool;
import io.modelcontextprotocol.modern.server.McpRequestContext;
import io.modelcontextprotocol.modern.server.McpServer;
import io.modelcontextprotocol.modern.server.McpSyncResponse;
import io.modelcontextprotocol.modern.server.feature.McpSyncTool;
import io.modelcontextprotocol.modern.server.feature.McpSyncToolRepository;
import io.modelcontextprotocol.modern.server.feature.ToolsFeature;
import io.modelcontextprotocol.modern.server.feature.ToolsPage;
import io.modelcontextprotocol.modern.server.transport.StdioMcpTransport;
import java.util.List;
import java.util.Map;

public class AddServer {
    public static void main(String[] args) {
        var definition = Tool.builder("add", Map.of(
                "type", "object",
                "properties", Map.of("a", Map.of("type", "number"),
                                     "b", Map.of("type", "number")),
                "required", List.of("a", "b"),
                "additionalProperties", false))
                .description("Add two numbers.").build();
        var add = McpSyncTool.of(definition, (context, request) -> {
            double a = ((Number) request.arguments().get("a")).doubleValue();
            double b = ((Number) request.arguments().get("b")).doubleValue();
            return McpSyncResponse.result(CallToolResult.builder()
                    .addContent(TextContent.builder(Double.toString(a + b)).build())
                    .build());
        });
        var tools = new McpSyncToolRepository() {
            public ToolsPage list(McpRequestContext context, String cursor) {
                return ToolsPage.of(List.of(definition));
            }
            public McpSyncTool find(McpRequestContext context, String name) {
                return "add".equals(name) ? add : null;
            }
        };
        var server = McpServer.builder()
                .serverInfo(Implementation.builder("Concepts", "1.0.0").build())
                .supportedVersions(List.of("2026-07-28"))
                .feature(ToolsFeature.ofSync(tools)).build();
        var transport = new StdioMcpTransport(server, McpJsonDefaults.getMapper());
        try {
            transport.start().block();
        } finally {
            transport.closeGracefully().block();
            server.closeGracefully();
        }
    }
}
```

Izgradite klasu i kopirajte njezine ovisnosti za vrijeme izvođenja:

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

Postavite klijenta da se pokreće `java` s argumentima `-cp`,
`target/classes;target/dependency/*`, i `AddServer`, koristeći projektni
direktorij kao radni direktorij. Na Linuxu i macOS-u upotrijebite `:` umjesto
`;` kao razdjelnik classpatha. Značajka provjerava argumente prije nego što se
obrađivač pokrene. Održavajte proces aktivnim pomoću `start().block()` dok se stdin ne zatvori.

Za Java projekt temeljen na okviru i upute za izgradnju upotrijebite
[Java rješenje first-server](../03-GettingStarted/01-first-server/solution/java/README.md).
Izvori: [moderni ogledni primjer stdio poslužitelja](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
i [provjerena značajka alata](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python: naznake tipova i dekoratori

Upotrijebite Python 3.13.17 i službeni `mcp` paket, a ne zasebni
treće strane `fastmcp` paket:

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

Pokrenite naredbu za instalaciju pomoću novijeg pipa koji podržava `--python`, ili
aktivirajte `.venv` i pokrenite `python -m pip install "mcp==2.3.0"`.
Spremite ovo kao `server.py`:

```python
from mcp.server import MCPServer

mcp = MCPServer("Concepts", version="1.0.0")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Konfigurirajte klijent da pokrene Python interpreter virtualnog okruženja
koristeći apsolutnu `server.py` putanju. Oznake tipova određuju shemu argumenata;
dekorator registrira funkciju. Ovaj poslužitelj podržava moderne zahtjeve;
SDK podržava i naslijeđene klijente, stoga izričito konfigurirajte klijent za
`2026-07-28` tijekom provjere ove lekcije.

Izvor: [minimalni poslužitelj za Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
i [implementacija poslužitelja](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript: sheme i tvornica poslužitelja

Upotrijebite Node.js 26.14.0. U praznom direktoriju instalirajte modularni serverski
paket i Zod:

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

Spremite ovo kao `server.mjs` (taj `.mjs` nastavak omogućuje ES module):

```javascript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
  const server = new McpServer({ name: "Concepts", version: "1.0.0" });
  server.registerTool(
    "add",
    {
      description: "Add two numbers.",
      inputSchema: z.object({ a: z.number(), b: z.number() })
    },
    ({ a, b }) => ({
      content: [{ type: "text", text: String(a + b) }]
    })
  );
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

Konfigurirajte klijent da se pokrene `node` s apsolutnom `server.mjs` putanjom.
`registerTool` povezuje validiranu shemu s njezinom implementacijom.
`serveStdio` odabire moderno ponašanje pri posluživanju; izravno povezivanje poslužitelja s
`StdioServerTransport` predstavlja naslijeđenu putanju u ovom SDK-u, čak i ako je verzija
konfigurirana. `legacy: "reject"` sprječava slučajno prebacivanje na rezervnu mogućnost.

Izvori: [primjeri registracije za TypeScript SDK v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
i [moderna ulazna točka za stdio](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### Isprobajte istu operaciju na različitim jezicima

Ako ste već konfigurirali modernog klijenta, pošaljite `server/discover`, zatim `tools/list`, i pozovite `add`
s `{"a": 2, "b": 3}`. Rezultat bi trebao predstavljati `5`. SDK-ovi mogu omotati
primitivni rezultat na različit način, stoga provjerite `content` i, ako postoji,
`structuredContent` umjesto da pretpostavite da svaki SDK vraća identičan tekst.
Pošaljite i nenumerički argument te potvrdite da ne uspijeva umjesto da proizvede
Provjerite podržane verzije u otkrivanju i stvarne metapodatke zahtjeva
metapodaci: samo pokrenuti proces ne dokazuje koji protokol pruža.

Sva četiri ugrađena poslužitelja koriste stdio i čekaju unos klijenta; pokretanje jednog u
običnom terminalu ne ispisuje odgovor u razgovoru. Zadržite stdout isključivo
za MCP poruke i koristite stderr za dijagnostiku. Ako klijent ne može pokrenuti
poslužitelj, provjerite izvršnu datoteku i apsolutnu putanju skripte ili DLL-a, njegov
radni direktorij i instaliranu verziju SDK-a. Ako otkrivanje ne uspije, provjerite koristi li
klijent `2026-07-28` umjesto starijeg rukovanja inicijalizacijom.
Pregledajte stderr poslužitelja umjesto da pretpostavite da proces koji je pokrenut
odgovara. Za vođeni klijent pogledajte
[lekciju o klijentu](../03-GettingStarted/02-client/README.md).

## Sigurnost i autorizacija

MCP uključuje nekoliko ugrađenih koncepata i mehanizama za upravljanje sigurnošću i autorizacijom tijekom cijelog protokola:

1. **Kontrola dopuštenja alata**:  
  Klijenti mogu za svaki zahtjev ili tijek rada odrediti koje alate model smije upotrebljavati.
  Time se smanjuje slučajno izlaganje modela, ali to nije upravljanje
  pristupom na strani poslužitelja. Poslužitelj mora neovisno autorizirati pozivatelja pri svakom zahtjevu.

2. **Autentikacija**:  
  Zaštićeni udaljeni poslužitelji slijede MCP OAuth specifikaciju autorizacije.
  Provjeravajte nosive tokene za predviđeni resurs i razlikujte
  autentikaciju (tko zove) od autorizacije (što smije učiniti).

3. **Validacija**:  
  Svaki alat definira očekivane vrste i ograničenja, a poslužitelj mora validirati
  argumente prije izvršavanja. Sama validacija sheme ne sprječava ubacivanje zlonamjernog koda:
  upotrebljavajte parametrizirane upite baze podataka, sigurne API-je za podprocese i izričito definirajte granice
  putanja u implementaciji.

4. **Ograničavanje učestalosti**:  
  Kako bi spriječili zloupotrebu i osigurali pravedno korištenje resursa poslužitelja, MCP poslužitelji mogu
  primijeniti ograničavanje učestalosti poziva alata i pristupa resursima. Ograničenja učestalosti mogu se
  primjenjivati po korisniku, vjerodajnici, operaciji ili globalno.

Kombiniranjem ovih mehanizama, MCP pruža sigurnu osnovu za integraciju jezičnih modela s vanjskim alatima i izvorima podataka, istovremeno pružajući korisnicima i programerima finu kontrolu pristupa i korištenja.

## Poruke protokola i tijek komunikacije

MCP komunikacija koristi strukturirane **JSON-RPC 2.0** poruke kako bi omogućila jasne i pouzdane interakcije između domaćina, klijenata i poslužitelja. Protokol definira specifične obrasce poruka za različite vrste operacija:

### Osnovne vrste poruka

#### Metapodaci zahtjeva i otkrivanje

- **Metapodaci za svaki zahtjev**: Svaki `2026-07-28` zahtjev je samostalan.
  Verzija protokola i mogućnosti klijenta u `_meta` su obvezni. Klijentov
  identitet (`clientInfo`) je PREPORUKA: primjeri u ovom tečaju šalju ga kao
  konvenciju i prihvaćaju zahtjeve bez njega. Sve troje su samoprijavljene
  tvrdnje klijenta, a ne autentifikacija; nikad ne odobravajte zahtjev na temelju
  njih. Korak `identity-is-optional` u
  [mrežnom transkriptu 3.17](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  to provjerava.
- **`server/discover` Zahtjev**: Dohvaća podržane verzije protokola, identitet poslužitelja
  te identitet, mogućnosti i proširenja kada su klijentu potrebni.
- **Zaglavlja protokola Streamable HTTP**: Zahtjevi HTTP-a uključuju `MCP-Protocol-Version` i
  `Mcp-Method`; `tools/call`, `resources/read`, a `prompts/get` uključuju i
  `Mcp-Name`, što odgovara tijelu `name` ili resursa `uri`. Zaglavlje protokola
  mora odgovarati metapodacima verzije u tijelu.

Ovaj `initialize`/`notifications/initialized` postupak rukovanja i ID-ovi sesija na razini protokola pripadaju
ranijim revizijama protokola i nisu dio MCP-a `2026-07-28`.

#### Poruke za otkrivanje

- **Zahtjev `tools/list`**: Otkriće dostupnih alata na poslužitelju
- **Zahtjev `resources/list`**: Popis dostupnih resursa (izvori podataka)
- **Zahtjev `prompts/list`**: Dohvat dostupnih predložaka promptova

#### Poruke o izvršavanju

- **Zahtjev `tools/call`**: Izvršava određeni alat s dano parametrima
- **Zahtjev `resources/read`**: Dohvaća sadržaj s određenog resursa
- **Zahtjev `prompts/get`**: Dohvaća predložak prompta s opcijskim parametrima

#### Zahtjevi za unos na strani klijenta

- **`elicitation/create`**: Poslužitelj traži korisnički unos putem klijentskog
  sučelja tijekom obrade klijentovog zahtjeva.
- **`sampling/createMessage`**: Zastarjeli zahtjev poslužitelja za LLM dovršetak.
- **`roots/list`**: Zastarjeli zahtjev poslužitelja za korijene datotečnog sustava klijenta.

Pod `2026-07-28`, zahtjevi poslužitelja prema klijentu za unos koriste obrazac višerundnog
`InputRequiredResult` umjesto oslanjanja na trajnu sesiju.

#### Poruke obavijesti

Obavijesti o promjenama zahtijevaju podržani `subscriptions/listen` zahtjev s
odgovarajućim filtrom za uključivanje i potvrdu. Ne emitiraju se
svakom povezanom klijentu:

- **`notifications/tools/list_changed`**: Poslužitelj obavještava klijenta o promjenama alata
- **`notifications/resources/list_changed`**: Poslužitelj obavještava klijenta o promjenama resursa  
- **`notifications/prompts/list_changed`**: Poslužitelj obavještava klijenta o promjenama promptova

Vezan uz zahtjev `notifications/progress` zahtijeva token napretka od
klijenta i ostaje povezan sa svojim izvornim zahtjevom, a ne s
tokom pretplate na promjene. Dovršeni rezultati otkrivanja, popisa i
rezultati čitanja resursa zahtijevaju `ttlMs` i `cacheScope`; upotrijebite oglašenu
svježinu i izolirajte privatne predmemorije prema kontekstu autorizacije, a ne samo prema
korisniku. Nemojte predmemorirati privremene rezultate MRTR-a ni rezultate ponovnih pokušaja koji nose
`inputResponses` ili `requestState`. Pogledajte
[pretplate](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
i [predmemoriranje](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### Struktura poruke

Sve MCP poruke slijede JSON-RPC 2.0 format s:

- **Poruke zahtjeva**: Sadrže `id` i `method`; suvremeni MCP zahtjevi također zahtijevaju `params._meta`, iako osnovni JSON-RPC čini `params` neobaveznim
- **Poruke odgovora**: Sadrže `id` te jedno od `result` ili `error`  
- **Poruke obavijesti**: Sadrže `method` i neobavezno polje `params` (nije potreban `id` niti se očekuje odgovor)

Objekti uspješnog rezultata također zahtijevaju `resultType`: `"complete"` za konačni
rezultat, ili `"input_required"` za privremeni rezultat MRTR-a. Smatrajte izostanak
`resultType` kao `"complete"` valjan samo ako dolazi s poslužitelja sa starijom revizijom protokola; poslužitelj od 2026-07-28 MORA ga poslati. Klijent MORA smatrati
vrijednost koju ne prepoznaje nevažećom. Pogreške protokola
`resultType` vrijednost koju ne prepoznaje nevažećom. Pogreške protokola
upotrebljavaju JSON-RPC `error`; neuspjeh izvršavanja alata može umjesto toga biti dovršen
rezultat alata s `isError: true`. Nemojte nijedno od toga smatrati uspješnim izlazom.

Ova strukturirana komunikacija osigurava pouzdane, pratljive i proširive interakcije koje podržavaju napredne scenarije poput ažuriranja u stvarnom vremenu, lanaca alata i robusnog rukovanja pogreškama.

### Proširenje zadataka

U MCP-u `2026-07-28`, Zadaci su službeno proširenje umjesto eksperimentalne
osnovne značajke. Koriste redizajnirani životni ciklus `tasks/get`, `tasks/update` i
`tasks/cancel`; `tasks/list` je uklonjen. Eksperimentalni
`2025-11-25` Tasks API nije kompatibilan unatrag s ovim proširenjem. Pogledajte
[Što je promijenjeno u MCP-u: Specifikacija 2026-07-28](./mcp-2026-07-28.md).

**Zadaci** pružaju trajne omotače izvršenja za odgođeni dohvat rezultata i
praćenje statusa:

- **Dugotrajne operacije**: Praćenje složenih izračuna, automatizacije tijeka rada i grupne obrade
- **Odgođeni rezultati**: Provjera statusa zadatka i dohvat rezultata po završetku operacija
- **Praćenje statusa**: Monitoriranje napretka zadatka kroz definirane faze životnog ciklusa
- **Višestupanjske operacije**: Podrška za složene tijekove rada koji obuhvaćaju više interakcija

Zadaci omotavaju standardne MCP zahtjeve kako bi omogućili asinkrone obrasce izvršenja za operacije koje se ne mogu odmah dovršiti.

## Ključne poruke

- **Arhitektura**: MCP koristi arhitekturu klijent-poslužitelj u kojoj domaćini upravljaju višestrukim vezama klijenata s poslužiteljima
- **Sudionici**: Ekosustav uključuje domaćine (aplikacije umjetne inteligencije), klijente (protokolne poveznike), i poslužitelje (pružatelje mogućnosti)
- **Mehanizmi prijenosa**: Komunikacija podržava stdio (lokalni) i Streamable
  HTTP (udaljeni); `2026-07-28` uklanja samostalni tok GET događaja
- **Temeljni primitivi**: Poslužitelji izlažu alate (izvršive funkcije), resurse (izvore podataka)i upute (predloške)
- **Primitivi klijenta**: Elicitacija podržava korisnički unos, dok su Sampling i
  Roots zadržani samo kao zastarjele značajke kompatibilnosti
- **Proširenja**: Službeno proširenje Tasks omogućuje trajno izvršavanje
  omotača za dugotrajne operacije
- **Temelj protokola**: Temelji se na JSON-RPC-u 2.0 s verzioniranjem prema datumu
  (trenutačno: `2026-07-28`)
- **Mogućnosti u stvarnom vremenu**: Podržava pretplate na promjene uz izričitu prijavu i obavijesti o napretku vezane uz zahtjev
- **Sigurnost na prvom mjestu**: Izričit pristanak korisnika, zaštita privatnosti podataka i siguran prijenos temeljni su zahtjevi

## Vježba

Vježbajte bez instaliranja ičega:

1. Korisnik traži od asistenta da zbroji 2 i 3. Odredite hosta, klijenta, poslužitelj,
   alat, unos i rezultat u ovom scenariju.
2. Navedite jednu radnju koju bi host trebao poduzeti prije poziva alata koji može imati značajne posljedice.
3. Osmislite alat koristan u vašem području. Napišite njegov naziv, ulazne parametre,
   očekivani izlaz i situaciju u kojoj bi ga model mogao predložiti.

**Provjerite svoj rad:** Aplikacija asistenta je domaćin, a njezina MCP komponenta
je klijent, a program kalkulatora poslužitelj. Njegov `add` alat
prima `2` i `3` i vraća `5`. Domaćin bi trebao prikazati radnju i zatražiti
potvrdu kada je riječ o nečemu osjetljivom ili važnom; poslužitelj mora
i dalje autorizirati zahtjev. Odgovor vašeg alata može se razlikovati.

---

## Što slijedi

Prijeđite na [reviziju od 2026-07-28](./mcp-2026-07-28.md) kako biste razumjeli
trenutačni model zahtjeva i prepoznali starije primjere. Zatim izradite
[prvi poslužitelj](../03-GettingStarted/01-first-server/README.md).
[Sigurnosna lekcija](../02-Security/README.md) slijedi nakon uvodnog praktičnog
niza.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->