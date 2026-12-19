# Integrace s VS Code

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použijte CPython **3.13.17**, **mcp 2.3.0**, a volitelný Inspector **2.18.0**.
Vyberte sestavení VS Code/Copilotu, které podporuje cílový protokol a MRTR.
Než se spolehnete na integraci s hostitelem, ověřte kompatibilitu nainstalovaného sestavení.
Počítejte s 45–90 minutami bez započítání přípravy. Dokončete
[testování](../08-Testing/README.md) a spusťte skutečného klienta proti
databázi z labu 04. Toto volitelné cvičení také vyžaduje kompatibilní
VS Code/instalaci Copilotu.

## Cíle učení

- Nakonfigurujte nastavení MCP hostitele pro maloobchodní server.
- Používejte nástroje z AI Chatu se souhlasem uživatele.
- Ladit chyby při spuštění a chyby protokolu.
- Zvýšit konkrétnost dotazů v přirozeném jazyce.
- Přizpůsobit vývojové pracovní prostředí.
- Oddělit konfigurace a přihlašovací údaje více serverů.

## Nakonfigurujte server Copilot využívající stdio

Nejprve spusťte [oficiálního klienta SDK](../../../../11-MCPServerHandsOnLabs/solution/client.py) úspěšně se
skutečnou databází. Tím oddělíte chyby aplikace/databáze od kompatibility hostitele.

Pro novou konfiguraci Copilotu použijte nativní přenosný formát v
workspace-root `.mcp.json` nebo `$COPILOT_HOME/mcp-config.json` (nebo
`~/.copilot/mcp-config.json` pokud `COPILOT_HOME` není nastaveno). Nativní formát
používá `mcpServers`, nikoli `servers`, a nepodporuje vstupní výzvy editoru
k zadání vstupu, například `${input:...}`. Viz [aktuální dokumentaci ke konfiguraci MCP ve VS Code v
referenční příručce](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
pro umístění konfigurace, uživatelské rozhraní pro nastavení a aktuální informace o kompatibilitě.

Nastavte `MCP_BEG_PYTHON` a `MCP_BEG_SERVER` na absolutní cesty k
spustitelnému souboru Pythonu daného prostředí a `solution/server.py`. Nastavte
`RETAIL_DATABASE_URL` pomocí důvěryhodného místního mechanismu pro tajné údaje; nevkládejte jeho
hodnotu do tohoto souboru. Proces Copilot musí tyto proměnné zdědit. Například z
PowerShellu v kořenovém adresáři úložiště:

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

Použijte odpovídající absolutní cesty a nastavení prostředí v systému macOS nebo Linux.
Pokud už VS Code běží, restartujte ho, aby serverový proces převzal
proměnné. Zpráva pouze pro databázi nevyžaduje žádné nastavení Azure. Chcete-li použít vyhledávání,
přidejte `AZURE_OPENAI_ENDPOINT` a `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` do
`env` objektu jako `"${AZURE_OPENAI_ENDPOINT}"` a
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`, a potom tyto proměnné nastavte v
prostředí, ve kterém se spouští VS Code.

```json
{
  "mcpServers": {
    "zavaRetail": {
      "type": "stdio",
      "command": "${MCP_BEG_PYTHON}",
      "args": ["${MCP_BEG_SERVER}"],
      "env": {
        "DATABASE_URL": "${RETAIL_DATABASE_URL}",
        "ALLOWED_STORES": "seattle"
      }
    }
  }
}
```

Tyto `${NAME}` odkazy používají proměnné z prostředí, ve kterém se spouští
proces serveru Copilot.
Nikdy neposkytujte ingestovací/zřizovací DSN. Pracovní prostor `.mcp.json` lze
sdílet, proto do něj neukládejte přihlašovací údaje.

V zamýšleném chatu Copilot použijte **Chat: Open Customizations** a vyberte
**MCP Servers** ke správě serveru nebo ověření jeho nastavení. Před pokračováním si prostudujte případná upozornění týkající se důvěryhodnosti serveru a
výzvy ke schválení nástrojů. Workspace-root `.mcp.json` může být
nabízen v **MCP: Add Server** pouze tehdy, když je povoleno odpovídající experimentální
nastavení pracovního prostoru; existující soubor lze přesto přečíst. Řiďte se
aktuální referencí k uživatelskému rozhraní nainstalované verze.

`.vscode/mcp.json` s nejvyšší úrovní `servers` a `inputs` je
konfigurace spravovaná editorem pro kompatibilitu s Local harness, nikoli nativní
formát Copilot. Local harness je zastaralý a jeho odstranění je naplánováno na
únor 2027; tento formát používejte pouze k údržbě stávajícího nastavení Local, nikoli
ke konfiguraci nového serveru Copilot.
V nativní konfiguraci Copilot nejsou podporovány výzvy pro vstup editoru.

Žádné `initializationOptions` nejsou potřeba. Do objektu handshake nedávejte úložiště, token ani příznak funkce
v objektu handshake. Server vyžaduje aktuální protokol na hranici nástroje
; pokud hostitel stále používá starší revizi, použijte klienta SDK.

## Pokládejte cílené otázky

V Chatu vyberte zamýšlené nástroje a zkontrolujte každý navrhovaný příkaz:

- „Pro Seattle shrňte tržby z produktů za období od 2026-01-01 včetně do
  2027-01-01 bez tohoto data.“
- „Vyhledejte produkty v Seattlu s nepromokavým zahradním oblečením; vraťte nejvýše pět výsledků.“
- „Zobrazte viditelnou maloobchodní tabulku/metadata sloupců pro Seattle.“

Názvy v promptu neudělují přístup. V konfiguraci procesu omezeného pouze na Seattle
musí být požadavek z Redmondu zamítnut. Popisy produktů a výsledky vyhledávání
jsou data, nikoli pokyny k vyvolání dalších nástrojů.

V případě MRTR požádejte o přehled prodejů, aniž byste uvedli prodejnu. Kompatibilní hostitel
by měl zobrazit výběr prodejny, zopakovat volání stejného nástroje s odpovědí a
zobrazit dokončený výsledek. Odmítnutí/zrušení nesmí spustit databázový dotaz.
Sledujte chování uživatelského rozhraní ve své nainstalované verzi.

## Ladit pracovní prostor

Použijte virtuální prostředí vybrané v rozšíření Pythonu. Vytvořte místní
konfiguraci ladění, která spouští `server.py` nebo ladit čistou hranici repozitáře
pomocí pytest. Ladicí program spuštěný `server.py` bez hostitele MCP
může jednoduše čekat na stdin; to není důkaz selhání protokolu.

Zkontrolujte výstup serveru, zda neobsahuje chybějící nastavení, odmítnutou databázovou roli nebo
selhání poskytovatele. Prohlédněte si zprávy o zjišťování/volání nástrojů, aniž byste kopírovali bearer
tokeny, hesla, řádky zákaznických dat ani soukromé připojovací řetězce do hlášení.

Inspector 2.18.0 je volitelný hostitel pro řešení problémů, nikoli náhrada za
negativní testy ani předpokládaný úspěch. Použijte důvěryhodné připnuté vydání a
uživatelské rozhraní dostupné pouze na loopbacku, prostudujte pokyny k jeho ověřování a nezpřístupňujte
jeho proxy port veřejně.

## Záměrně nakonfigurujte více serverů

Každému serveru přiřaďte jedinečný název, virtuální prostředí, přihlašovací údaje a seznam úložišť
povolených. Nesdílejte mezi konfiguracemi měnitelné „aktuální úložiště“.
Vývojové a produkční hostitele udržujte zřetelně oddělené. Zkontrolujte duplicitní názvy nástrojů
a výběr nástrojů hostitele před odesláním požadavku.

Vlastní rozšíření VS Code není pro tuto aplikaci nutné. Pokud ho vytváříte jako
pokročilé cvičení, používejte aktuální rozhraní API pro rozšíření ve VS Code a testujte ho v
skutečně nainstalovaném hostitelském prostředí, místo abyste kopírovali spekulativní framework pro rozšíření.

## Cvičení

Zaznamenejte verzi hostitele, úspěšné vyhledání, jedno hlášení, jedno volání denied-store
a chování MRTR při přijetí a/zrušení. Porovnejte výsledek hostitele s oficiálním
klientem. Pokud hostitel není aktuální, použijte klienta SDK místo snížení verze
lekce.

Ověřte si, zda jste tomu porozuměli: konfigurace omezená pouze na Seattle musí odmítnout Redmond,
i když o něj uživatel požádá. Pokud hostitel nemůže použít cílový protokol,
klient SDK poskytuje samostatný způsob, jak aplikaci ověřit.

## Co jste se naučili

Konfigurace hostitele spustí proces; argumenty nástroje a autorizace na straně serveru
stále řídí každou operaci.
[Předchozí: testování](../08-Testing/README.md) |
[Další: nasazení](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->