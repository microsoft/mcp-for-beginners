# Studija slučaja: Dohvaćanje dokumentacije i planovi učenja uz MCP

Donesite dokumentaciju u svoj terminal ili uređivač pomoću alata MCP. Ova
lekcija za pretraživanje dokumentacije koristi službeni Python SDK, a zatim ponovno upotrebljava tu
mogućnost pretraživanja za izradu tjednog plana učenja.

Ova je lekcija namijenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Razina:** Srednja. **Trajanje:** 45–90 minuta, bez instalacije i
preuzimanja. Započnite s vježbom klijenta iz [modula 3](../../03-GettingStarted/02-client/README.md)
i [modula 8](../../08-BestPractices/README.md). Potreban vam je Python 3.10 ili noviji
i terminal; za instalaciju je potreban pristup internetu. Zadana lokalna vježba
ne zahtijeva račun ni trajnu mrežnu vezu.

Klijent je program koji zatražuje alat; poslužitelj pruža alat.
*stdio* znači da programi razmjenjuju poruke putem standardnog ulaza i izlaza.
U vodiču se za lokalni poslužitelj i neobavezni udaljeni primjer koristi Streamable HTTP. Bez
ili uz `--server` (ili s `--server demo`), Pythonov klijent
pokreće lokalni poslužitelj i umjesto toga koristi stdio.

## Ciljevi učenja

- Povezati klijenta s MCP poslužiteljem putem stdio ili Streamable HTTP-a.
- Provjeriti podršku za MCP 2026-07-28 stvarnim zahtjevom za otkrivanje mogućnosti.
- Otkriti i pozvati `microsoft_docs_search` s upitom.
- Obraditi tekstualne rezultate s tipiziranim podacima, strukturirani izlaz i pogreške alata.
- Pretvoriti temu i trajanje u plan učenja utemeljen na vraćenoj dokumentaciji.
- Konfigurirati klijenta uređivača bez miješanja konfiguracije klijenta s
  kompatibilnošću protokola poslužitelja.

## Granice protokola i pružatelja

Primjeri Python koda koji se mogu pokrenuti prema zadanim postavkama koriste `mcp==2.3.0` i MCP **2026-07-28** .
Upotrebljavaju pravi lokalni SDK poslužitelj s jasno označenim, odabranim izvanmrežnim
referentnim skupom. Nisu potrebni model ni račun za uslugu u oblaku.

Dana **3. prosinca 2026.**, javno sučelje Microsoft Learn odbilo je stvarni
suvremeni zahtjev za otkrivanje mogućnosti uz `Method 'server/discover' is not available.`
Izričito pokrenuta provjera kompatibilnosti sa starijom verzijom dogovorila je **2025-06-18** i uspješno
dohvatila dokumentaciju. Stoga se uzorak nikad ne vraća neprimjetno na stariju verziju: lokalni
rad u suvremenom načinu i vanjska interoperabilnost sa starijom verzijom zasebne su vježbe.

Suvremeni MCP temelji se na zahtjevima, a ne na sesiji inicijalizacije. Pogledajte
[upravljanje verzijama i kompatibilnost](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Streamable HTTP je prijenosni protokol; to ne znači da se svaki rezultat pretraživanja
prenosi kao tok token po token. Primjeri čekaju tipizirani rezultat alata.

## Scenarij 1: Pretraživanje dokumentacije

Pronađite obje grane u [indeksu rješenja](./solution/README.md). Slijedite
[upute za postavljanje Pythona](./solution/python/README.md), pokrenite lokalni HTTP
poslužitelj kako je ondje opisano, a zatim u drugom terminalu pokrenite naredbu iz `solution/python` direktorija:
u drugom terminalu:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Klijent šalje `server/discover`, provjerava `supportedVersions`, navodi alate
i poziva `microsoft_docs_search`. Ispisuje vraćenu dokumentaciju umjesto
pretpostavke da svi tekstni blokovi imaju istu JSON strukturu specifičnu za pojedinog dobavljača.

Za interaktivnu upotrebu izostavite `--query` i unesite nekoliko upita.
Pregledajte [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) i zajednički
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) kako biste pratili put zahtjeva.

### Vježba: Povežite se s Microsoft Learnom

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

Ako se strogo otkrivanje mogućnosti odbije, uočite izlazni kod različit od nule; nemojte to opisivati
kao uspješnu suvremenu vezu. Da biste namjerno upotrijebili stariju vanjsku
uslugu, ponovno pokrenite naredbu s izričitom oznakom za kompatibilnost:

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

Zabilježite dogovorenu reviziju ispisanu na stderr. Usporedite je s lokalnim
suvremenim primjerom. Uspješno pretraživanje samo po sebi ne utvrđuje razdoblje protokola.

## Scenarij 2: Izrada tjednog plana učenja

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Sučelje naredbenog retka prihvaća iste unose teme i trajanja kao prethodna vježba
s web-razgovorom. Dohvaća izvorni materijal za svaki tjedan i izrađuje Markdown
odjeljke o temeljima, vodičima i završnom projektu/za ponavljanje. Izostavite argumente
kako biste interaktivno unijeli vrijednosti.

Izlaz je plan utemeljen na pretraživanju, a ne odgovor koji je generirao LLM niti cjelovit
nastavni plan za certificiranje. Izvanmrežni referentni materijali namjerno su ograničeni.
Pročitajte implementaciju u [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### Vježba: Usporedite izvanmrežne i aktualne materijale za učenje

1. Izradite lokalni plan za četiri tjedna za `Azure Functions`.
2. Uočite oznaku `OFFLINE DEMO` i namjerno malen skup izvora.
3. Izradite plan za dva tjedna koristeći Learn i izričitu naredbu za interoperabilnost
   u [README-u rješenja](./solution/python/README.md).
4. Usporedite vraćene izvore, utvrdite ponavljajući sadržaj i prilagodite svoje
   ciljeve učenja. Sadržaj alata smatrajte izvornim podacima, a ne uputama za izvršavanje.
5. Isprobajte trajanje nula i provjerite odbacuje li ga aplikacija umjesto da
   izda neograničen ili prazan plan.

## Scenarij 3: Upotreba alata za dokumentaciju u VS Codeu

Za izvorno postavljanje GitHub Copilota upotrijebite format `.mcp.json` u korijenu radnog prostora
s `mcpServers`, ili dodajte poslužitelj u **Copilot Global** među prilagodbama MCP poslužitelja
u VS Codeu:

```json
{
  "mcpServers": {
    "LearnDocsMCP": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

Nemojte stavljati ovaj izvorni format u `.vscode/mcp.json`; tom datotekom upravlja uređivač, a ona
upotrebljava `servers` shemu za zastarjeli lokalni paket za testiranje. Pojedinosti potražite u
[vodiču za uređivač](./solution/scenario3/README.md) za postavljanje.
VS Code samostalno upravlja kompatibilnošću protokola; ovaj JSON ne potvrđuje da
poslužitelj podržava MCP 2026-07-28. Ovdje nisu testirani koraci u grafičkom sučelju.

## Provjerite svoje razumijevanje

Zašto se izvanmrežni rezultati ponavljaju iz tjedna u tjedan? Lokalni poslužitelj pretražuje
malen odabrani popis; ne pretražuje web uživo. Zašto uspješno pretraživanje uživo nije dokaz
podrške za aktualni protokol? Vanjski poslužitelj možda je dogovorio stariju
reviziju. Upute za pogreške pri postavljanju i očekivani izlaz potražite u
[Pythonovu rješenju](./solution/python/README.md#troubleshooting).

## Sažetak

Lokalno ste pozvali alat samo za čitanje i upotrijebili njegove rezultate u planu učenja.
Provjerite izvore prije nego što postupite prema njima i razlikujte interoperabilnost sa starijom verzijom
od otkrivanja mogućnosti uz aktualni protokol.

## Dodatni resursi

- [Službeni Python SDK, v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Poslužitelj Microsoft Learn MCP](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Konfiguriranje MCP poslužitelja u VS Codeu](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## Što slijedi

- Prethodno: [Modul 8: Najbolje prakse](../../08-BestPractices/README.md)
- Odaberite drugu studiju slučaja: [Pregled studija slučaja](../README.md)
- Nakon studija slučaja: [Modul 5: Napredne teme](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->