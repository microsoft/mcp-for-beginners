# Lab 3: Izrada i otklanjanje pogrešaka poslužitelja za vremensku prognozu

Objavite tipizirani alat, resurs i predložak upita za vremensku prognozu pomoću MCP SDK-a **2.3.0**,
zatim pregledajte njihovo ponašanje putem stdio i Streamable HTTP-a.
Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Razina:** Srednja. **Trajanje:** 45–90 minuta, ne uključujući postavljanje, preuzimanja
i dodjelu resursa u oblaku.

## Ciljevi učenja

- Definirati ograničenja ulaznih podataka i strukturirane izlaze alata.
- Razlikovati pogreške izvršavanja alata od pogrešaka protokola JSON-RPC.
- Uz alat izložiti resurs i predložak upita.
- Otklanjati pogreške poslužitelja s aktualnim protokolom bez zastarjelog rukovanja rukovanjem.
- Povezati kompatibilno stolno računalo kao domaćina bez pretpostavke da postoje generirane datoteke Toolkita.

## Preduvjeti

Dovršite [Lab 2](../lab2/README.md). Koristite CPython **3.13.17**, po izboru
debugpy **1.8.22**, i Inspector po izboru **2.18.0** s Node.jsom **26.14.0 LTS**.
Sve naredbe za instalaciju i/pokretanje nalaze se u [README-u uz primjer vremenske prognoze](code/weather_mcp/README.md).

## Pregled poslužitelja

MCP **alat** izvodi operaciju, **resurs** pruža podatke identificirane putem
URI-ja, a **predložak upita** predstavlja predložak poruke za višekratnu upotrebu. Shema opisuje
polja i ograničenja koja klijent može pregledati prije pozivanja alata.

Otvorite [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` je klasa poslužitelja više razine u SDK-u 2.x; zamjenjuje naziv iz verzije 1.x
`FastMCP` naziv. Funkcija `get_weather` prihvaća ograničenu lokaciju koja nije prazna
i vraća model Pydantic `Weather` model. SDK generira ulazne i izlazne sheme te proizvodi
i izlazne sheme te proizvodi `structuredContent`.

Alat vraća determinističke podatke za učenje, a ne nasumičnu prognozu.
Njegovo `source` polje označava da rezultat nije trenutačno stanje vremena. Prazne lokacije ili lokacije koje sadrže samo razmake
uzrokuju pogreške; pogreška se ne vraća kao uspješan niz znakova.

Resurs `weather://guide` dokumentira ovo ograničenje. Predložak upita traži od modela da ga navede. Istražite i pozovite sve tri vrste mogućnosti `weather_report`
pomoću Inspectora; nemojte zamijeniti predložak upita s uputom za automatsko pokretanje
alata.
automatski.

## Pokretanje i povezivanje

Slijedite [upute za postavljanje primjera](code/weather_mcp/README.md#install-and-run).
Ulazna točka podržava `stdio`, `http`, kao i `streamable-http` pseudonim.
HTTP sluša na adresi `http://127.0.0.1:3001/mcp`, uz izričite provjere zaglavlja Host/i Origin,
JSON odgovore i zahtjeve bez stanja.

U alatu Toolkit Agent Builder s aktualnim protokolom dodajte ovu krajnju točku kao prilagođeni poslužitelj MCP-a putem Streamable HTTP-a
i odaberite dostupnu implementaciju modela. Pitajte:
`What does the Seattle weather fixture say, and is it a live forecast?`
Provjerite navodi li se u odgovoru da su podaci sintetički.

Ako nemate odobrenu implementaciju, preskočite Agent Builder i upotrijebite
Inspector ili automatizirane testove u nastavku. Primjer ne sadrži
automatski profil za pokretanje u alatu Agent Builder.

## Otklanjanje pogrešaka i provjera

Upotrijebite [postavljanje Inspectora iz izvornog koda i CLI naredbe](../inspector/README.md).
Otkrijte poslužitelj, izlistajte alate,/resurse/i predloške upita, pozovite `get_weather`, pročitajte
`weather://guide`i dohvatite `weather_report` uz argument lokacije.
Pregledajte strukturirani sadržaj alata i dostupne napomene o predmemoriranju. CLI Inspectora možda neće prikazati
omotnicu poruke na žici `resultType: "complete"`.
Za Seattle očekujte `temperature_c` 21, `condition` `Sunny`, kao i `source`
koja označava rezultat kao ogledni primjer za učenje. Iste vrijednosti nisu
prognoza ni za jedan grad.

Upute za otklanjanje pogrešaka u [primjeru](code/weather_mcp/README.md#debug-and-test)
pokreću debugpy samo na loopback adresi. Postavite točku prekida u `get_weather`, povežite
VS Code i pozovite ga iz klijenta. Pokretanje procesa za otklanjanje pogrešaka nije
dokaz da se vizualni domaćin povezao.

U okruženju za provjeru u korijenu modula pokrenite:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

To su stvarne rute SDK-a, a ne samo pozivi Pythonove funkcije. Testovi obuhvaćaju
aktualne metapodatke i zaglavlja za usmjeravanje, resurse,/predloške upita, nevaljane ulazne podatke,
pogrešku zbog nedostajućeg resursa `-32602`i neovisne HTTP zahtjeve bez
inicijalizacije ili ID-a sesije.

## Provjera i otklanjanje poteškoća

Zašto izložiti i alat i resurs? Alat vraća strukturirano
opažanje za određenu lokaciju; resurs objašnjava kako ga protumačiti. Predložak
upita jest predložak i sam po sebi ne poziva alat. Prazna lokacija predstavlja
pogrešku, a ne prognozu.

Ako je HTTP priključak zauzet ili se Inspector ne može povezati, zaustavite drugi poslužitelj koji sluša
i provjerite URL i prijenos u odjeljku
[za otklanjanje poteškoća u primjeru](code/weather_mcp/README.md#troubleshooting).

Istražili ste sve tri vrste mogućnosti i njihova ograničenja. Vratite se na
[prethodnu lekciju: Lab 2](../lab2/README.md), ili prijeđite na
[Lab 4: Automatizacija razvojnog tijeka rada](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->