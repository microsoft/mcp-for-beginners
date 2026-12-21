# Izravno pozivanje modela

Ova je lekcija usmjerena na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Koristite Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, i
`azure-identity` **1.27.1**, zaključan u datoteci [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Faza 5 · Napredno · Procijenjeno trajanje: 60–120 minuta**, bez vremena za postavljanje, preuzimanja
i dodjelu resursa u oblaku. Dovršite [Modul 09](../../09-CaseStudy/README.md)
i pripremite [lokalno testno okruženje](../README.md#run-and-validate).
Pružatelj modela pruža uslugu koja generira odgovore modela.
Responses API sučelje je pružatelja koje se ovdje koristi za slanje zahtjeva za generiranje.

## Ciljevi učenja

- Odaberite parametre generiranja za izdvajanje, objašnjavanje i razmjenu ideja.
- Ograničite veličinu ulaza i izlaza, latenciju i troškove.
- Izravno se integrirajte s pružateljem umjesto sa zastarjelim MCP Samplingom.
- Razlikujte ciljeve ponovljivosti od jamstava koja usluga modela ne pruža.
- Ljudsko odobrenje i vjerodajnice pružatelja držite izvan nepouzdanog ulaza modela.

## Arhitektura

Poslužitelj za [generiranje](../../../../05-AdvancedTopics/samples/generation_server.py) izlaže `generate`
alat putem službenog MCP SDK-a. Poziva konfiguriranu implementaciju modela Microsoft Foundry
putem Responses API-ja kompatibilnog s OpenAI API-jem. MCP prenosi
zahtjev za alat i rezultat; ne odabire niti pokreće model.

| Zadatak | Razina napora za zaključivanje | Najveći broj izlaznih tokena |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

To su unaprijed postavljene vrijednosti aplikacije, a ne polja MCP-a ni parametri modela
koje svi modeli podržavaju. Ovaj primjer koristi razinu napora za zaključivanje GPT-5 putem Responses API-ja;
odaberite implementaciju koja podržava oboje. Veći napor može povećati latenciju i
potrošnju tokena za zaključivanje. Ograničenje `max_output_tokens` obuhvaća tokene za zaključivanje i
vidljivi izlaz, pa odgovor može biti nepotpun ako je proračun premalen.
Nepodržani parametri moraju izazvati vidljivu pogrešku; nemojte neprimjetno pokušati ponovno s drugim
modelom niti uklanjati kontrole.

Razina napora za zaključivanje određuje koliko model zaključuje; ona nije kontrola
nasumičnosti i **ne jamči deterministički izlaz**. Promjene verzije pružatelja
usluge, infrastrukture i nedeterminističke operacije mogu promijeniti odgovore.
Ako je podržano, fiksirajte verziju implementacije, bilježite ulaze za procjenu i identifikatore pružatelja
te uspoređujte metrike kvalitete umjesto da obećavate ponovljivost bajt po bajt
.

## Pokretanje s vašom implementacijom

Pozivanje konfiguriranog modela može izazvati troškove; koristite ovlaštenu implementaciju
i budžet.

U `05-AdvancedTopics`, instalirajte zaključane ovisnosti, prijavite se pomoću
`az login`, a zatim postavite krajnju točku i **stvarni naziv vaše implementacije**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

Krajnja točka mora koristiti HTTPS i završavati s `/openai/v1/`. `DefaultAzureCredential`
dohvaća token za uslugu Foundry; nijedan API ključ ni korisnički pristupni token ne
prosljeđuje se u argumentu alata. Dodijelite samo potrebnu ulogu za pozivanje modela.
Pokrenite ovaj stdio proces iz MCP hosta ili konfigurirajte host da ga pokrene.
Nemojte slati proizvoljne upite koji sadrže vjerodajnice ili osobne podatke.

Poslužitelj provjerava duljinu ulaza i enumeraciju zadatka, prosljeđuje izričito navedenu
implementaciju i ograničenu unaprijed postavljenu vrijednost te odbacuje nepotpune ili prazne odgovore
pružatelja. Pogreške pružatelja postaju pogreške MCP alata, umjesto da se izmisli
odgovor. Prije dodavanja automatskih ponovnih pokušaja za
plaćenu operaciju pregledajte pravila za pogreške i ponovne pokušaje.

## Testiranje bez pristupa oblaku

```powershell
python -m pytest tests\test_providers.py -q
```

Testovi umeću lažnog pružatelja i provjeravaju stvarne parametre zahtjeva SDK-a,
obradu nepotpunih odgovora i prosljeđivanje pogrešaka. Ne testiraju generiranje uživo u
Foundryju, za što su potrebni konfigurirana implementacija i vjerodajnice.
Testovi s lažnim pružateljem ne potvrđuju regionalnu dostupnost, podršku modela ni
ovlaštenja za rad uživo.

## Ljudska kontrola

Postavke generiranja ne znače pristanak, a poziv modela nije besplatan. Razdvojite tri
pitanja:

| Pitanje | Gdje se obrađuje |
| --- | --- |
| **Trošak**: ograničite broj tokena, latenciju, istodobnost i troškove kod pružatelja | [Skaliranje: ograničenja troškova pružatelja](../mcp-scaling/README.md) i gore navedene unaprijed postavljene vrijednosti |
| **Pristanak**: odobrite prije nego što alat pošalje poruke, potroši novac ili izmijeni podatke | [Sigurnosna praksa: procjena zahtjeva alata](../../02-Security/README.md#practice-assess-a-tool-request) |
| **Nedostajući unos**: poslužitelju je potrebna nesenzitivna vrijednost od korisnika | [3.18 zahtjeva s više povratnih ciklusa](../../03-GettingStarted/18-multi-round-trip/README.md) |

Koristite 3.18 samo za prikupljanje nedostajućeg unosa. Poslužitelj vraća
`resultType: "input_required"` uz zahtjev za prikupljanje podataka, a klijent
ponovno šalje izvorni poziv s korisnikovim odgovorom. Taj je odgovor ulaz, a ne
odobrenje za trošenje novca, i nije MCP Sampling: u ovoj lekciji izravno se poziva
pružatelj modela.
Za operativne zapisnike koristite stderr ili OpenTelemetry; ako održavate zapisivanje
protokola, poštujte vrijednost za svaki zahtjev koju je zadao pozivatelj
`io.modelcontextprotocol/logLevel` i nemojte zapisivati protokol ako je ona nije zadao.

## Vježba

Dodajte testiranu unaprijed postavljenu vrijednost za sažimanje s manjim proračunom izlaza. Procijenite je
na istim ulazima kao `explain`, izmjerite latenciju i kvalitetu odgovora te
zabilježite verziju implementacije. Objasnite zašto promjena razine napora za zaključivanje nije jamstvo
točnosti ni determinističnosti.

## Napomena o zastarjeloj značajci

MCP Sampling zastario je u verziji `2026-07-28`; nove implementacije trebaju izravno pozivati
API-je pružatelja. Tijekom održavanja kompatibilnosti zahtjevi za sampling
koriste MRTR umjesto nepozvanih `sampling/createMessage` poziva. Nemojte dodavati
mogućnost sampling u primjer.

## Provjera i sažetak

Jamči li postavljanje razine napora za zaključivanje na vrijednost `none` da će svaki put dati isti odgovor?
Ne. Implementacija i pružatelj i dalje mogu proizvesti različite rezultate. MCP prenosi
zahtjev za alat; konfigurirani pružatelj obavlja generiranje i mora provoditi vlastite
kontrole pristupa i troškova.

## Reference

- [Zastarjele značajke](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Krajnja točka Foundry kompatibilna s OpenAI API-jem](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## Što slijedi

**Prethodno:** [usmjeravanje](../mcp-routing/README.md) ·
**Sljedeće:** [skaliranje](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->