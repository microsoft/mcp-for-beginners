# Povežite model s MCP alatima

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Povežite model s lokalnim MCP kalkulatorom putem Python klijenta.

## Što ćete naučiti

Dopustiti modelu da odabere alat i vrati njegov rezultat za konačni odgovor.

## Preduvjeti

Upotrijebite CPython **3.13.17**, **mcp==2.3.0**, i **openai==3.44.0**.
Potreban vam je pružatelj kompatibilan s OpenAI-jem i konfigurirani model.
Pogledajte [primjer Python klijenta](../../../02-client/solution/python/README.md)
za otkrivanje i stdio (standardni ulaz i izlaz).

## Postavljanje i pokretanje

Iz ovog direktorija:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Na macOS-u ili Linuxu upotrijebite `source .venv/bin/activate` i
`[ -e .env ] || cp .env.example .env`. Korak kopiranja čuva postojeću
`.env` datoteku.
Ispunite `OPENAI_BASE_URL`, `OPENAI_API_KEY`, i `OPENAI_MODEL` u `.env`.
Upotrijebite krajnju točku kompatibilnu s OpenAI-jem, primjerice onu resursa Azure OpenAI
`https://<resource>.openai.azure.com/openai/v1/`, kao i naziv implementiranog modela.
Nikada nemojte predavati u sustav za kontrolu verzija `.env` niti slati vjerodajnicu pružatelja MCP poslužitelju.
Čuvajte datoteku kao privatnu; zahtjevi pružatelju mogu uzrokovati troškove.
Pružatelj prima upit, opise alata i rezultate alata. Koristite
nepovjerljive primjere i proučite pravila pružatelja o postupanju s podacima.

```powershell
python client.py
```

Provjerite predloženi naziv alata i argumente, a zatim unesite `y` kako biste odobrili
poziv. Odbijanje ili neinteraktivni unos sigurno prekida postupak bez pozivanja
alata. Klijent ispisuje konačni odgovor modela u `Add 2 to 20`. Točan
aritmetički rezultat je `22`, ali formulacija i ponašanje modela mogu se razlikovati.

Klijent pokreće `server.py` putem stdio sučelja i izričito otkriva suvremeni
poslužitelj, oglašava modelu sheme svojih alata, traži odobrenje prije izvršavanja odabranog MCP
alata i vraća rezultat alata pružatelju radi konačnog odgovora.
Nepoznati nazivi alata i neispravni JSON argumenti uzrokuju izričitu pogrešku.

## Rješavanje problema

Ako nedostaje obavezna `OPENAI_` varijabla, provjerite nalazi li se `.env` u ovom
direktoriju i sadrži li krajnju točku, API ključ i naziv implementiranog modela. Ako
pružatelj odbije zahtjev, provjerite te vrijednosti i dostupnost implementacije
bez dijeljenja ključa.

## Što ste naučili i provjerili

Model odabire alat, a MCP klijent ga izvršava. Shema alata opisuje
njegove ulazne parametre. Ako se izvorni poziv alata asistenta i njegov
`tool_call_id` (identifikator koji povezuje rezultat s pozivom) u razgovoru s pružateljem
sačuvaju, model može upotrijebiti rezultat umjesto da ga nagađa.

Pokrenite [zajedničke testove za Python](../../../tests/python/README.md) iz
korijena repozitorija. Izvanmrežni lažni pružatelj šalje zahtjeve `add(2, 20)` putem
stvarnog klijenta SDK-a i provjerava vraća li se `22` pružatelju.
Za izvršavanje uživo u oblaku potrebni su vjerodajnice pružatelja i implementirani model.

Obrazac izvornog koda: [službeni klijent SDK-a](https://py.sdk.modelcontextprotocol.io/client/).

## Provjerite svoje razumijevanje

Tko izvršava alat koji model odabere? MCP klijent poziva MCP poslužitelj,
a zatim vraća rezultat modelu.

## Sažetak

Klijent izvršava alat koji je odabrao model i vraća njegov rezultat modelu.

## Što slijedi

Nastavite s [upotrebom poslužitelja u VS Codeu](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->