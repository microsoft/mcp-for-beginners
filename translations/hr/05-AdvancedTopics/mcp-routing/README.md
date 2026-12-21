# Usmjeravanje zahtjeva za MCP alate

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Upotrijebite Python **3.13.17** i `mcp` **2.3.0** iz modula
[requirements](../../../../05-AdvancedTopics/requirements.txt).

**Faza 5 · Napredno · Procijenjeno trajanje 60–120 minuta**, ne uključujući postavljanje, preuzimanja,
i pripremu resursa u oblaku. Dovršite [Modul 09](../../09-CaseStudy/README.md)
i pripremite [lokalno testno okruženje](../README.md#run-and-validate).
Usmjeravanje odabire odredište koje obrađuje zahtjev.
Povratni pritisak usporava ili odbija novi rad kad usluga dosegne svoj kapacitet.
Idempotentna se operacija može ponoviti bez dodatnog učinka.

## Ciljevi učenja

- Implementirati usmjeravanje na temelju sadržaja prema poznatim uslugama.
- Razlikovati usmjeravanje na razini aplikacije od usmjeravanja prema nazivu HTTP metode/naziva.
- Planirati uravnoteživanje opterećenja uz rokove, provjere ispravnosti i povratni pritisak.
- Primijeniti autorizaciju prije odabira pozadinske usluge.

## Pokretanje primjera

Napredni [poslužitelj](../../../../05-AdvancedTopics/samples/advanced_server.py) izlaže
`route_query` alat putem službenog MCP SDK-a. Njegova enumeracija tema odabire
jednu od dvije poznate pozadinske usluge, `weather` ili `security`, a vraća i tekst i
identifikator izvora. Nepodržana odredišta ne prolaze provjeru valjanosti sheme.

U direktoriju `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Klijent ispisuje otkrivanje protokola i ogledne dokumente; ne
poziva `route_query`. Test poziva taj alat s `security` i provjerava je li
rezultatov `source` jednak `security`; provjerava i je li proizvoljni URL
odbijen. Očekujte pytestov sažetak uspješnih/i neuspješnih testova. Ako se `mcp` ne može uvesti,
aktivirajte okruženje u okviru [postavljanja modula](../README.md#run-and-validate).

Most [Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
prikazuje model koji odabire ovaj alat, uz izričitu listu dopuštenih alata i odobrenje
prije nego što domaćin izvrši poziv. Model ne može navesti proizvoljni URL
odredišta niti promijeniti koji su alati dopušteni.

## Slojevi usmjeravanja

| Sloj | Odgovornost |
| --- | --- |
| MCP HTTP transport | Uskladiti `Mcp-Method`/`Mcp-Name` s operacijom |
| Pravila aplikacije | Provjeriti identitet, dopuštenja, ulaze i odredišta |
| Usmjerivač sadržaja | Odabrati dopuštenu pozadinsku uslugu za traženu temu |
| Uravnoteživač opterećenja | Odabrati ispravnu repliku unutar autorizirane pozadinske usluge |
| Klijent pružatelja usluge | Ograničiti zahtjeve; koristiti vjerodajnice specifične za uslugu |

Zaglavlja za usmjeravanje nisu tvrdnje o identitetu. Nemojte koristiti zaglavlja koja je generirao model
za zaobilaženje pravila. Tema ili naziv dokumenta odabire kontekst, a ne ovlasti.

## Sigurno skaliranje odlučivanja

Upotrijebite izričita pravila usmjeravanja prije uvođenja klasifikatora temeljenog na modelu.
Izmjerite pogreške klasifikatora, kašnjenje i troškove na temelju označenih upita. Ako
klasifikator ne može pouzdano odabrati, vratite izričitu poruku o nepodržanom zahtjevu
ili zatražite pojašnjenje putem
[zahtjeva s više obilazaka (MRTR)](../mcp-protocol-features/README.md). U slučaju
MRTR-a poslužitelj traži unos, a klijent ponavlja zahtjev s odgovorom.
Nemojte tiho slati osjetljive podatke drugom pružatelju usluge.

Za uravnoteživanje opterećenja unutar autorizirane pozadinske usluge koristite izmjerenu dubinu reda čekanja, kašnjenje i stanje ispravnosti.
Ograničite istodobnost i ponovne pokušaje; poziv alata s vanjskim
nuspojavama mora biti idempotentan prije prebacivanja na drugu uslugu. Prekidači strujnog kruga moraju prijaviti
nedostupnu uslugu, a ne vraćati izmišljene rezultate.

MCP više ne osigurava protokolnu sesiju za održavanje afiniteta. Pohranite potrebno
stanje između poziva u autoriziranoj zajedničkoj pozadinskoj usluzi i proslijedite
[identifikator koji je izdao poslužitelj](../mcp-root-contexts/README.md). Otkrivanje i katalozi
alata ne smiju se razlikovati ovisno o vezi.

## Vježba

Dodajte treću temu na popis dopuštenih, a zatim testirajte njezino usmjeravanje i odbijanje
proizvoljnog URL-a. Osmislite pozadinsku uslugu s dvije replike i odredite njezin rok,
ograničenje istodobnosti, pravila provjere ispravnosti i ponovnih pokušaja. Lokalni primjer ne
mjeri opterećenje niti testira distribuirano prebacivanje na drugu uslugu; testirajte to u svojoj
implementaciji prije nego što se na to oslonite.

## Provjera i sažetak

Može li model u ovom primjeru odabrati proizvoljni URL pozadinske usluge? Ne. Alat
prihvaća samo teme `weather` i `security` . Usmjeravanje odabire
odredište nakon provjere pravila; sam odabir usmjeravanja nije autorizacija.

## Što slijedi

**Prethodno:** [izričiti kontekst](../mcp-root-contexts/README.md) ·
**Sljedeće:** [izravno pozvati model](../mcp-sampling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->