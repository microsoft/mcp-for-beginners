# Politika gateway v Pythonu

> Tato lekce vychází z [specifikace MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spusťte policy gateway, MCP server a stub poskytovatele na loopbacku a potom
sledujte, jak hostitelský klient zrcadlí hlavičky, navyšuje rozsahy oprávnění, přenáší trasu a bezpečně opakuje
ztracený zápis. Nejprve si přečtěte [přehled lekce](../../README.md) nejprve.

## Předpoklady a nastavení

Použijte Python 3.13.17. V tomto adresáři:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V systému macOS/Linuxu aktivujte pomocí `source .venv/bin/activate` místo toho.
Jedinou připnutou závislostí je MCP SDK 2.3.0. Laboratoř také importuje `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`a `opentelemetry-api`které
tato verze SDK nainstaluje.

## Spuštění

```powershell
python -W error client.py
```

Klient spustí poskytovatele, MCP server a gateway na volných
portech loopbacku, provede jeden průchod a vypíše pět řádků JSON. Porovnejte je
s [očekávaným výstupem](../../README.md#run-the-lab).

Chcete-li stack nechat běžet, abyste mohli posílat vlastní požadavky, spusťte
`python gateway.py --port 8765`. Vypíše URL gateway a vydavatele laboratoře,
a poběží, dokud nestisknete Ctrl+C. V jiném terminálu v tomto adresáři vytvořte
token laboratoře pro tuto gateway:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

Odešlete jej jako `Authorization: Bearer <token>` s hlavičkami směrování, které
lekce popisuje. Gateway odmítne každý požadavek, který obsahuje `Origin` hlavičku,
proto použijte klienta mimo prohlížeč, například `curl`.

## Soubory

| Soubor | Obsah |
| --- | --- |
| `gateway.py` | Policy gateway, pomocný modul `running_stack()` a chyba zahozené odpovědi. |
| `server.py` | `MCPServer` s `get_forecast` a `book_slot`, idempotentní `BookingStore`a `ProviderStub`. |
| `client.py` | `HostClient`: zrcadlení hlaviček, omezené navýšení oprávnění, kontext trasování a bezpečné opakování. |
| `tokens.py` | Vydavatel laboratoře: tokeny HS256, hierarchie rozsahů, souhlas a výměna kódu s `iss`. |
| `tracing.py` | W3C `traceparent` parsování, filtrování baggage a protokol spanů v paměti. |
| `test_gateway.py` | 44 testů seskupených podle kritéria. |

## Ověření

```powershell
python -W error -m unittest -v test_gateway
```

Očekávejte 44 úspěšných testů. Probíhají offline a vážou se pouze k `127.0.0.1` a používají
dočasné porty. `python -m pytest -q` spouští stejné testy.

| Testovací třída | Kritérium |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, a verze protokolu odpovídají tělu; `tools/list` bez `Mcp-Name` projde. |
| `McpParamTests` | Platná `Region` anotace, neplatné anotace a neshody hlaviček/a těla. |
| `AuthorizationTests` | Selhání vydavatele, publika, vypršení platnosti a podpisu (401) jsou oddělená od selhání rozsahu (403); hlavičky nikdy neopravňují. |
| `StepUpTests` | Výzva, souhlas, sjednocení rozsahů, jeden pokus navíc, odmítnutí, omezené opakování a RFC 9207 `iss`. |
| `TraceTests` | Stejné ID trasování a odkazy na rodiče procházejí poskytovatelem; zachovává se `tracestate`, zahazují se citlivá data baggage. |
| `DroppedResponseTests` | Nové ID požadavku se stejným klíčem operace vytvoří jednu rezervaci. |
| `DemoTests` | `client.py` vypíše výstup popsaný v lekci. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->