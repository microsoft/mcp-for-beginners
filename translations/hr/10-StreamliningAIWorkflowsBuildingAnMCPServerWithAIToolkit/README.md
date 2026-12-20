# Izrada tijekova rada MCP-a pomoću Microsoft Foundry Toolkita

Prethodna lekcija na ovom putu: [Modul 07: Pouke iz ranog prihvaćanja](../07-LessonsfromEarlyAdoption/README.md).
Primijenite koncepte MCP-a na agenta preglednika, poslužitelj za vremensku prognozu i
ovlašteni Git/tijek rada uređivača.
Ova je lekcija usmjerena na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ovo je **srednje zahtjevno** proširenje početničkog puta. Najprije dovršite
prethodne lekcije o klijentima, poslužiteljima i alatima MCP-a. Svaka vježba traje
**45–90 minuta**, ne računajući postavljanje softvera, preuzimanja i dodjelu resursa u oblaku.
Vježbe se nadovezuju jedna na drugu; stranica Inspectora
neobavezna je referenca za vježbe 2–4.

Agent **je** aplikacija koja upotrebljava model i alate za izvršavanje
zadatka. Domaćin **pokreće agenta, a klijent MCP-a** povezuje ga s **klijentom** koji ga povezuje s
**poslužiteljem**, koji izlaže mogućnosti kao što su alati. Alat izvršava
radnju; resurs pruža podatke, a upit daje predložak poruke za ponovnu upotrebu.
Implementacija **je** imenovana instanca modela vašeg davatelja usluge.
Na primjer, Pythonov agent u vježbi s preglednikom jest domaćin, `mcp.Client` je
klijent, a prilagodnik preglednika poslužitelj.
**stdio** povezuje lokalni klijent i poslužitelj putem standardnog ulaza i izlaza.
Streamable HTTP umjesto toga upotrebljava HTTP zahtjeve; `127.0.0.1` je trenutna
povratna adresa računala na kojem se program izvodi, a ne adresa javne mreže.

## Put učenja

| Vježba | Što ćete naučiti | Primjer koji se može pokrenuti |
| --- | --- | --- |
| [1: Istražite modele i agente](lab1/README.md) | Usporedite implementacije, osmislite upite i odredite granicu između domaćina/klijenta/i poslužitelja | U ovoj vježbi koja upotrebljava samo korisničko sučelje nema MCP poslužitelja |
| [2: Povežite agenta preglednika](lab2/README.md) | Otkrijte alate, automatizirajte Chromium i prevedite pozive alata za davatelja modela | [Prilagodnik preglednika i agent](lab2/code/README.md) |
| [3: Izradite poslužitelj za vremensku prognozu](lab3/README.md) | Objavite tipizirane alate, resurse i upite; otklonite pogreške u stdio-u i HTTP-u | [Primjer vremenske prognoze](lab3/code/weather_mcp/README.md) |
| [4: Automatizirajte tijek rada za razvoj](lab4/README.md) | Odobrite kloniranje s GitHuba i pokretanje uređivača; testirajte bez vanjskih promjena | [Git/primjer uređivača](lab4/code/github_mcp_server/README.md) |

Izvorni [videozapis radionice](https://youtu.be/r34Csn3rkeQ) i snimke zaslona
nastali su prije ove migracije. Umjesto rekonstrukcije
starih datoteka predložaka Toolkita, upotrijebite kod i naredbe iz repozitorija.

## Verzije i preduvjeti

Osnovna verzija za ponovljivu izvedbu jest CPython **3.13.17**, MCP Python SDK **2.3.0**,
OpenAI Python SDK **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, i neobavezni Inspector **2.18.0** s Node.jsom **26.14.0 LTS**.
Zaključane verzije davatelja modela i biblioteke preglednika provjerene su kao
dostupne verzije, a ne kao najnoviji objavljeni paketi.

Najprije instalirajte Python i Git. Za vizualne vježbe instalirajte VS Code,
proširenja Python i Python Debugger te
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
GitHub Copilot nije obavezan. Za zadane tijekove rada preglednika i vremenske
prognoze/ni automatizirane testove nije potreban resurs ni vjerodajnica za Azure.

**Microsoft Foundry** trenutačni je naziv proizvoda. Oznake u korisničkom sučelju Toolkita i
dostupnost davatelja ovise o verziji proširenja i računu. Naziv
implementacije modela pripada vašem resursu; nemojte zamijeniti model nazivom
modela sa stare snimke zaslona. Neobavezni agent upotrebljava
[API v1 usluge Azure OpenAI u Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
na adresi `/openai/v1/`, a ne zastarjeli krajnji API GitHub Models ni zastarjeli API za pregled.

## Instalirajte i testirajte cijeli modul

Pokrenite ove naredbe PowerShella iz ovog direktorija. Kratka putanja do
virtualnog okruženja izbjegava naslijeđeno ograničenje maksimalne duljine putanje `pywin32` ovisnosti.
Upotrijebite novo okruženje umjesto tumača iz nekog drugog projekta.

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

Očekujte testove i bez neuspjeha. Zadano pokretanje agenta pokreće Chromium,
otvara priloženu stranicu i ispisuje `resultType: "complete"` s vrijednošću
`structuredContent.title` postavljenom na `MCP browser lesson`. Ne poziva model.
Na macOS-u/i Linuxu upotrijebite `python3`, kratku putanju kao što je `/tmp/mcp10-env`, a zatim i tu
okruženja `bin/python`; preduvjeti sustava za Playwright na Linuxu možda će zahtijevati
`python -m playwright install --with-deps chromium`.

Predane zaključane datoteke bilježe točne verzije ovisnosti i njihove sažetke. Kao
alternativu za pip instalirajte uv **0.13.10** i pokrenite:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

Ovo su lekcije koje se pokreću iz izvornog koda, a ne instalirane distribucije
Pythona. Ako glavno računalo paketa nije dostupno, upotrijebite odobreno zrcalo
ili riješite problem s TLS-om; nemojte onemogućiti provjeru certifikata. Pogledajte
[postavljanje Inspectora](inspector/README.md) za neobavezan način izgradnje iz izvornog koda.

### Promjena ovisnosti

Održavajte `pyproject.toml`, `uv.lock`, i `requirements.lock` usklađenima. Nakon
namjerne promjene ovisnosti, upotrijebite dokumentiranu verziju uv za ponovno
generiranje obje zaključane datoteke iz ovog direktorija:

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

Po potrebi ažurirajte gornju osnovnu verziju. Tijek rada za provjeru uzorka
provjerava odgovara li manifest datoteci `uv.lock` te podudaraju li se kontrolni zbrojevi zaključane datoteke
s izvezenim zamrznutim popisom. Zatim testira oba dokumentirana načina instalacije
u zasebnim čistim okruženjima, uključujući testove lokalnog HTTP klijenta/i poslužitelja
te zadani tijek rada agenta preglednika s lokalnom stranicom. Te provjere ne
provjeravaju neobavezni pristup modelu uživo, prijavu u Azure ni vanjske promjene na GitHubu.

## Razumijevanje veze

U ovim primjerima otkrivanje omogućuje klijentu da sazna identitet poslužitelja,
podržane verzije i mogućnosti. Klijent upotrebljava
`Client(..., mode="2026-07-28")` nakon čega slijedi
`client.session.send_discover("2026-07-28")`, provjerava tipizirani odgovor
i prihvaća ga. Time se zaobilazi sintetička predmemorija otkrivanja koju
popunjava način rada s izričitom verzijom. Provjerava se oglašena verzija i nikad
se ne vraća na `initialize`. SDK 2.3.0 obrađuje verziju po zahtjevu, mogućnosti klijenta
i metapodatke identiteta, HTTP `Mcp-Method`/`Mcp-Name` zaglavlja, identitet poslužitelja,
naznake predmemoriranja i `resultType`. Svaki HTTP zahtjev samostalna je cjelina;
primjeri ne upotrebljavaju `Mcp-Session-Id`, SSE s mogućnošću nastavka ni implicitno stanje veze.

Testovi provjeravaju rute SDK-a za alate, resurse i upite. Upotrebljavaju
sintetičke podatke o vremenskoj prognozi, privremeni lokalni Gitov repozitorij,
zabilježeni poziv uređivača i simulirane odgovore davatelja usluge. Ne stvaraju
GitHubove repozitorije, ne otvaraju uređivač, ne implementiraju na Azure ni ne stvaraju troškove modela.

## Sigurno povezivanje i implementacija

Za alate za stolna računala prednost dajte stdio-u. HTTP se povezuje samo na `127.0.0.1`; dopušteni su Host/i Origin
na popisu dopuštenih. Agent koji se nalazi u oblaku ne može pristupiti vašoj
lokalnoj povratnoj adresi. HTTP poslužitelji u vježbama nemaju autentifikaciju
i nisu namijenjeni produkciji. Nemojte ih izlagati putem javnih tunela ni mijenjati
adresu povezivanja u `0.0.0.0` kao prečac.

Za produkciju implementirajte TLS, autorizaciju MCP-a s tokenima vezanima uz
publiku, dopuštenja alata po korisniku, izričit popis dopuštenih izvora, kvote,
vremenska ograničenja i izolirane radnike. Nemojte prosljeđivati vjerodajnice
davatelja usluge poslužiteljima MCP-a ni prihvaćati tekst sa stranice poslužitelja/kao ovlaštenje za izvršavanje izmjena. Prije implementacije proučite
[najbolje sigurnosne prakse za MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
.

## Rješavanje problema

- Ako `python --version` nije verzije 3.13.17, instalirajte tu verziju i ponovno izradite
  okruženje prije instaliranja zaključane datoteke.
- Ako Chromium nije instaliran, ponovno pokrenite naredbu `playwright install chromium` naredbu
  s istim `$python` tumačem koji upotrebljavate za pokretanje agenta.
- Ako se priključak 3001 već upotrebljava, zaustavite drugi poslužitelj prije
  pokretanja sljedećeg ili postavite `PORT` i ažurirajte URL klijenta.
- Ako `server/discover` istekne vrijeme čekanja, provjerite verziju Pythona, okruženje i
  pogreške poslužitelja. Pokretanje nije uspjelo dok se otkrivanje ne dovrši.
- Test koji upotrebljava fiksturu ne potvrđuje da rade davatelj usluge uživo,
  kloniranje s GitHuba ni glavno računalo za stolno računalo. Neobavezne korake uživo izvodite zasebno za svaku vježbu.

## Sljedeći koraci

Započnite s [vježbom 1](lab1/README.md). Nakon vježbe 4 nastavite na
[Modul 11: Praktične vježbe za poslužitelj MCP-a](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->