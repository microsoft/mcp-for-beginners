# Důkazy ověření

Tato lekce cílí na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Datum ověření: **2026-12-03 UTC**. Prostředí: Windows x64, izolované
**CPython 3.13.17** virtuální prostředí, oficiální **mcp 2.3.0**.

## Zopakování kontrol

V `11-MCPServerHandsOnLabs/solution`použijte:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

Virtuální prostředí bylo vytvořeno pomocí vybraného interpretu CPython 3.13.17
Závislosti se úspěšně nainstalovaly pomocí běžného pipu a
ověřování certifikátů poté, co selhalo TLS navázání spojení pro stahování balíčků v uv.
Nebyly použity žádné globální balíčky ani příznaky pro obcházení TLS.

## Zjištěné důkazy

| Kontrola | Výsledek a omezení |
| --- | --- |
| Obnovení závislostí | PROŠLO v novém izolovaném prostředí s připnutými požadavky |
| Výchozí sada pytest | PROŠLO: **39 prošlo, 1 přeskočeno**, s varováními považovanými za chyby (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`); nezůstala žádná varování o zastarávání SDK |
| Konzistence závislostí | PROŠLO: `python -m pip check` nehlásí žádné nefunkční požadavky |
| Kompilace Pythonu | PROŠLO: zdrojový kód za běhu i testy se zkompilují |
| Kontrola Markdownu | PROŠLO: markdownlint-cli2 0.24.2, 17 souborů Markdown, žádné problémy; dlouhé řádky tabulek/s kódem jsou vyňaty konfigurací s omezeným rozsahem tohoto modulu |
| Příklady PowerShellu | PROŠLO: všechny bloky PowerShellu byly analyzovány nativním analyzátorem PowerShellu; externí příkazy nebyly spuštěny jen proto, že jejich syntaxe je správná |
| Směrování nástrojů oficiálního SDK | PROŠLO pro všech pět nástrojů, oba režimy vyhledávání, ověření, zamítnutá úložiště, zrušení a případy chyb závislostí; explicitní zjišťování přes wire ověřuje/přijetí odpovědi serveru a kontrolu vybrané verze |
| JSON-RPC přes stdio | PROŠLO: zjišťování, požadované typy výsledků, chyba nepodporované verze `-32022`, chyba chybějícího prostředku `-32602`, MRTR, protokolování operátora na stderr a žádné oznámení protokolu pro log ani tehdy, když je zadáno `logLevel` is supplied |
| Hranice databáze | PROŠLO s vloženým fondem připojení: kontext tenanta omezený na transakci, vázané hodnoty SQL, vrácení zpět/uvolnění při chybách a zrušení |
| Hranice poskytovatele | PROŠLO se skutečným klientem HTTP a vloženým transportem: nasazení, rozsah, tělo požadavku, ověření vektorů a redigovaná chybová hlášení |
| Příklady dokumentace | Úryvky zdrojového kódu Pythonu a SQL/kontrola syntaxe konfigurace/a tvaru se spouštějí ve výchozí sadě pytest; nejde o spuštění vůči externím službám |
| Inspector 2.17.0 | PROŠLO: moderní `tools/list` a `tools/call` pro všech pět nástrojů vůči skutečnému směrovači aplikace stdio s externími závislostmi nahrazenými pouze v testech/s externími závislostmi nahrazenými pouze v testech |

Inspector byl sestaven ze zdrojového kódu oficiálního vydání 2.17.0 v
`2069a1a4d8c777360621f4c90c04017012bd5fae`, pomocí Node.js **26.14.0**.
Jde o **důkaz interoperability sestavení ze zdrojového kódu**, nikoli o tvrzení, že byl nainstalován
publikovaný artefakt npm. Příkaz CLI použil interpret Pythonu aplikace a
a
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`, a
`--connect-timeout 15000`Každý nástroj byl následně zavolán s `--method tools/call`,
jeho `--tool-name`a výslovným `--tool-args-json`.

SDK označuje pomocnou funkci pro oznámení logu jako zastaralou (SEP-2577). Aplikace
už ji nevolá: nástroj reportuje sanitizovaný počet řádků protokolu
prostřednictvím modulu `logging` jazyka Python do stderr. Před touto změnou sada
vypisovala čtyři `MCPDeprecationWarning` zprávy z volání pomocné funkce; nyní při
považování varování za chyby úspěšně prochází. Test wire rozhraní stdio ověřuje
že se neodesílá žádné `notifications/message` ani když požadavek obsahuje
`io.modelcontextprotocol/logLevel`, že se řádek objeví na stderr a že nedochází k trvalé změně úrovně protokolování.
trvalá změna úrovně protokolování.

### Opakované ověření změny protokolování dne 2026-12-04

Sada byla znovu spuštěna dne 2026-12-04 UTC s CPythonem 3.13.17 a připnutým
`mcp 2.3.0`. `httpx2` se vyřešilo na **2.16.2** místo připnuté verze
**2.17.0**: dostupný index balíčků končil verzí 2.16.2 a hostitel souboru na PyPI
z tohoto počítače selhal při navazování TLS spojení. `mcp 2.3.0` vyžaduje pouze
`httpx2>=2.10.0`, ale přesně připnutá verze **2.17.0 zde NENÍ OVĚŘENA** . Nebyly použity
příznaky pro obcházení TLS ani globální instalace. Inspector nebyl **znovu** spuštěn kvůli
této změně protokolování; výše uvedený důkaz pro Inspector pochází z doby před ní.

## Regrese zjišťování v režimu fixed

SDK 2.3.0 přednačítá syntetické zjišťování pro `Client(mode="2026-07-28")`;
`session.discover()` a může je vrátit bez odeslání požadavku. Ukázka a
testy protokolu nyní volají `send_discover("2026-07-28")`, ověřují nezpracovanou odpověď
jako `DiscoverResult`, přijímají ji a kontrolují `session.protocol_version`.

Nový regresní test vstupního bodu ukázky selhal s původním klientem:
nezaznamenal žádný požadavek na zjišťování. S opraveným klientem test prochází přes
skutečné směrování SDK. Zaměřené kontroly protokolu, stdio a dokumentace skončily výsledkem
**24 prošlo** (v té době se čtyřmi varováními pomocné funkce pro logování SDK, která byla mezitím odstraněna):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

Celá sada byla znovu spuštěna s výše uvedeným výsledkem. Dřívější důkazy pro Inspector
zůstávají nezávislé; Inspector nebyl kvůli této opravě klienta Pythonu znovu spuštěn.

## Výslovně neověřeno

- **Živý PostgreSQL/pgvector/RLS:** není nakonfigurována žádná testovací databáze s připravenými daty.
  `test_live_database.py` výslovně přeskočí bez `TEST_DATABASE_URL`.
  Mocky a analyzátor SQL se nepovažují za důkaz funkčnosti RLS.
- **Foundry:** žádný živý koncový bod, nasazení ani přihlašovací údaje Azure; skutečné ingestování,
  autorizace poskytovatele, kvalita podobnosti, latence a chování při dosažení kvót nejsou ověřeny.
- **VS Code:** žádná interakce s desktopovou aplikací ani přesný test interoperability s verzí hostitele.
- **Kontejnery:** nebylo provedeno sestavení Dockeru/ani běh základního obrazu/ani ověření platformy.
- **Cloud:** žádné nasazení Azure ani test brány/serveru HTTP autorizace,
  převzetí služeb při selhání PostgreSQL HA/ani potvrzení v Application Insights či měření nákladů na cloud.
- **Zátěž/zálohování:** žádný benchmark v produkčním měřítku ani živý test obnovení/ze zálohy.

Jde o externí akceptační cvičení s jasnými předpoklady, nikoli o důvod
ponechat spustitelnou aplikaci MCP na starším protokolu. Mapa
[zdrojového kódu lekce/zdrojového kódu](../README.md) rozlišuje implementaci od řízené práce
operátora.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->