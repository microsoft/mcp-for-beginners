# Lekce 3: Vytvoření a ladění serveru s předpovědí počasí

Publikujte typovaný nástroj, zdroj a prompt pro počasí pomocí MCP SDK **2.3.0**,
a poté prozkoumejte jejich chování přes stdio a Streamable HTTP.
Tato lekce odpovídá specifikaci [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Úroveň:** Středně pokročilá. **Doba:** 45–90 minut, bez započítání instalace, stahování
a zřizování cloudových prostředků.

## Cíle výuky

- Definovat omezení vstupů a strukturované výstupy nástrojů.
- Rozlišovat chyby při vykonávání nástroje od chyb protokolu JSON-RPC.
- Zpřístupnit zdroj a prompt vedle nástroje.
- Ladit server používající aktuální protokol bez staršího navázání spojení.
- Připojit kompatibilního desktopového hostitele, aniž byste předpokládali existenci vygenerovaných souborů Toolkit.

## Předpoklady

Dokončete [Lekci 2](../lab2/README.md). Použijte CPython **3.13.17**, volitelně
debugpy **1.8.22**, a volitelně Inspector **2.18.0** s Node.js **26.14.0 LTS**.
Všechny instalační/a spouštěcí příkazy najdete v souboru [README ukázky počasí](code/weather_mcp/README.md).

## Prozkoumejte server

Prvek MCP typu **nástroj** provádí operaci, zatímco **zdroj** poskytuje data identifikovaná pomocí
URI a **prompt** je opakovaně použitelná šablona zprávy. Schéma popisuje
pole a omezení, která si klient může prohlédnout před zavoláním nástroje.

Otevřete [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` je vysokoúrovňová třída serveru v SDK 2.x; nahrazuje název z verze 1.x
`FastMCP` název. Funkce `get_weather` přijímá omezenou, neprázdnou hodnotu
lokality a vrací model Pydantic. SDK generuje vstupní i `Weather` výstupní schémata a vytváří
Výsledkem nástroje jsou deterministická výuková data, nikoli náhodná předpověď počasí. `structuredContent`.

Jeho pole
uvádí, že výsledek nepředstavuje aktuální počasí. Prázdná lokalita nebo lokalita obsahující jen bílé znaky `source` vyvolá chybu; chyba se nevrací jako úspěšný řetězec.
Zdroj

popisuje toto omezení. Prompt žádá model, aby ho výslovně uvedl. Pomocí Inspectoru vypište a zavolejte všechny tři typy schopností; `weather://guide` nezaměňujte šablonu promptu za pokyn k automatickému spuštění `weather_report`
nástroje.
Spuštění a připojení
Postupujte podle

## pokynů k nastavení ukázky

Vstupní bod podporuje [a](code/weather_mcp/README.md#install-and-run).
alias. `stdio`, `http`HTTP naslouchá na adrese `streamable-http` s výslovnými kontrolami hlaviček Host
a Origin, `http://127.0.0.1:3001/mcp`odpověďmi JSON a bezstavovými požadavky./V nástroji Toolkit Agent Builder používajícím aktuální protokol přidejte tento koncový bod jako vlastní server MCP přes
Streamable HTTP a vyberte dostupné nasazení modelu. Zeptejte se:

Ověřte, že odpověď uvádí, že jde o syntetická data.
Pokud nemáte schválené nasazení, přeskočte Agent Builder a použijte
`What does the Seattle weather fixture say, and is it a live forecast?`
Inspector nebo automatizované testy níže. Ukázka neposkytuje

automatický profil spuštění Agent Builderu.
Ladění a ověřování
Použijte

## nastavení zdroje Inspectoru a příkazy CLI

Vyhledejte server, vypište nástroje, [zdroje](../inspector/README.md).
a prompty, zavolejte/, přečtěte/a načtěte `get_weather`s argumentem lokality.
`weather://guide`Prohlédněte si strukturovaný obsah nástroje a dostupné nápovědy k mezipaměti. Rozhraní CLI Inspectoru `weather_report` může vynechat obálku přenosu
Pro Seattle očekávejte
a `resultType: "complete"`.
která označuje výsledek jako výuková ukázková data. Stejné hodnoty nejsou `temperature_c` 21, `condition` `Sunny`předpovědí pro žádné město. `source`
Pokyny k ladění ukázky
spouštějí debugpy pouze na rozhraní loopback. Nastavte zarážku v

, připojte [VS Code a zavolejte jej z klienta. Spuštění procesu ladicího programu není](code/weather_mcp/README.md#debug-and-test)
důkazem, že se připojil vizuální hostitel. `get_weather`Ve validačním prostředí v kořenovém adresáři modulu spusťte:
Jde o skutečné trasy SDK, nikoli pouze o volání funkce Pythonu. Testy pokrývají
aktuální metadata a směrovací hlavičky, zdroje

a prompty, neplatné vstupy,

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

chybu při chybějícím zdroji
a nezávislé požadavky HTTP bez/inicializace nebo ID relace.
Kontrola a řešení potíží `-32602`Proč zpřístupnit nástroj i zdroj? Nástroj vrací strukturované
pozorování pro danou lokalitu; zdroj vysvětluje, jak ho interpretovat. Prompt

## je šablona a sám o sobě nástroj nevolá. Prázdná lokalita znamená

chybu, nikoli předpověď.
Pokud je port HTTP obsazený nebo se Inspector nemůže připojit, zastavte druhý naslouchající proces
a zkontrolujte adresu URL a přenos v
pokynech k řešení potíží v ukázce

Prozkoumali jste všechny tři typy schopností i jejich omezení. Vraťte se k
předchozí lekci: Lekce 2
[nebo pokračujte na](code/weather_mcp/README.md#troubleshooting).

Lekci 4: Automatizace vývojového pracovního postupu
[Lekce 4: Automatizace vývojového pracovního postupu](../lab2/README.md)Lekci 4: Automatizace vývojového pracovního postupu
[Lekci 4: Automatizace vývojového pracovního postupu](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->