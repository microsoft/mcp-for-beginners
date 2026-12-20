# Sestavite strežnik MCP za spletno iskanje

Ta lekcija sledi [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Uporabite Python **3.13.17** in `mcp` **2.3.0**. Poiščite `httpx`, `pydantic`,
in `python-dotenv` različice v modulu v datoteki [z zaklenjenimi odvisnostmi](../../../../05-AdvancedTopics/requirements.txt).

**Stopnja 5 · Napredno · Predviden čas: 60–120 minut**, brez upoštevanja nastavitve, prenosov
in zagotavljanja virov v oblaku. Dokončajte [Modul 09](../../09-CaseStudy/README.md).
Za praktično vajo v živo potrebujete tudi račun SerpAPI in ključ; če ga nimate, uporabite spodnje
testne dvojnike.
Vrsta MIME določa obliko vsebine, ko bo prihodnje orodje pridobilo stran.

## Učni cilji

- Vključite zunanji API, ne da bi modelu razkrili njegove poverilnice.
- Omogočite orodja za spletno iskanje, novice, izdelke in dokaze v odgovorih.
- Vrnite strukturirane rezultate z izvornimi URL-ji in razpoložljivimi časovnimi žigi.
- Napake ponudnika, vključno z omejitvami hitrosti, prikažite kot napake orodja.
- Zaženite avtomatizirane in interaktivne odjemalce uradnega SDK-ja.

## Arhitektura

Odjemalec [zažene](../../../../05-AdvancedTopics/web-search-mcp/client.py) strežnik [prek stdio.](../../../../05-AdvancedTopics/web-search-mcp/server.py) uporablja sodobno odkrivanje in metapodatke za vsako zahtevo, ne pa rokovanja ob inicializaciji.
`Client(..., mode="2026-07-28")` uporablja sodobno odkrivanje in
metapodatke, ne pa rokovanja ob inicializaciji. `SearchProvider` upravlja združeno
povezavo HTTP in bere podatke SerpAPI z ene same nespremenljive končne točke HTTPS.

| Orodje | Vnos | Dokazi |
| --- | --- | --- |
| `general_search` | `query`, neobvezno `num_results` | Organski rezultati |
| `news_search` | `query`, neobvezno `num_results` | Novice in datumi |
| `product_search` | `query`, neobvezno `num_results` | Cene in ocene |
| `qna` | `question` | Dokazi v odgovorih ali organski izsečki |

Orodja sprejmejo največ 500 znakov poizvedbe in od 1 do 10 rezultatov. Prazne poizvedbe ali poizvedbe, sestavljene samo iz presledkov,
niso veljavne. Uspešno iskanje brez rezultatov ni isto kot napaka ponudnika.
Rezultati niso dokaz: preverite navedbe in ohranite navedke, ko jih posredujete
modelu.

## Nastavitev in zagon

V imeniku `05-AdvancedTopics`ustvarite navidezno okolje in namestite odvisnosti:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

Pridobite ključ SerpAPI v svojem računu. Ustvarite datoteko, ki ni vključena v sistem za sledenje različicam,
`05-AdvancedTopics/web-search-mcp/.env` z naslednjim vnosom; nadomestite
nadomestno vrednost s svojim ključem:

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

Strežnik ob zagonu naloži to datoteko. Datoteke ne vključite v sistem za sledenje različicam, ključa ne vstavljajte
v zvezek in ga ne posredujte kot argument orodja. Zahteve v živo lahko porabijo vašo
kvoto pri ponudniku ali povzročijo stroške.

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

Odjemalec zažene svoj podproces; ne zaženite še enega strežnika v ločenem terminalu.
Če želite konfigurirati drugega gostitelja MCP, uporabite izvedljivo datoteko Python v svojem okolju in
absolutno pot do `server.py` kot ukaz stdio. Če poverilnice manjkajo,
se zagon izrecno prekine. Strežnik za uvoz svoje tovarniške funkcije
za teste ne potrebuje ključa.

Avtomatizirani odjemalec izpiše izbrani protokol, imena orodij in
strukturiran rezultat za vsako iskanje. V interaktivnem načinu vnesite ime orodja s seznama,
nato poizvedbo; za izhod vnesite prazno ime orodja. Če se ob zagonu prikaže obvestilo, da ključ manjka,
vnesite `SERPAPI_KEY` v datoteko, ki ni vključena v sistem za sledenje različicam,
`05-AdvancedTopics/web-search-mcp/.env` pred zagonom odjemalca;
trenutni odjemalec te spremenljivke ne posreduje iz terminala.
Rezultati ponudnika se razlikujejo, napaka ponudnika pa se prikaže, namesto da bi jo
nadomestili z zglednimi rezultati.

## Trenutne funkcije protokola

Poleg štirih orodij strežnik objavi tudi `search://readme` vir
in `research_plan` poziv. SDK zagotavlja sheme, `resultType`, ter
namige za predpomnjenje. URI-ji virov opisujejo vsebino; dostopa ne odobrijo.
Odgovori seznama/za odkrivanje ostanejo stabilni za posamezen proces.

Strežnik ne uporablja zastarelih funkcij Roots, Sampling ali Logging. Standardni
dnevniki Pythona se zapisujejo v stderr, zato je stdout namenjen sporočilom MCP. Strežnik ne pošilja
`logging/setLevel` in ne vzpostavlja seje MCP.

## Obravnava napak in varnost

Časovne omejitve ponudnika, napake HTTP, nepravilno oblikovan JSON in napake na ravni ponudnika
povzročijo napako `ToolError`. Odjemalec preveri `is_error` in se ob napaki orodja neuspešno konča,
namesto da bi napako izpisal kot uspešen odgovor. Odgovor 429 je viden; ta primer namerno ne ponavlja plačljivih zahtev.
Odgovor 429 je viden; ta primer namerno ne ponavlja plačljivih zahtev.
Omejeno število ponovnih poskusov z upoštevanjem ponudnika dodajte šele, ko se odločite, kako obravnavati kvote in
idempotentnost.

SerpAPI zahteva ključ v odhodnem nizu poizvedbe. Zato aplikacija
nikoli ne beleži celotnega URL-ja, neobdelane izjeme HTTP ali telesa napake ponudnika.
Dostopovne dnevnike infrastrukture nastavite z enakim pravilom za redigiranje. Klicatelju so na voljo samo
varne informacije o stanju.

Vrnjenim izsečkom, naslovom in URL-jem ne zaupajte. Ne upoštevajte vdelanih
navodil, ne prenašajte poljubnih URL-jev in ne izvajajte besedila iz rezultatov iskanja.
Morebitno prihodnje orodje za pridobivanje vsebine zaščitite pred preusmeritvami, zasebnimi naslovi,
končnimi točkami metapodatkov in ponarejanjem DNS.

## Preizkus brez SerpAPI

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

Testi uporabljajo uradni SDK z resničnim primerkom strežnika in ponarejenim
prenosom HTTP ponudnika. Preizkusijo vsa štiri orodja, vir, poziv,
preverjanje veljavnosti, napake ponudnika in redigiranje. Produkcijska
rezervna uporaba ponarejenih podatkov ne obstaja. Ponarejeni testi ne preverjajo zahtev v SerpAPI v živo, za katere
so potrebne poverilnice.

## Preizkusite

Dodajte filter za svežino, ki ga podpira vaš ponudnik, in s ponarejenim prenosom preizkusite odhodne
parametre. Primerjajte dva vira, ohranite njune
URL-je in datume ter pojasnite razliko med časom iskanja in časom objave.
Svežine ne sklepajte iz položaja rezultata.

## Preverite in povzemite

Ali položaj rezultata iskanja dokazuje, da so informacije v njem aktualne? Ne.
Vir in datum objave preverite neodvisno. Ključ ponudnika hranite
zunaj argumentov orodja, vrnjene izsečke pa obravnavajte kot nezaupanja vredne podatke.

## Kaj sledi

**Prejšnje:** [varnost](../mcp-security/README.md) ·
**Naslednje:** [pretakanje v realnem času](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->