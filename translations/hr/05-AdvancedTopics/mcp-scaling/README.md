# Skaliranje MCP aplikacije bez stanja

Ova lekcija obrađuje [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Izvedivi primjeri koriste Python **3.13.17**, `mcp` **2.3.0**, i
[fiksne ovisnosti modula](../../../../05-AdvancedTopics/requirements.txt).

**Faza 5 · Napredno · Procijenjeno trajanje 60–120 minuta**, bez vremena za postavljanje, preuzimanja
i dodjelu resursa u oblaku. Dovršite [Modul 09](../../09-CaseStudy/README.md)
i pripremite [lokalno testno okruženje](../README.md#run-and-validate).
Skaliranje povećava kapacitet dodavanjem resursa ili kopija usluge (replika).
Na primjer, p95 latencija vrijeme je odziva unutar kojeg je dovršeno 95 %
izmjerenih zahtjeva.
Vrijeme važenja (TTL) interval je tijekom kojeg se predmemorirani rezultat može ponovno upotrijebiti.
Idempotentna se operacija može ponoviti bez izazivanja dodatnog učinka.
Događaji koje šalje poslužitelj (SSE) prenose događaje poslužitelja putem HTTP-a. JSON-RPC je
format poruka koji se koristi za zahtjeve i odgovore.

## Ciljevi učenja

- Skalirajte replike bez oslanjanja na stanje MCP veze.
- Ograničite CPU, I/O, konkurentnost i troškove pružatelja usluge.
- Koristite naznake predmemoriranja bez narušavanja granica autorizacije.
- Osmislite postupanje u slučaju pogrešaka te mjerite propusnost i latenciju repa.

## Počnite od stvarnog protokola

Upotrijebite [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py). Izlaže aritmetički
alat, koristi Streamable HTTP i
veže se samo na loopback, uz provjere Host i Origin.

Iz `05-AdvancedTopics`:

```powershell
python samples\http_server.py
```

Poslužitelj sluša na `http://127.0.0.1:8000` i nastavlja raditi dok ne
pritisnete Ctrl+C. Samo pokrenut proces ne dokazuje skaliranje. Ako je
priključak već zauzet, zaustavite drugu lokalnu uslugu ili u
kopiji primjera odaberite slobodan priključak pa pokušajte ponovno.

Ovo je lokalni primjer s **javno dostupnim podacima**, a ne autentificirana implementacija.
Za zaštićena radna opterećenja počnite od
[primjera OAuth](../mcp-oauth2-demo/README.md) i
[sigurnosnih zahtjeva](../mcp-security/README.md) prije izlaganja usluge.

## Horizontalno i vertikalno skaliranje

Svaki trenutačni zahtjev sadrži verziju protokola i mogućnosti klijenta;
nema rukovanja inicijalizacijom ni `Mcp-Session-Id`. Replike bez stanja
mogu posluživati neovisne zahtjeve. Otkrivanje ne stvara ljepljivu sesiju
i popisi kataloga ne razlikuju se ovisno o vezi.

Stanje aplikacije pohranite u ovlaštenu zajedničku uslugu, a pozivajte se na njega pomoću
ručki koje izričito izdaje poslužitelj. Primjer
[konteksta](../../../../05-AdvancedTopics/samples/advanced_server.py) namjerno pohranjuje svoje kratkotrajne
ručke u jednom procesu: pokazuje vlasništvo i istek valjanosti,
**a ne** distribuiranu pohranu. Premještanje iza uravnoteživača opterećenja bez
zamjene te pohrane učinilo bi ručke nedostupnima na drugim replikama.

Za vertikalno skaliranje ponovno upotrebljavajte veze s pružateljima usluga, učinite I/O osjetljivim na otkazivanje,
izbjegavajte blokiranje petlje događaja i ograničite količinu posla po pozivu. Poslužitelj za pretraživanje
ponovno upotrebljava jedan HTTP klijent; `stream_observations` prihvaća samo 1–10 zapisa.
Za CPU-intenzivne zadatke koristite ograničeni skup radnika umjesto stvaranja neograničenog broja
zadataka.

## Predmemoriranje

Otkrivanje, popisi i čitanja resursa uključuju `ttlMs` i `cacheScope`.
Poštujte TTL od nula i razliku između javnih i privatnih podataka u predmemoriji.
Ključevi predmemorije za zaštićeni sadržaj moraju uključivati kontekst autorizacije i
relevantne parametre; sam zajednički URI nije dovoljan.

Vraćajte alate stabilnim redoslijedom i namjerno poništavajte predmemorirane podatke.
Nikad nemojte predmemorirati istek vremena uzvodne usluge ni neuspjelu autorizaciju kao prazan
uspješan rezultat. Poštujte ažurnost podataka i ograničenja licenciranja pružatelja usluge.

## Pouzdanost i vidljivost rada

Postavite krajnje rokove za cijeli tijek i vremenska ograničenja za svakog pružatelja usluge. Ograničite ponovne pokušaje, dodajte nasumično odstupanje
gdje je prikladno i zahtijevajte idempotentnost aplikacije za ponavljane nuspojave.
Prekinuta veza ne dokazuje da se operacija nije izvršila.
ID-ovi SSE događaja i `Last-Event-ID` ponovna isporuka nisu dio trenutačnog
prijenosa; ponovno pošaljite odgovarajući zahtjev s novim JSON-RPC ID-om.

Mjerite stopu zahtjeva, stopu pogrešaka, dubinu reda čekanja, iskorištenost resursa te latencije p50,/p95/p99
. Držite tokene i privatne podatke alata izvan telemetrije. Razlikujte
neuspjehe pri prihvaćanju zahtjeva, neuspjehe pružatelja usluge i pogreške protokola.

## Testiranje i dokazi

```powershell
python -m pytest tests\test_advanced.py tests\test_search.py -q
```

Ovo su funkcionalne provjere, a ne test kapaciteta. Osmislite test opterećenja
s fiksnim radnim opterećenjem, ograničenjem konkurentnosti, ciljnom latencijom i proračunom pogrešaka.
Pokrenite ga na dvije zaštićene replike i zajedničkoj pohrani konteksta. Lokalne
provjere ne potvrđuju distribuirano opterećenje, automatsko skaliranje ni prebacivanje u slučaju pogreške u oblaku; za to
su potrebni dodijeljeni resursi za implementaciju i mjerenja.

## Provjera i sažetak

Mogu li dvije replike sigurno dijeliti ručke konteksta iz ovog primjera u postojećem obliku? Ne.
Ručke se nalaze u jednom procesu. Implementacija s više replika zahtijeva
ovlaštenu zajedničku pohranu, provjere pri svakoj upotrebi i mjerenje kapaciteta, a ne
pretpostavku da funkcionalni testovi potvrđuju ciljnu propusnost.

## Što slijedi

**Prethodno:** [izravno pozvati model](../mcp-sampling/README.md) ·
**Sljedeće:** [sigurnost](../mcp-security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->