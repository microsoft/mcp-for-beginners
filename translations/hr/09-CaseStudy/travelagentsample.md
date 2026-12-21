# Studija slučaja: Azure AI Travel Agents

## Pregled

[Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
je referentna aplikacija s više agenata. Njezin orkestrator tumači putni
zahtjev i poziva specijalizirane alate putem MCP klijenata. MCP standardizira te
interakcije s alatima; sam po sebi ne orkestrira agente niti pohranjuje razgovore.

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Razina:** Srednja. **Vrijeme:** 20–40 minuta, ne uključujući postavljanje, preuzimanja,
i postavljanje resursa u oblaku. Najprije dovršite [dokumentacijski slučaj](./docs-mcp/README.md)
prvo. Za ovo istraživanje potreban je preglednik i povezani izvorni kod; pokretanje
aplikacije nije obavezno.

Jedan *orkestrator* je aplikacijski kod koji koordinira korake. MCP klijent
povezuje tu aplikaciju s poslužiteljem koji izlaže operacije koje se nazivaju alatima.

Ovaj opis prati izvorni
[README s revizije c80ca461](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
pregledan 3. prosinca 2026. Kompatibilnost vanjske aplikacije s
MCP-om 2026-07-28 ovdje nije provjerena. Opis arhitekture nije dokaz
podrške protokolu ni spremnosti za produkcijsku uporabu.

## Ciljevi učenja

- Razlikujte orkestraciju aplikacije od pristupa alatima MCP-a.
- Pratite korisnički zahtjev kroz specijalizirane usluge i natrag do korisničkog sučelja.
- Usporedite okvire za orkestraciju, a pritom zadržite dosljednu granicu alata.
- Utvrdite gdje pripadaju implementacija, identitet, inferencija modela i observabilnost.

## Arhitektura

![Korisničko sučelje putne aplikacije, orkestratori i neovisno hostirani MCP poslužitelji alata](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

Uzvodna aplikacija dokumentira tri samostalne mogućnosti orkestracije:
**LangChain.js**, **LlamaIndex.TS**, i **Microsoft Agent Framework**. Svaki
orkestrator koordinira agente i MCP klijente. MCP poslužitelji implementirani su
neovisno u jezicima Python, Node.js, Java i .NET.

Dokumentirane odgovornosti agenta su:

| Komponenta | Odgovornost |
|---|---|
| Razumijevanje upita korisnika | Izdvojiti putne preferencije iz korisnikova zahtjeva. |
| Preporuka odredišta | Predložiti odredišta na temelju tih preferencija. |
| Planiranje itinerara | Sastaviti itinerar i plan putovanja. |
| Echo Ping | Pružiti mali primjer MCP poslužitelja za provjere povezivosti. |

Kontejneri podržavaju implementaciju u Azure Container Apps. README izvornog projekta
također opisuje instrumentaciju pomoću OpenTelemetryja i Aspire Dashboard. Orkestrator,
davatelj modela i MCP poslužitelji zasebne su komponente: promjena
krajnje točke modela ne mora zahtijevati promjenu ulazne sheme alata.

Nemojte pretpostavljati da svaka implementacija uključuje Azure AI Search, da MCP
poslužitelj upravlja razgovorom ili da su kontrole identiteta omogućene samo
zato što aplikacija radi u Azureu. Provjerite odabranu uzvodnu varijantu
i konfiguraciju implementacije kako biste provjerili ta svojstva.

## Slijedite zahtjev za putovanje

Razmotrite zahtjev: "Isplaniraj trodnevni posjet Parizu s muzejima i javnim
prijevozom."

1. Sučelje šalje zahtjev odabranom aplikacijskom orkestratoru.
2. Komponenta za razumijevanje upita izdvaja odredište, trajanje i
   preferencije. Domaćin zadržava sve stanje razgovora koje mu je potrebno.
3. Orkestrator koristi MCP klijente za pozivanje odgovarajućih alata za odredište i
   itinerar. Svaki poslužitelj neovisno provjerava argumente svojih alata.
4. Orkestrator objedinjuje rezultate alata s izlazom modela i vraća plan
   sučelju.
5. Sustav za praćenje bilježi pojedinačne pozive kako bi se neuspjesi mogli
   razlikovati od nepotpune preporuke ili preporuke koja nije podržana.

Ovo je konceptualni prikaz dokumentiranih komponenti, a ne zabilježeno
izvršavanje. Preporuke za putovanja nisu potvrđene rezervacije. Svako proširenje
koje obavlja rezervacije ili plaćanja zahtijeva izričito odobrenje i autorizaciju na strani poslužitelja;
napomene alata samo su smjernice, a ne mehanizam za provedbu dopuštenja.

## Praktično istraživanje

Koristite izvorne
[upute za postavljanje i arhitekturu](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
za odabranu reviziju umjesto kopiranja stare skripte za implementaciju.

1. U povezanom README-u pronađite dijagram arhitekture i odaberite jedan
   orkestrator. Na dijagramu pronađite UI, orkestrator i poslužitelje alata.
2. Zabilježite putanju zahtjeva za Pariz od korisnika do usluge za planiranje puta
   i natrag. Usporedite je s [gornjim konceptualnim tragom](#follow-a-travel-request).
3. Neobavezno: pregledajte odabranu implementaciju kako biste pratili shemu i
   implementaciju alata. Zabilježite njegove ulaze, izlaze, izvore podataka i pogreške.
4. Ako ga pokrećete u vlastitom okruženju, provjerite stvarnu reviziju protokola.
   Za MCP 2026-07-28 pošaljite zahtjev s `2026-07-28` verzijom u
   `_meta` (primjerice `server/discover`, a zatim provjerite `supportedVersions`),
   zatim navedite i pozovite alat samo za čitanje. Uspješno `initialize` rukovanje dokazuje
   samo interoperabilnost sa starijim verzijama, a ne podršku za trenutačni protokol.
5. Usporedite istu granicu alata u drugoj varijanti orkestracije. Odvojite
   stanje specifično za okvir od poruka protokola i poslovne logike.

Lokalni pretpregled uzvodnog projekta koristi Docker Model Runner i veliki model; on nije
dio izvanmrežnog skupa Python testova ovog modula. Implementacija na Azureu može stvoriti
resurse koji se naplaćuju. Prije pokretanja pregledajte preduvjete, procjene troškova, postavke identiteta,
i upute za čišćenje.

Ako se putanja izvora promijenila, upotrijebite gore navedeni README s fiksiranom verzijom umjesto da pretpostavite
da je najnovija grana identična. Ako se lokalni model ili spremnik ne uspije pokrenuti,
provjerite preduvjete i zapisnike izvornog projekta; vježba s dijagramom ne
zahtijeva implementaciju.

## Provjerite svoje razumijevanje

Koja komponenta koordinira agente? To čini orkestrator; MCP prenosi
zahtjeve za alate između klijenta i poslužitelja. Preporuka nije potvrđena rezervacija.
Za alat za rezervacije zahtijevajte izričito odobrenje i provodite autorizaciju na
poslužitelju, ne samo u promptu.

## Obrasci za prenošenje

Zadržite orkestraciju u aplikaciji, izložite uska sučelja alata i
validirajte podatke na granici poslužitelja. Za zaštićene HTTP alate koristite identitet i autorizaciju za svaki zahtjev
umjesto oslanjanja na prethodnu vezu ili identifikator
sesije. Dajte prednost
[trenutačnom tijeku autorizacije MCP-a](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
za zaštićene udaljene poslužitelje; dohvaćajte vjerodajnice za stdio iz okruženja.

Ovo su preporuke za dizajn vaše implementacije, a ne tvrdnje da
ih svaka uzvodna inačica već implementira.

## Reference

- [Izvorni kod za Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Verzioniranje MCP-a za 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [Lokalni moderni klijent za dokumentaciju MCP-a](./docs-mcp/solution/python/README.md)

## Što slijedi

- Prethodno: [Dohvaćanje dokumentacije](./docs-mcp/README.md)
- Sljedeći neobavezni slučaj: [Ažuriranje stavki u Azure DevOpsu iz YouTubea](./UpdateADOItemsFromYT.md)
- Natrag na: [Pregled studija slučaja](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->