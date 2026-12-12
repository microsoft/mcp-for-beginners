# Zásady brány v Pythone

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spustite bránu zásad, server MCP a stub poskytovateľa na loopbacke a potom
sledujte, ako hostiteľský klient zrkadlí hlavičky, rozširuje rozsahy oprávnení, prenáša trasu a bezpečne opakuje
stratený zápis. Najprv si prečítajte [prehľad lekcie](../../README.md) .

## Predpoklady a nastavenie

Použite Python 3.13.17. V tomto adresári:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V systéme macOS/v systéme Linux aktivujte pomocou `source .venv/bin/activate` namiesto toho.
Jedinou pripnutou závislosťou je MCP SDK 2.3.0. Laboratórium tiež importuje `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`, a `opentelemetry-api`, ktoré
táto verzia SDK nainštaluje.

## Spustenie

```powershell
python -W error client.py
```

Klient spustí poskytovateľa, server MCP a bránu na voľných
portoch loopbacku, vykoná jeden postup a vypíše päť riadkov JSON. Porovnajte ich
s [očakávaným výstupom](../../README.md#run-the-lab).

Ak chcete nechať celý stack spustený a posielať vlastné požiadavky, spustite
`python gateway.py --port 8765`. Vypíše URL brány a vydavateľa laboratórnych tokenov,
a beží, kým nestlačíte Ctrl+C. V inom termináli v tomto adresári vytvorte
laboratórny token pre túto bránu:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

Pošlite ho ako `Authorization: Bearer <token>` spolu so smerovacími hlavičkami opísanými v
lekcii. Brána odmietne každú požiadavku, ktorá obsahuje `Origin` hlavičku,
preto použite klienta mimo prehliadača, napríklad `curl`.

## Súbory

| Súbor | Obsah |
| --- | --- |
| `gateway.py` | Brána zásad, jej `running_stack()` pomocník a chyba zahodenia odpovede. |
| `server.py` | `MCPServer` s `get_forecast` a `book_slot`, idempotentným `BookingStore`, a `ProviderStub`. |
| `client.py` | `HostClient`: zrkadlenie hlavičiek, ohraničené rozšírenie oprávnení, kontext trasovania a bezpečné opakovanie. |
| `tokens.py` | Vydavateľ laboratórnych tokenov: tokeny HS256, hierarchia rozsahov oprávnení, súhlas a výmena kódu pomocou `iss`. |
| `tracing.py` | W3C `traceparent` spracovanie, filtrovanie baggage a protokolovanie spanov v pamäti. |
| `test_gateway.py` | 44 testov zoskupených podľa kritéria. |

## Overenie

```powershell
python -W error -m unittest -v test_gateway
```

Očakávajte 44 úspešných testov. Sú offline a viažu sa iba na `127.0.0.1` na
dočasných portoch. `python -m pytest -q` spúšťa tie isté testy.

| Testovacia trieda | Kritérium |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, a verzia protokolu zodpovedajú telu; `tools/list` bez `Mcp-Name` prejde. |
| `McpParamTests` | Platná `Region` anotácia, neplatné anotácie a nesúlad hlavičky/a tela. |
| `AuthorizationTests` | Zlyhania vydavateľa, publika, platnosti a podpisu (401) sú oddelené od zlyhaní rozsahov oprávnení (403); hlavičky nikdy neudeľujú oprávnenia. |
| `StepUpTests` | Výzva, súhlas, zjednotenie rozsahov oprávnení, jeden opakovaný pokus, odmietnutie, obmedzený počet opakovaní a RFC 9207 `iss`. |
| `TraceTests` | Rovnaké ID trasovania a nadradené odkazy cez poskytovateľa, pričom sa zachováva `tracestate`, citlivé baggage sa zahadzuje. |
| `DroppedResponseTests` | Nové ID požiadavky s rovnakým kľúčom operácie vytvorí jednu rezerváciu. |
| `DemoTests` | `client.py` vypíše výstup zdokumentovaný v lekcii. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->