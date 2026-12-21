# Ověření ukázek Pythonu v modulu 03

Tato lekce cílí na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použijte CPython **3.13.17** a MCP Python SDK **2.3.0**.

## Co se naučíte

Tuto volitelnou příručku pro pokročilé použijte společně s lekcí
[Testování a ladění](../../08-testing/README.md).
Je součástí odhadu 45–90 minut pro tuto lekci, bez času na nastavení.
Spustíte kontroly ukázek Pythonu a rozlišíte skutečný provoz MCP od
simulovaných odpovědí poskytovatele.

## Předpoklady

Dokončete lekci [První server v Pythonu](../../01-first-server/solution/python/README.md)
a přečtěte si [Modul 02](../../../02-Security/README.md) před příklady autorizace
. Připomenutí klientů, nástrojů a přenosů najdete v části
[Základní koncepty](../../../01-CoreConcepts/README.md). Začněte v kořenovém adresáři repozitáře s aktivním virtuálním prostředím z lekce o prvním serveru. Spuštěním
ověřte
`python --version` interpret.

## Jak kontroly fungují

Testovací *fixture* připraví test a po něm provede úklid. Tyto fixture spouštějí
servery na místním počítači a generují dočasné podpisové klíče. Poskytovatel
modelu je simulovaný; požadavky na servery MCP jsou skutečné. Nepotřebujete
cloudový účet ani přístupový token.

## Spuštění testovací sady

### Krok 1: Instalace testovacích balíčků

V aktivním prostředí spusťte:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### Krok 2: Spuštění obou sad testů

Předejte pytestu oba adresáře, abyste zkontrolovali ukázky i kalkulačku:

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Úspěšné spuštění končí výpisem pytestu s počtem `passed` testů a bez chyb. Pokud
pytest nedokáže importovat balíček, pomocí `python -m pip --version` zkontrolujte
prostředí a pak zopakujte krok 1. Pokud test selže, spusťte znovu krok 2 s
`-x` a zastavte se při první chybě, abyste zjistili její název.

## Pokrytí podle kořenového adresáře ukázky

Všechny níže uvedené cesty jsou relativní k `03-GettingStarted`. Terminologii tokenů
(JWT a veřejné klíče používané k jeho ověření), viz
[Jednoduchá autentizace](../../11-simple-auth/README.md).
MRTR znamená [požadavek s více obousměrnými výměnami][mrtr]:
server může požádat klienta o další vstup.

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| Kořenový adresář ukázky | Pokrytí |
| --- | --- |
| `01-first-server/solution/python` | Zjišťování, oba nástroje a šablona |
| `02-client/solution/python` | Klient spuštěný mimo vlastní adresář; volitelné vyhledání kódu přes stdio |
| `03-llm-client/solution/python` | Výsledek nástroje vrácený simulovanému modelu |
| `05-stdio-server/solution/python` | Čtyři nástroje a neplatné argumenty |
| `06-http-streaming/solution/python` | Průběh, směrování a hlavičky HTTP |
| `10-advanced/code/python` | Definice nástrojů, validace a klient |
| `11-simple-auth/code/basic/python` | Ověření tokenu a `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | Podepisování tokenu; bez serveru MCP |
| `11-simple-auth/solution/python` | Ověření tokenu a `Admin.Write` |
| `16-foundry-toolbox/python` | Hlavička Bearer, výpis nástrojů a metadata schválení vůči místní náhradní službě; bez Azure |
| `samples/python` | Nástroje kalkulačky, dělení nulou a klient |

Některé příklady sdílejí pomocné funkce: obě ukázky autentizace používají stejné
kontroly tokenů.
Spusťte v kroku 2 obě cesty, abyste procvičili sdílený kód i
kalkulačku. Testovací sada také zkompiluje vybrané úryvky Pythonu z lekcí
a offline spustí příklad testování a kalkulačku Toolkit.

## Kontroly protokolu a zabezpečení

Při zjišťování se serveru položí dotaz, co podporuje. Klienti připnou `mode="2026-07-28"`,
odešlou skutečný `server/discover` s
`client.session.send_discover("2026-07-28")`a ověří `DiscoverResult`a
použijí. V tomto SDK samotné volání `session.discover()` vrátí syntetický
výsledek uložený v mezipaměti připnutým režimem. Automatický návrat ke staršímu protokolu ani
syntetický výsledek nejsou důkazem podpory moderního protokolu.
Další testy přímo kontrolují zprávy. Ověřují typ výsledku,
zda lze výsledky znovu použít, zda opakované seznamy nástrojů zůstávají ve
stejném pořadí a zda nepodporovaná verze vrací `-32022`.
Testy procvičují nástroje, zdroje a šablony zdrojů. Tyto
servery nenabízejí prompty.

Kontroly HTTP vyžadují požadavky POST se shodnými metadaty verze,/metody/a názvu a bez
starší inicializace, hlaviček relace nebo samostatného datového proudu GET.
Testy autorizace rozlišují chybějící nebo neplatné přihlašovací údaje (401)
od údajů bez oprávnění k dané operaci (403). Kontrolují také
podpisy, platnost a vydavatele i zamýšleného příjemce tokenu.
Testy MRTR používají [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py), testovací server
elicitation namísto odstraněných příkladů Sampling. Procvičují
skutečná volání přes stdio a HTTP, schválení,/zamítnutí,/zrušení, pozměnění, vypršení platnosti,
změněné argumenty, odmítnutí pokračování mezi nástroji a mezi volajícími
a totožné opakované požadavky. Test ověření autentizovaného subjektu stále používá skutečný
ověřovač JWT z řešení autentizace.

## Omezení

Testovací sada neověřuje skutečného poskytovatele modelu, přihlášení ani nasazení.
Testovací fixture uchovává záznamy v paměti; po restartu se data ztratí.
Zapečetěný stav nezabrání tomu, aby totožné opakování vytvořilo další
záznam. Změny v produkčním prostředí vyžadují trvalou idempotenci vázanou na volajícího a
autorizaci pro jednotlivé operace. Fixture není ukázkou nasazení.

Další informace: [oficiální testování SDK](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
a [autorizace](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Ověřte si porozumění

Pokud test klienta modelu projde, jakou cestu ověřil? Simulovaný model
může požádat o nástroj a získat jeho výsledek prostřednictvím skutečného klienta MCP a
serveru. Test neověřil váš živý účet u poskytovatele.

## Shrnutí a další krok

Pomocí místních kontrol můžete procvičit nástroje, přenosy a autorizaci
bez odesílání dat poskytovateli. Vraťte se k části
[Testování a ladění](../../08-testing/README.md) a navrhněte si vlastní kontrolu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->