# Studija slučaja: Objavljivanje na društvenim mrežama iz agenta s udaljenim MCP serverom

> **Odricanje od odgovornosti:** Nekoliko usluga i open-source projekata može objavljivati na društvenim mrežama, a tim bi također mogao izravno integrirati API svake mreže. Scenarij u nastavku pruži jedan primijenjeni primjer kako se može dizajnirati i koristiti **udaljeni MCP server sposoban za pisanje**. Publora je komercijalna usluga s besplatnim slojem; obrasci opisani ovdje primjenjuju se na bilo koji MCP server koji izvodi nepovratne radnje u ime korisnika.

## Pregled

Ova je lekcija usmjerena na [MCP specifikaciju 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Razina:** Srednja razina. **Vrijeme:** 20–40 minuta, ne računajući postavljanje računa.
Ispunite [dokumentacijski slučaj](./docs-mcp/README.md) i pregledajte
[sigurnost](../02-Security/README.md). Ovo je vježba na papiru; ne
zahtijeva račun za Publoru ni pristup društvenoj mreži.

Alat *s mogućnošću zapisivanja* mijenja podatke ili izvršava vanjsku radnju. Nacrt je
različit od obvezne kontrolne točke za odobrenje. *Idempotentnost* znači da ponavljanje
istog zahtjeva ima željeni učinak samo jednom prema dokumentiranom ugovoru.
OAuth je način na koji korisnik aplikaciji može dodijeliti ograničen pristup bez
dijeljenja lozinke. PKCE (Proof Key for Code Exchange) pomaže zaštititi OAuth
autorizacijski kod od presretanja.

## Ciljevi učenja

- Razlikujte nacrt od granice odobrenja koju nameće poslužitelj.
- Prepoznajte sigurno ponašanje kada je ishod zahtjeva za objavljivanje neizvjestan.

Mogućnosti proizvoda u nastavku pripisuju se
[README-u dobavljača na reviziji baa17aa7](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
Izvorna snimka i hostana usluga razlikuju se. Protokol hostane usluge, objavljivanje,
ponašanje pri ponovnim pokušajima i testiranju ovdje nisu provjereni; nijedna
verzija ovdje nije potvrđena kao implementacija MCP-a od 2026-07-28.

Agent može sastaviti objavu za nekoliko mreža, od kojih svaka ima vlastiti API i
pravila za medije. Alat za objavljivanje može izvršiti sljedeći korak, ali pogrešan poziv
može učiniti sadržaj javnim. Ovaj se slučaj usredotočuje na zaštitne mjere za tu radnju objavljivanja.

## Scenarij

Mali tim za odnose s developerima izrađuje postove u agentu (Claude, VS Code, Cursor — klijent nije bitan). Žele da agent:

- vidi koje su društvene račune tim povezao,
- izrađuje post i čuva ga kao nacrt za ljudsku odobrenje,
- prilaže sliku,
- zakazuje objavu na nekoliko mreža u odabrano vrijeme,
- i kasnije izvještava o učinku.

Ključno, žele da agent *ne može* slučajno objaviti dok još eksperimentiraju.

## Alati koji se koriste

- [Publora MCP Server](https://github.com/publora/mcp-server) — dobavljač
  dokumentira hostanu uslugu Streamable HTTP s alatima za objavljivanje, zakazivanje,
  medije i račune. Njegov trenutačni README navodi da je analitika LinkedIna
  dostupna putem njegova REST API-ja, **a ne** putem hostanog MCP-a. Unosi u registre i
  nazivi alata nisu dokaz usklađenosti s protokolom ni sigurnosti autorizacije.

## Konceptualni tijek rada

Slijed u nastavku opisuje namjeravani tijek rada, a ne provjereno izvršavanje u hostiranom
okruženju. Provjerite trenutačne sheme alata i dopuštenja prije nego što se oslonite na
bilo koju operaciju. Za ovu lekciju nemojte povezivati račun ni objavljivati objavu.

1. **Povežite poslužitelj.** Dobavljač dokumentira prijavu putem preglednika za podržane
   OAuth klijente i API ključeve za druga okruženja. Izvršavanje bez sučelja ne
   znači samo po sebi da OAuth nije podržan. Provjerite mogućnosti klijenta i
   stvarne mogućnosti poslužitelja; vjerodajnice nemojte uključivati u konfiguraciju koja se pohranjuje u repozitorij.
2. **Popis veza.** Agent poziva `list_connections` i prima povezane račune s njihovim identifikatorima.
3. **Izradite skicu.** Agent poziva `create_post` *bez* zakazanog vremena. Objava se sprema kao skica — ništa se ne objavljuje.
4. **Dodajte medije.** Javni URL-ovi slika prosljeđuju se u istom pozivu; poslužitelj ih preuzima i provjerava.
5. **Zakažite.** Nakon što osoba odobri, `update_post` postavlja status na „zakazano” s vremenom u formatu ISO 8601.
6. **Mjerenje.** Otkrijte dostupne alate za statistiku za svoju mrežu.
   Dobavljač dokumentira `post_stats` za podržane račune na Mastodonu i Blueskyju;
   za analitiku LinkedIna koristite njegovu dokumentaciju REST API-ja umjesto da pretpostavljate
   da stariji `linkedin_post_stats` alat MCP još postoji na hostanoj usluzi.

## Primjer upita

```text
Which social accounts do I have connected?
Draft a post announcing our new changelog page, attach the screenshot at
https://example.com/changelog.png, and keep it as a draft — do not publish it.
Once I approve, schedule it to LinkedIn and Bluesky for tomorrow at 09:00 UTC.
```

## Dijagram toka Mermaid

```mermaid
flowchart TD
    A[User prompt in an MCP client] --> B[Client authenticates with the server]
    B --> C[list_connections]
    C --> D{Target networks connected?}
    D -- No --> E[Agent reports which ones are missing]
    D -- Yes --> F[create_post without scheduledTime -> draft]
    F --> G[Human reviews the draft]
    G -- Approved --> H[update_post: status=scheduled]
    G -- Rejected --> I[Stop without scheduling]
    H --> J[Server publishes at the scheduled time]
    J --> K[Use supported statistics tool or documented REST API]
```

## Tehnička implementacija

Pouke u nastavku zahtjevi su dizajna koje treba procijeniti u integraciji koja omogućuje zapisivanje
a ne tvrdnje da je provjereno ponašanje dobavljača koje nije izvršeno.

### Otvoreno otkrivanje, autentificirano izvršenje

Implementacija može sheme alata učiniti javnima, a za izvršavanje zahtijevati autorizaciju
ili može zaštititi oboje. Nemojte pretpostaviti da Publora dopušta
anonimno `tools/list`: objavljena snimka izvornog koda provjerava API ključ prije obrade
MCP zahtjeva
([izvor](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

Za implementaciju aktualnog protokola koristite metapodatke za svaki zahtjev i
`server/discover`, a ne `initialize` rukovanje. Za operacije zaštićene OAuthom,
slijedite zahtjeve trenutačne specifikacije u pogledu `401` izazova, metapodataka zaštićenog resursa,
i otkrivanja poslužitelja za autorizaciju. Otvoreno otkrivanje stvar je odabira pri implementaciji
, a ne dopuštenje za pozivanje alata.

### Registracija: dinamička registracija klijenata i što je zamjenjuje

Dobavljač dokumentira prijavu putem OAutha u pregledniku, ali ovdje nisu provjereni metapodaci na poslužitelju, PKCE,
ponašanje tokena za osvježavanje i mehanizmi registracije.
Pregledajte stvarne metapodatke zaštićenog resursa i povezani autorizacijski
poslužitelj prije odabira tijeka registracije.

Dinamička registracija klijenta (DCR) omogućuje klijentu registraciju kod autorizacijskog
poslužitelja. U MCP 2026-07-28 smatrajte to zastarjelim ponašanjem radi kompatibilnosti.
Preporučena alternativa je dokument metapodataka ID-ja klijenta (CIMD): klijent
smješta svoje metapodatke na HTTPS URL koji se upotrebljava kao njegov `client_id`. Unaprijedna registracija je
također podržana. Klijenti provjeravaju izdavatelja odgovora na autorizaciju, upotrebljavaju PKCE,
i traže tokene za namijenjeni resurs. Provjerite stvarni poslužitelj prije
nego što pretpostavite da podržava CIMD.

### Bilješke alata nisu dekoracija

Za svoju implementaciju alatima dajte korisne nazive i odgovarajuće savjete:
`readOnlyHint`, `destructiveHint`, `idempotentHint`, i `openWorldHint`.

Klijenti mogu koristiti ove naznake pri prikazivanju opcija potvrde. One su
nepouzdane naznake, a ne mehanizmi za provođenje autorizacije ili odobrenja; poslužitelj mora provoditi
vlastita pravila. Provjerite trenutačne zahtjeve za pregled u direktoriju svakog konektora
umjesto da pretpostavljate da postoji univerzalno pravilo.

### Neka identifikatori budu neizmišljivi

Kopirajte identifikatore platforme iz `list_connections` umjesto da ih nagađate.
Na poslužitelju provjerite valjanost tih identifikatora i njihovo vlasništvo prije nego što nešto promijenite
ili objavite objavu. Ovdje nije provjereno kako dobavljač postupa pri odbijanju.

Odbacite nepoznate ili neovlaštene identifikatore umjesto da postupate na temelju nagađane vrijednosti.

### Neuspjeh prije objave s porukom koju je moguće primijeniti

Neke mreže zahtijevaju medijski sadržaj. Provjerite zahtjeve specifične za platformu prije
zakazivanja i vratite pogrešku koja navodi zahtjev koji nedostaje.

Primjerice, „Instagram zahtijeva medijski sadržaj — priložite sliku ili videozapis” konkretnija je
od generičke `400` pogreške.

### Neka ponovne pokušaje budu sigurni

Nemojte pretpostaviti da `create_post` ili `update_post` prihvaća ili provodi
ključ idempotentnosti: njihovo ponašanje u hostiranom okruženju nije provjereno. Utvrdite aktualne
sheme i pročitajte ugovor pružatelja o ponovnim pokušajima. Ako istek vremena ostavi ishod objave
neizvjesnim, prije ponovnog pokušaja provjerite postojeću objavu umjesto da stvarate
još jednu.

Za poslužitelj kojim upravljate, prihvatite ključ idempotentnosti, povežite ga s pozivateljem i
zahtjevom, odbijte proturječnu ponovnu upotrebu i reproducirajte zabilježeni ishod za identična
ponavljanja. Testirajte duplicirane i istodobne zahtjeve pomoću ubrizganog pružatelja usluge objavljivanja
prije nego što se oslonite na to jamstvo.

### Omogućite način testiranja koji ne objavljuje ništa

Koristite izolirano okruženje koje je dokumentirao pružatelj ili ubrizganog izdavača prilikom testiranja upisa na
putanjama. Izmišljeni ciljni niz nije sigurnosna granica; nemojte pretpostaviti da
sprječava objavu.

Za poslužitelj kojim upravljate, odvojite testne vjerodajnice i odredišta od
produkcije, testirajte odobravanje i obradu dupliciranih zahtjeva te potvrdite da
izdavač nije primio nijedan zahtjev za stvarni račun. Nemojte provoditi probne mutacije samo
kako biste otkrili postoji li nedokumentirana operacija bez učinka.

## Vježbajte i provjerite

Na temelju gornjeg scenarija sastavite prijedlog u tri koraka: prikažite nacrt i
odredište čovjeku, zabilježite odobrenje, a zatim zakažite odobreni sadržaj.
Pretpostavimo sada da poziv za zakazivanje istekne. Nemojte naslijepo poslati drugi zahtjev za zapisivanje:
najprije pregledajte postojeću objavu i pravila pružatelja usluge za ponovne pokušaje. Sam upit
ne može sam osigurati odobrenje; sloj pravila ili zasebne vjerodajnice moraju
ga osigurati.

Ako zahtjev za otkrivanje koji dopušta samo čitanje ne uspije, provjerite autentifikaciju pružatelja usluge i
dokumentaciju protokola. Nemojte ispitivati dopuštenja objavljivanjem na stvarnom
računu. Ako nije dokumentirano testno okruženje, ovu vježbu zadržite na papiru.

## Sažetak

- Korak objavljivanja premješten je iz preglednika u isti razgovor u kojem se piše sadržaj, a navika da se najprije izradi nacrt omogućuje da čovjek ostane uključen. Budite precizni u tome što to znači: nacrt je konvencija, a ne granica. Ista vjerodajnica može zakazati objavu ili objaviti sadržaj, pa svatko kome je potrebna stvarna kontrolna točka za odobrenje mora je provesti izvan sučelja alata — zasebnim vjerodajnicama ili pravilima postavljenima ispred poslužitelja.
- Razlike među mrežama — zahtjevi za medije, nizanje objava, kontrole odgovora — rješavaju se jednom na poslužitelju, umjesto u svakom agentu koji se s njim povezuje.
- Dobavljač dokumentira integracije s više klijenata. Treba provjeriti podržava li određena
  integracija otkrivanje za trenutačni protokol ili CIMD
  neovisno; nijedno od toga ovdje nije provjereno.

## Reference

- [MCP poslužitelj Publora (izvor)](https://github.com/publora/mcp-server)
- [Dokumentacija za Publora API i MCP](https://docs.publora.com)
- [Unos u MCP registar: `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [MCP specifikacija — autorizacija](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP specifikacija — alati i anotacije](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## Što slijedi

- Prethodna neobavezna studija slučaja: [Upravljanje API-jima](./apimsample.md)
- Natrag na: [Pregled studija slučaja](./README.md)
- Nakon studija slučaja: [Napredne teme](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->