# Dizajnirajte pretraživanje u stvarnom vremenu svjesno konteksta

Ova je lekcija usmjerena na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Upotrijebite Python **3.13.17** i `mcp` **2.3.0**. Pronađite `httpx` verziju u
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Faza 5 · Napredno · Procijenjeno trajanje 60–120 minuta**, bez postavljanja, preuzimanja,
i konfiguriranja oblaka. Dovršite [Modul 09](../../09-CaseStudy/README.md)
i [lekciju o pretraživanju weba](../web-search-mcp/README.md). Za pretraživanje uživo potreban je
račun SerpAPI; njegovi simulirani testovi to ne zahtijevaju.
Semantičko rangiranje uspoređuje značenje; hibridno rangiranje kombinira semantičke i
signale temeljene na ključnim riječima.
Krivotvorenje zahtjeva na strani poslužitelja (SSRF) uzrokuje da poslužitelj dohvaća neželjeno
mrežno odredište.

## Ciljevi učenja

- Povezati pružatelja usluge pretraživanja pomoću aktualnih MCP alata.
- Razlikovati vrijeme upita, vrijeme objave, kašnjenje indeksiranja i vjerodostojnost izvora.
- Izraditi višefazna pretraživanja svjesna konteksta s eksplicitnim ulazima.
- Procijeniti latenciju, obuhvat, podrijetlo, troškove i otpornost na ubrizgavanje.

## Pokrenite primjer

Upotrijebite [poslužitelj za pretraživanje weba](../../../../05-AdvancedTopics/web-search-mcp/server.py) i
[klijenta](../../../../05-AdvancedTopics/web-search-mcp/client.py) umjesto toga. Oni omogućuju dohvaćanje općih, vijesti,
proizvoda i dokaza iz odgovora putem SerpAPI-ja, uz upotrebu modernog
otkrivanja i službenog MCP SDK-a.

Slijedite upute za [postavljanje pretraživanja](../web-search-mcp/README.md) kako biste unijeli ključ pružatelja usluge
bez njegove predaje u repozitorij. Iz `05-AdvancedTopics`:

```powershell
python web-search-mcp\client.py --interactive
```

Domaćin pokreće vlastiti stdio poslužitelj. Ne poziva `initialize()` niti
se pretvara da MCP sesija protokola pohranjuje kontekst istraživanja korisnika.

## Cjevovod pretraživanja

Započnite korisničkim pitanjem i eksplicitnim ograničenjima, kao što su tema, datumski
raspon i prihvatljive vrste izvora. Pozovite odgovarajući dopušteni alat za pretraživanje,
pregledajte vraćene dokaze i pošaljite suženi upit samo ako
u prvom skupu rezultata nedostaje nešto određeno.

Zabilježite upit, vrijeme dohvaćanja, URL izvora, dostupni datum objave
i tvrdnju koju svaki izvor podupire. Redoslijed rezultata pretraživanja ne dokazuje
svježinu ni točnost. Ako datum nedostaje, treba ostati nepoznat, a ne biti
zamijenjen vremenskom oznakom dohvaćanja. Okvir s odgovorom pružatelja usluge dokaz je,
a ne neovisno provjeren konačni odgovor.

Za stanje istraživanja koje se proteže kroz više poziva upotrijebite eksplicitne argumente ili
[ovlašteni identifikator](../mcp-root-contexts/README.md). Postavke čuvajte samo
uz odgovarajući pristanak i u skladu s pravilima zadržavanja; sam MCP ne uči od
korisnika niti održava profil.

## Performanse i federacija

Ograničite duljinu upita, broj rezultata, vremensko ograničenje zahtjeva i ukupan broj
krugova sužavanja. Ponovno upotrijebite vezu s pružateljem usluge i prikažite prekoračenja kvote
umjesto da neprimjetno zamijenite podatke zastarjelima. Ako dodate predmemoriju, u njezin ključ uključite
parametre upita, pravila svježine i ovlasti pozivatelja.

Za federirano pretraživanje potrebni su normalizacija i uklanjanje duplikata prema kanonskom izvoru,
a ne samo spajanje poredanih rezultata pružatelja usluge. Sačuvajte identitet pružatelja usluge i
vremenske oznake. Spor ili nedostupan pružatelj usluge treba biti označen kao nedostatak pokrivenosti;
nemojte ga zamijeniti izmišljenim dokazima.

Semantičko ili hibridno rangiranje procijenite na skupu označenih pitanja, uključujući
teške negativne primjere. Usporedite odziv, točnost citata, svježinu, latenciju
i troškove. Testirajte višefazni cjevovod na istom fiksnom skupu podataka kako bi
dodatni krug pretraživanja opravdao svoju složenost.

## Granica povjerenja

Isječke i povezane stranice smatrajte nepouzdanim sadržajem, uključujući upute
koje traže od agenta da zanemari pravila. Poslužitelj za pretraživanje šalje upite samo fiksnoj
krajnjoj točki pružatelja usluge; ne dohvaća proizvoljne URL-ove rezultata. Ako dodate dohvatnik stranica,
primijenite pravila o veličini, MIME-u, preusmjeravanjima, DNS-u i mrežnim odredištima
kako biste spriječili SSRF.

Nikada nemojte zapisivati ključ pružatelja usluge, cijeli URL zahtjeva koji sadrži vjerodajnice ni neobrađenu
iznimku pružatelja usluge. Nemojte slati privatne korisničke dokumente pružatelju usluge pretraživanja
bez izričitog ovlaštenja.

## Vježba i dokazi

```powershell
python -m pytest tests\test_search.py -q
```

Testovi s lažnim pružateljem usluge provjeravaju svaki alat za pretraživanje putem stvarnog MCP
klijenta, uključujući ograničenja, neispravne odgovore, vremenska ograničenja, ograničenja brzine i
redakciju. Testovi ne dokazuju kakvi su rezultati SerpAPI-ja uživo ni kakvo je
rangiranje i svježina u stvarnom svijetu. To procijenite uz vjerodajnice i skup za evaluaciju.

Dodajte testirani filtar datuma, provedite dvofazno istraživanje i navedite dva
neovisna izvora. Objasnite koje tvrdnje ostaju nesigurne čak i nakon
uspješnog poziva alata.

## Provjera i sažetak

Može li vremenska oznaka dohvaćanja zamijeniti nedostajući datum objave? Ne. Zabilježite
datum objave kao nepoznat i sačuvajte URL izvora. Simulirani testovi
provjeravaju granicu MCP pretraživanja, a ne svježinu rezultata uživo.

## Što slijedi

**Prethodno:** [strujanje u stvarnom vremenu](../mcp-realtimestreaming/README.md) ·
**Sljedeće:** [integracija agenta Foundry](../mcp-foundry-agent-integration/README.md).
Za ponavljanje ovlasti vratite se na [Fazu 3: Entra ID](../mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->