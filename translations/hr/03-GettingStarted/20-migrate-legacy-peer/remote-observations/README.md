# Promatrajte hostanu krajnju točku bez pretpostavke o njezinoj reviziji

Ova lekcija cilja [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lokalni migracijski laboratorij potvrđuje srpanjsko ponašanje tečaja. Hostana usluga zasebno je
opažanje, a ne jamstvo. Ovi datirani zapisi pokazuju javnu
[MCP krajnju točku Microsoft Learn](https://github.com/MicrosoftDocs/mcp) koja odgovara
klijentu SDK-a. Nije pozvan nijedan alat, nisu unesene vjerodajnice i nije korišten nijedan plaćeni
resurs.

## Zapažanja od 5. prosinca 2026.

Klijent: Python 3.13.14, `mcp==2.3.0`, Windows. Krajnja točka:
`https://learn.microsoft.com/api/mcp`.

| Početak UTC-a | Način rada i dokazi | Rezultat | Što dokazuje |
| --- | --- | --- | --- |
| 01:47:55.487194 | [Suvremeni obvezni](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json), jedan `server/discover` zahtjev sa srpanjskim `_meta` | HTTP 200 koji sadrži JSON-RPC `-32601`: `Method 'server/discover' is not available.` Klijent završava s kodom 1 i ne šalje nikakav `initialize`. | Ova provjera nije potvrdila podršku za srpanj. Sam HTTP uspjeh ne znači uspjeh RPC-a. Sama pogreška ne otkriva stariju reviziju. |
| 01:47:56.823829 | [Izričito naslijeđeni](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json), zasebna veza s `initialize`, `notifications/initialized`, i `tools/list` | Rukovanje je zatražilo 2025-11-25, a poslužitelj je odabrao **2025-06-18**. Jedina stranica kataloga navela je `microsoft_docs_search`, `microsoft_code_sample_search`, i `microsoft_docs_fetch`, bez sljedećeg pokazivača. | Zabilježena veza koristila je 2025-06-18. Navođenje alata ne dokazuje njihovo izvršavanje, srpanjsko ponašanje, isporuku pretplata ni podršku za proširenja. |

Neuspjeh suvremenog načina rada očekivan je slučaj nepodržane funkcionalnosti u ovom datiranom opažanju,
a ne dopuštenje za tiho vraćanje na stariju verziju. Druga naredba u nastavku zaseban je,
izričit odabir kompatibilnosti. HTTP 401 ili 403 označava neuspjeh autorizacije,
a ne dokaz starijeg protokola; promatrač umjesto bilježenja uspješnog opažanja
naslijeđenog protokola izbacuje iznimku.

To su dekodirani okviri JSON-RPC-a i opažanja HTTP statusa, a ne snimka
paketa. `event` zapisi su bilješke snimača. Naslijeđeni SDK također je pokušao obaviti poslove
održavanja transporta; dva zapisa HTTP statusa 405 nemaju RPC metodu i
ne otkrivaju reviziju protokola. U nijednom zapisu nisu zabilježene HTTP vjerodajnice,
kolačići ni identifikatori sesije.
Upute poslužitelja i opisi alata u zapisu nepouzdani su podaci,
a ne upute čitatelju ni dopuštenje za pozivanje alata.

## Namjerno ponovite postupak

Uobičajeni laboratorij i CI ostaju izvanmrežni. Nakon
[postavljanja Pythona](../solution/python/README.md#prerequisites-and-setup), pokrenite iz
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

Za gornje opažanje očekujte izlazni kod **1**, `Wire evidence: unproven`,
i pogrešku otkrivanja. Nemojte automatski ponovno pokušati u naslijeđenom načinu rada. Da biste namjerno zabilježili zasebno
naslijeđeno opažanje:

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

Očekujte izlazni kod **0** i
`Wire evidence: legacy (initialize negotiated 2025-06-18)` za zabilježenu
verziju usluge. Budući se odgovori mogu razlikovati. Obje naredbe imaju ukupno vremensko ograničenje od 45 sekundi i spremaju vremenske oznake UTC-a, verzije klijenta i okvire. Promatrač
ima fiksnu javnu krajnju točku, nema mogućnost unosa vjerodajnica i nema
putanju. `tools/call` Bez
nje `--live`neće se povezati niti zabilježiti opažanje; ne uspijeva prije povezivanja ili zapisivanja opažanja.

Pri ponovnoj provjeri sačuvajte novu datiranu datoteku; nemojte prebrisati povijesne zapise da bi test prošao.
Razvrstajte promijenjeni rezultat na temelju dokaza iz komunikacije.

## Provjerite izvanmrežno

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` upotrebljava loopback čvorove za provjeru odbijanja, izričitog navođenja naslijeđenih
alata, neuspjeha autorizacije i izričitog uključivanja uživo. Čita i spremljene
zapise te dokazuje da **nijedan** ne zadovoljava `require_modern`. Te se provjere izvode
u oglednom CI-ju bez slanja zahtjeva Microsoft Learnu. One štite tumačenje
datiranih dokaza, a ne trajnu dostupnost usluge uživo.

## Ograničenja

- Dva hostana primjera Foundry Toolboxa i dalje su **NEPROVJERENA**: nijedna projektna
  krajnja točka ni stvarna vjerodajnica nisu korištene. Pogledajte [lekciju 3.16](../../16-foundry-toolbox/README.md)
  i [naprednu lekciju o Foundryju](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- Ovo je klijent Python koji komunicira s jednim javnim udaljenim poslužiteljem, a ne Inspector,
  VS Code, preglednik, autentificirani tenant ili certifikacija među hostovima.
- Oglašavanje `listChanged` nije dokaz da je obavijest isporučena.
  Zadaci, Apps, autorizacija i izvršavanje alata nisu iskušani na udaljenom poslužitelju.
- Zapis opažanja od [3. prosinca](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  čuva se kao povijesni zapis; ova opažanja dodaju dokaze koje je moguće reproducirati, a da se pritom ne mijenja
  srpanjski cilj tečaja.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->