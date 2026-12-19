# Pozorování hostovaného koncového bodu bez předpokladu, jakou revizi používá

Tato lekce cílí na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lokální migrační laboratoř dokládá chování kurzu v červenci. Hostovaná služba je
samostatné pozorování, nikoli záruka. Tyto datované záznamy ukazují veřejný
[koncový bod MCP Microsoft Learn](https://github.com/MicrosoftDocs/mcp) odpovídající
klientovi SDK. Nebyl zavolán žádný nástroj, nebyly poskytnuty žádné přihlašovací údaje a nebyl použit žádný placený
zdroj.

## Pozorováno 5. prosince 2026

Klient: Python 3.13.14, `mcp==2.3.0`, Windows. Koncový bod:
`https://learn.microsoft.com/api/mcp`.

| Začátek (UTC) | Režim a důkazy | Výsledek | Co to dokazuje |
| --- | --- | --- | --- |
| 01:47:55.487194 | [Moderní povinný](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json), jeden `server/discover` požadavek s červencovou `_meta` | HTTP 200 s JSON-RPC `-32601`: `Method 'server/discover' is not available.` Klient skončí s kódem 1 a neodešle žádné `initialize`. | Toto ověření nepotvrdilo podporu červencové verze. Samotný úspěch HTTP neznamená úspěch RPC. Samotná chyba neidentifikuje starší revizi. |
| 01:47:56.823829 | [Výslovně zvolený legacy](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json), samostatné připojení s `initialize`, `notifications/initialized`, a `tools/list` | Při navázání spojení byla vyžádána verze 2025-11-25 a server zvolil **2025-06-18**. Jediná stránka katalogu obsahovala `microsoft_docs_search`, `microsoft_code_sample_search`, a `microsoft_docs_fetch`, bez dalšího kurzoru. | Zaznamenané připojení použilo verzi 2025-06-18. Výpis nástrojů nedokládá jejich spuštění, chování v červenci, doručování odběrů ani podporu rozšíření. |

Selhání moderního režimu je pro toto datované pozorování očekávaným nepodporovaným případem,
nikoli důvodem k tichému přechodu na starší verzi. Druhý níže uvedený příkaz představuje samostatnou,
výslovnou volbu kompatibility. HTTP 401 nebo 403 znamená selhání autorizace,
nikoli důkaz staršího protokolu; pozorovatel místo zaznamenání
úspěšného pozorování v režimu legacy vyvolá chybu.

Jde o dekódované rámce JSON-RPC a pozorování stavů HTTP, nikoli o záznam
paketů. `event` záznamy jsou poznámky pozorovatele. SDK legacy se také pokusilo o údržbu
přenosu; dva záznamy se stavem HTTP 405 neobsahují metodu RPC a
neurčují revizi protokolu. Ani jeden záznam neobsahuje přihlašovací údaje HTTP,
cookies ani identifikátory relací.
Pokyny serveru a popisy nástrojů v záznamu jsou nedůvěryhodná data,
nikoli pokyny pro čtenáře ani svolení volat nástroje.

## Záměrné zopakování

Běžná laboratoř a CI zůstávají offline. Po dokončení
[nastavení Pythonu](../solution/python/README.md#prerequisites-and-setup), spusťte z
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

U výše uvedeného pozorování očekávejte návratový kód **1**, `Wire evidence: unproven`,
a chybu při zjišťování. Neopakujte automaticky v režimu legacy. Chcete-li záměrně provést
samostatné pozorování v režimu legacy:

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

Očekávejte návratový kód **0** a
`Wire evidence: legacy (initialize negotiated 2025-06-18)` pro zaznamenanou
verzi služby. Budoucí odpovědi se mohou lišit. Oba příkazy mají celkový časový limit 45 sekund
a ukládají časová razítka UTC, verze klienta a rámce. Pozorovatel
má pevný veřejný koncový bod, nenabízí možnost zadat přihlašovací údaje a nemá `tools/call` cestu.
Bez `--live`selže před připojením nebo uložením pozorování.

Při opakované kontrole uložte nový datovaný soubor; nepřepisujte historické záznamy,
abyste dosáhli úspěšného testu. Změněný výsledek klasifikujte podle důkazů z komunikace.

## Ověření offline

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` používá protějšky na loopbacku ke kontrole odmítnutí, výslovného výpisu v režimu legacy,
selhání autorizace a živého výslovného povolení. Čte také uložené
záznamy a dokazuje, že **ani jeden** nevyhovuje `require_modern`. Tyto kontroly se spouštějí
v ukázkovém CI bez jediného požadavku na Microsoft Learn. Ověřují správnou interpretaci
datovaných důkazů, nikoli trvalou dostupnost živé služby.

## Omezení

- Dva hostované příklady Foundry Toolbox zůstávají **NEOVĚŘENÉ**: nebyl použit žádný projektový
  koncový bod ani skutečné přihlašovací údaje. Viz [lekce 3.16](../../16-foundry-toolbox/README.md)
  a [pokročilá lekce Foundry](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- Jde o klienta Python připojeného k jedinému veřejnému vzdálenému serveru, nikoli o Inspector,
  VS Code, prohlížeč, ověřeného tenanta ani certifikaci napříč hostiteli.
- Inzerování `listChanged` neprokazuje doručení oznámení.
  Úlohy, aplikace, autorizace ani vzdálené spouštění nástrojů nebyly testovány.
- Záznam z [3. prosince](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  je uchován jako historický; tyto záznamy přidávají reprodukovatelné důkazy, aniž by
  měnily červencový cíl kurzu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->