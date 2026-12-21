# Vraćanje multimodalnog sadržaja MCP-a

Ova lekcija cilja na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Koristite Python **3.13.17** i `mcp` **2.3.0**, fiksiran u datoteci
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Faza 5 · Napredno · Procijenjeno trajanje 60–120 minuta**, bez vremena za postavljanje, preuzimanja
i dodjelu resursa u oblaku. Dovršite [Modul 09](../../09-CaseStudy/README.md),
pa pripremite [lokalno testno okruženje](../README.md#run-and-validate).
Multimodalni sadržaj objedinjuje formate kao što su tekst, slike i zvuk.
Vrsta MIME identificira format sadržaja, primjerice `image/png`.
Krivotvorenje zahtjeva na strani poslužitelja (SSRF) uzrokuje da poslužitelj dohvaća neželjeno
mrežno odredište.
Modulacija impulsnim kodom (PCM) predstavlja zvuk kao niz digitalnih uzoraka.

## Ciljevi učenja

- Razlikovati prijenos slike/i zvuka od analize ili generiranja modelom.
- Vratiti više tipiziranih blokova sadržaja iz jednog alata.
- Očuvati vrste MIME te provjeravati veličinu i podrijetlo korisnog tereta.
- Osmisliti pristupačnu tekstualnu alternativu za netekstualni izlaz.

## Pokretanje primjera

Alat `media_preview` u [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)
vraća stvarni `CallToolResult` koji sadrži tekst, PNG kodiran u base64 i
kratku PCM WAV datoteku. SDK serijalizira `mimeType` i obavezno
`resultType: "complete"` polje.

Medij je izričito **sintetički**: slika od jednog piksela i 0,1 sekunda
tišine. To ne znači da je došlo do razumijevanja slike, prepoznavanja govora ili generiranja uživo od strane
pružatelja usluge. Prateći tekst točno opisuje što je vraćeno.

U `05-AdvancedTopics`, pokrenite:

```powershell
python -m pytest tests\test_advanced.py -q
```

Službeni klijent SDK-a poziva alat; test dekodira vraćene slike
i WAV datoteke, provjerava potpis PNG-a i očitava broj audio okvira. Za interaktivno istraživanje
poslužitelja konfigurirajte svoj MCP host da pokrene
`samples\advanced_server.py` u istom Python okruženju.
Očekujte pytestov sažetak prolaznih/i neuspjelih testova; prolazni test potvrđuje korisne terete ovog testnog primjera,
a ne da ih model razumije. Ako se `mcp` ne može uvesti,
aktivirajte okruženje iz postavki [modula](../README.md#run-and-validate).

## Granice analize i generiranja

Blokovi sadržaja MCP-a prenose tipizirane podatke. Pružatelj usluge i dalje mora obavljati analizu
slika, transkripciju ili sintezu. Upotrijebite konfiguriranu implementaciju koja
podržava taj modalitet i njegov dokumentirani API. Nemojte pretpostaviti da bilo koji model za chat ili
Responses podržava generiranje zvuka ili slika.

Lekcija o [izravnom pružatelju usluge](../mcp-sampling/README.md) prikazuje izolaciju vjerodajnica
i umetanje pružatelja usluge pomoću testiranog alata za generiranje teksta. Primijenite
te granice pri dodavanju pružatelja medijskih usluga: testirajte točan oblik zahtjeva,
modela/i mogućnosti implementacije, pretvorbu odgovora i putanju pogreške. Lokalni
primjer ne obuhvaća analizu ni generiranje slika ili zvuka uživo; za to
je potreban konfigurirani pružatelj usluge.

## Sigurnost i upotrebljivost

Dopustite samo vrste MIME s popisa dopuštenih i dekodirajte/te provjeravajte korisne terete prije obrade.
Ograničite veličinu kodiranih podataka, dimenzije dekodiranih slika, trajanje zvuka i troškove pružatelja usluge.
Nemojte učitavati proizvoljne putanje ni slijediti URL-ove medija koje daje model bez
autorizacije i mjera za sprječavanje SSRF-a. Prema potrebi skenirajte nepouzdane kodeke ili ih obrađujte u izolaciji
u svojoj implementaciji.

Ugrađeni tekst i transkribirani govor smatrajte nepouzdanim ulazom. Mogu sadržavati
upute, ali te upute ne nadjačavaju pravila aplikacije.
Ne zapisujte osjetljive medijske podatke u zapisnike i pribavite pristanak prije slanja vanjskom pružatelju usluge.
Vratite smislen tekstualni opis i, gdje je primjenjivo, sačuvajte atribuciju izvora
i vremenske oznake.

## Vježba

Zamijenite sintetičku sliku lokalnim testnim primjerom s popisa dopuštenih. Dodajte ograničenje veličine
i testove za neispravan korisni teret i vrstu MIME. Zatim osmislite
alat za transkripciju koji koristi pružatelja usluge, s izričitim zahtjevima za zadržavanje podataka i odobrenje
te ga nemojte označiti kao provjerenog dok ne testirate API uživo.

## Provjera i sažetak

Znači li primitak bloka sadržaja PNG da je model protumačio sliku? Ne.
MCP prenosi tipizirani sadržaj; analizu obavlja zaseban model ili pružatelj
usluge. Testni primjer sadrži jedan sintetički piksel, tišinu i tekstualni
opis koji ih opisuje.

## Što slijedi

**Prethodno:** [integracija](../mcp-integration/README.md) ·
**Sljedeće:** [izričit kontekst](../mcp-root-contexts/README.md).
Za ponavljanje autorizacije pogledajte [lekciju o OAuthu iz faze 3](../mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->