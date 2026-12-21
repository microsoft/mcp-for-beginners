# Primjer za Python: hostirani agent s Foundry Toolboxom

**Neobavezno – potreban je oblak.** Ovaj primjer pripada
[lekciji 5.18](../README.md), koja nije dio besplatnog početničkog programa.

> [!WARNING]
> **Zahtijeva Azure (plaćene resurse).** Trebate pretplatu na Azure,
> projekt Microsoft Foundry s alatnim okvirom i implementirani model. Ti
> resursi mogu stajati novca dok postoje. Slijedite
> [Čišćenje](#clean-up) kada završite.

<!-- Separate callouts. -->

> Ova je lekcija usmjerena na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Napomena o hostiranoj krajnjoj točki:** To se odnosi na lokalni kod ovog tečaja
i alate, a ne na hostiranu krajnju točku Foundry Toolboxa. Ovaj primjer ne
potvrđuje koju reviziju MCP-a podržava ta krajnja točka. Pročitajte napomenu u
[lekciji 5.18](../README.md) prije nego što se oslonite na bilo kakvo `2026-07-28` ponašanje te
pratite napredak u [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Sadržaj

| Datoteka | Svrha |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | Hostirani agent na `http://localhost:8088`. Alate dobiva iz alatnog okvira s `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | Šalje agentu pitanje i pita vas prije pokretanja bilo kojeg alata za koji je potrebno odobrenje. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | Provjera odobrenja: koristi samo standardnu biblioteku pa ju je lako testirati. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | Izvanmrežni testovi provjere odobrenja. Azure nije potreban. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | Predložak za vaše postavke. Kopirajte ga u `.env`; nikad nemojte uvrstiti `.env`. |

## Preduvjeti

- Python 3.13 ili noviji.
- Pretplata na Azure, projekt Foundry, implementirani model za chat i
  alatni okvir. Za demonstraciju odobrenja označite jedan alat alatnog okvira
  `require_approval=always`. Pogledajte
  [Dohvatite krajnju točku alatnog okvira](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- sučelje naredbenog retka [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  prijavljen naredbom `az login`, s pristupom projektu.

## Postavljanje

Pokrenite ove naredbe iz ove `python` mape:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Uredite `.env` i postavite:

- `FOUNDRY_PROJECT_ENDPOINT`: krajnja točka vašeg projekta,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: naziv implementacije vašeg modela.
- `TOOLBOX_NAME`: naziv vašeg alatnog okvira. Agent koristi zadanu
  inačicu.
- Neobavezno `TOOLBOX_ENDPOINT`: postavite ga na krajnju točku s verzijom
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) kako biste odredili jednu
  inačicu. Ona ima prednost pred `TOOLBOX_NAME`.

## Pokrenite izvanmrežne testove

Ovi testovi provjeravaju pravila odobravanja bez Azurea:

```bash
python -m pytest -q
```

## Pokrenite agenta i pozivatelja

1. Pokrenite hostiranog agenta u jednom terminalu:

   ```bash
   python main.py
   ```

2. U drugom terminalu (s aktiviranim istim virtualnim okruženjem), postavite
   pitanje za koje je potreban vaš alat za odobravanje:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Kada agent zatraži alat za koji je potrebno odobrenje, pozivatelj prikazuje naziv alata
   i argumente te pita `Approve this MCP tool call? (y/N):`. Upišite `n`
   (ili pritisnite Enter) i potvrdite da se alat ne pokrene. Ponovno pokrenite pozivatelja
   i upišite `y` da biste dopustili pokretanje.

Ako proslijedite unos pozivatelju ili ga pokrenete bez terminala, odbit će svaki
zahtjev za odobrenje bez postavljanja pitanja. Pozivatelj nikad ne šalje `"store": false`,
jer hostu treba spremljeno stanje kako bi vaš odgovor povezao sa svojim zahtjevom. Pogledajte
[Odobravanje je odgovornost vašeg koda](../README.md#approval-is-your-codes-job).

## Čišćenje

1. Zaustavite agenta kombinacijom Ctrl+C, izbrišite `.env`, i
   deaktivirajte i izbrišite `.venv` ako vam više nije potrebno.
2. Izbrišite alatni okvir i sve druge resurse koje ste stvorili. Slijedite
   [Čišćenje po završetku](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->