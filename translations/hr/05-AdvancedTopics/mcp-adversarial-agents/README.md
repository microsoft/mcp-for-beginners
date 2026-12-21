# Adversarijalno zaključivanje više agenata uz MCP

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Upotrijebite Python **3.13.17**, `mcp` **2.3.0**, i `openai` **3.44.0**, fiksirane u
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Faza 5 · Napredno · Procijenjeno trajanje: 60–120 minuta**, bez vremena za postavljanje, preuzimanja
i konfiguraciju oblaka. Dovršite [Modul 09](../../09-CaseStudy/README.md)
i pripremite [lokalno testno okruženje](../README.md#run-and-validate).
Ovdje „adversarijalno” znači da agenti namjerno razmatraju suprotstavljene argumente;
to im ne daje dopuštenje za zaobilaženje zaštitnih mjera alata.
Osnovna metoda pristupa usporedni je pristup, primjerice odgovaranje na ista pitanja
s pomoću jednog agenta, s kojim uspoređujete raspravu.

## Ciljevi učenja

- Dodijelite neovisnim agentima suprotstavljene uloge u zaključivanju na temelju zajedničkih MCP dokaza.
- Sačuvajte podrijetlo podataka, a pritom razgovor svakog agenta držite odvojenim.
- Dodajte ograničeni korak suca koji izvješćuje o nesigurnosti.
- Razlikujte slaganje u raspravi od točnosti i središnje provodite pravila za alate.

## Istražite primjer

Funkcija [debate](../../../../05-AdvancedTopics/samples/debate.py) upotrebljava aktualni SDK pružatelja i
službeni MCP `Client`. Dohvaća iste dokaze samo za čitanje putem
`route_query`, a zatim ih šalje u dva neovisna poziva Responses:

| Uloga | Uputa |
| --- | --- |
| Za | Zagovarajte tvrdnju, navodeći izvor i nesigurnost |
| Protiv | Osporavajte tvrdnju koristeći iste dokaze |
| Sudac | Usporedite oba argumenta s dokazima; slaganje nije dokaz |

`asyncio.TaskGroup` ograničava dva paralelna zadatka argumentiranja i otkazuje
sestrinski zadatak ako jedan ne uspije. Treći, zaseban poziv pružatelju procjenjuje rezultate.
Svaki argument ima ograničenje izlaza od 400 tokena; sudac ima ograničenje od 500 tokena.
Nema rekurzivnog pokretanja agenata ni neograničene petlje rasprave.

Dokazi potječu iz izričitog sintetičkog testnog skupa u datoteci
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Ne prikazuje se kao
aktualno vrijeme ni kao zamjena u slučaju neuspjeha pružatelja. Za vježbu s aktualnim istraživanjem
namjerno ga zamijenite
[testiranim poslužiteljem za pretraživanje](../web-search-mcp/README.md), uz zadržavanje URL-ova i datuma.

## Pokretanje i testiranje

Iz `05-AdvancedTopics`:

```powershell
python -m pytest tests\test_providers.py -q
```

Test poziva `debate` sa stvarnim modernim MCP klijentom i lažiranim
pružateljem. Provjerava zajedničke dokaze, suprotstavljene uloge, zasebne pozive,
ulazne podatke suca, ograničenja izlaza i obradu pogrešaka. Most
[Foundry](../mcp-foundry-agent-integration/README.md) omogućuje obrazac za
implementaciju i vjerodajnice za aplikaciju domaćina uživo.

Da biste iz tog domaćina pokrenuli raspravu, proslijedite konfigurirani klijent pružatelja,
`Client(..., mode="2026-07-28")`, naziv implementacije i ograničenu tvrdnju.
Vjerodajnice pružatelja držite izvan upita i argumenata alata.
Lokalni testovi ne obuhvaćaju rasprave modela uživo niti dokazuju poboljšanje
kvalitete ili ponašanje naplate u oblaku. Za njihovu procjenu potrebne su vjerodajnice
i skup podataka za evaluaciju.

## Ograničenja i sigurnost

Dva agenta mogu dijeliti istu pogrešnu pretpostavku. Sudac može dati prednost tečnom tekstu
u odnosu na dokaze. Procijenite ovaj pristup prema osnovnoj metodi s jednim agentom koristeći
pitanja s poznatim odgovorima, provjere citata i ljudski pregled. Mjerite dodatno
kašnjenje i trošak, kao i stopu pogrešaka.

Pristup alatima i dalje je odluka o pravilima poslužitelja/domaćina. Suprotstavljene uloge ne daju
dopuštenje za izvršavanje koda, pregledavanje privatnih resursa ni zaobilaženje odobrenja.
Ovaj primjer namjerno ne izlaže proizvoljan alat za izvršavanje koda.
Dohvaćeni tekst ostaje nepouzdanim podatkom, čak i kad ga oba agenta citiraju.

MCP nema protokolarnu sesiju koja implicitno dijeli povijest agenata. Ova
funkcija šalje izričit paket dokaza u zasebne pozive pružatelju.
Ako pohranjujete artefakte rasprave, povežite identifikatore s autentificiranim subjektom,
ograničite razdoblje čuvanja i ponovno autorizirajte čitanja.

## Vježba

Izradite mali skup za evaluaciju koji sadrži dvosmislene i netočne tvrdnje. Usporedite rezultate
jednog agenta, rasprave i ljudskog pregleda. Dodajte slučaj neuspjeha pružatelja
i potvrdite da aplikacija prijavljuje neuspjeh umjesto da izmišlja
argument ili proglašava konsenzus.

## Provjera i sažetak

Ako se oba agenta slažu, je li tvrdnja dokazana? Nije. Mogu dijeliti pogrešnu pretpostavku
ili obmanjujuće dokaze. Neovisno provjerite izvore i usporedite raspravu
s osnovnom metodom; domaćin i dalje provodi ista dopuštenja za alate.

## Što slijedi

**Prethodno:** [značajke protokola](../mcp-protocol-features/README.md) ·
**Sljedeće:** vratite se na [kazalo naprednih tema](../README.md) kako biste odabrali drugu temu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->