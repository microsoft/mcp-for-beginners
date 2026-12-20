# Gdje je premještena lekcija 3.14: pitajte korisnika ili model

Ova je lekcija usmjerena na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Samostalni primjeri sažetka bloga i opisa proizvoda
uklonjeni su. Uzorkovanje je zastarjelo prema SEP-2577, čak i kada se njegov sadržaj prenosi
kroz zahtjev s više ciklusa (MRTR). Nove implementacije trebale bi upotrebljavati
izravne API-je pružatelja modela. Pogledajte [registar zastarjelih značajki](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
i [zapisnik izmjena](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Što je došlo umjesto toga

Odaberite redak koji odgovara onome što želite učiniti:

| Želite… | Idi na | Zašto |
| --- | --- | --- |
| **Pitati korisnika** za vrijednost koja nedostaje i nije osjetljiva | [3.18 zahtjevi s više ciklusa](../18-multi-round-trip/README.md) | Poslužitelj vraća `input_required` rezultat sa zahtjevom za unos od korisnika, a klijent ponavlja zahtjev s korisnikovim odgovorom. Primjeri za Python, TypeScript i C# su izvršivi. |
| **Pitati model** da generira tekst s vašeg poslužitelja | [5.6 Izravno pozivanje modela](../../05-AdvancedTopics/mcp-sampling/README.md) | Poslužitelj upravlja konfiguracijom pružatelja, ograničenjima troškova i vjerodajnicama. Time se zamjenjuje i izbrisana izravna usporedba LLM-ova. |
| **Pitati model** iz klijenta ili hosta | [3.3 LLM klijenti](../03-llm-client/README.md) | Klijent zadržava vjerodajnice pružatelja, odabir modela i odobravanje alata. Primjeri obuhvaćaju Python, TypeScript i C#, Java i Rust. |
| **Dati poslužitelju kontekst**, primjerice, koji dokument upotrijebiti | [3.17 jezgra bez stanja](../17-stateless-core/README.md) i [5.4 izričiti kontekst](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Upotrijebite argumente s popisa dopuštenih, URI-je resursa i ručke vezane uz pozivatelja umjesto mogućnosti Roots. |

Stanje nastavka držite neprozirnim i vratite ga nepromijenjeno. Cjelovitost stanja i
istek valjanosti ne zamjenjuju autorizaciju pozivatelja niti sprječavaju dvostruke zapise:
autorizirajte svaki ponovni pokušaj i za mutacije upotrijebite trajnu idempotentnost vezanu uz pozivatelja.
Zajedničke [provjere u Pythonu](../tests/python/README.md#protocol-and-security-checks)
zadržavaju pokrivenost testovima za neovlaštene izmjene, istek valjanosti i vezivanje zahtjeva uz/pozivatelja te ponavljanje, uz
testnu konfiguraciju namijenjenu isključivo za elicitation.

Ova je ruta zadržana kao napomena o zamjeni za postojeće oznake. Ovdje više nema
zadatka za Sampling ni izvršivog primjera za Sampling.

## Što slijedi

Nastavite s [MCP Apps](../15-mcp-apps/README.md) ili se vratite na
[put učenja](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->