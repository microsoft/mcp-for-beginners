# Používání serverů MCP v aplikaci GitHub Copilot

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Předchozí:** [Přehled modulu 12](../README.md)

**Úroveň:** Středně pokročilá. **Čas:** 45–90 minut, bez započítání instalace,
stahování závislostí a zřizování cloudových prostředků.

Připojte server dokumentace a místní kalkulačku k
[aplikaci GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Aplikace je **hostitelem**: její klient MCP se připojuje ke každému serveru a zpřístupňuje vybrané
nástroje agentovi. Jeden **nástroj** je operace, kterou server nabízí, například
sčítání dvou čísel. Samotný prompt nedokazuje, že byl nástroj spuštěn; zkontrolujte
volání nástroje a jeho výsledek.

Cvičení využívají dva způsoby komunikace, kterým se říká **transporty**. HTTP se připojuje
k síťovému koncovému bodu neboli URL. U **stdio**, aplikace spustí místní server
proces a vyměňuje si zprávy prostřednictvím standardního vstupu a výstupu.

## Cíle učení

- Najděte a spravujte servery MCP v aplikaci.
- Připojte hostovaný server dokumentace a zkontrolujte výsledky jeho nástrojů.
- Zaregistrujte místní server stdio se spustitelným souborem a argumenty.
- Rozlišujte nastavení přenosu, ověřování a kompatibilitu protokolu.

## Než začnete

Potřebujete [aplikaci GitHub Copilot](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
přihlášený účet s oprávněním ji používat a oprávnění přidávat servery MCP.
Cvičení Microsoft Learn vyžaduje přístup k internetu. Cvičení s kalkulačkou
vyžaduje místní relaci, klon tohoto repozitáře a CPython 3.13.17.
Cloudové prostředky a klíče API nejsou potřeba.

Pro místní cvičení vytvořte virtuální prostředí a nainstalujte
[závislosti ukázkové aplikace kalkulačky](../../03-GettingStarted/samples/python/README.md).
Aplikace nemusí zdědit aktivované prostředí terminálu ani pracovní
adresář, proto si zaznamenejte absolutní cesty k jejímu spustitelnému souboru Pythonu a k
`mcp_calculator_server.py`.

Postup vychází z pokynů pro [přizpůsobení aplikace](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Snímky obrazovky zobrazují starší rozložení. Aktuální rozhraní aplikace a její připojení
k těmto serverům zde nebyly otestovány, takže popisky a výzvy se mohou lišit.
Pokud vám v tom brání zásady organizace, požádejte správce.

## Krok 1: Najděte ovládací prvky MCP

1. V postranním panelu aplikace vyberte **Přizpůsobit**, a poté **MCP**.
2. Procházejte dostupné servery nebo vyberte možnost přidat vlastní server.
3. Chcete-li spravovat již nainstalovaný server, otevřete **Nainstalované**.

Servery MCP nakonfigurované v repozitáři a pomocí CLI jsou aplikaci také k dispozici,
podle oficiálních pokynů. Zkontrolujte rozsah konfigurace před
její změnou: osobní instalace a server definovaný v repozitáři nejsou
totožným nastavením. Nekopírujte nastavení VS Code do aplikace ani nepředpokládejte, že každý klient
používá stejné schéma konfigurace.

Zkontrolujte vydavatele serveru, jeho zdroj, požadovaný přístup a příkaz ke spuštění
před instalací. Místní server spouští kód na počítači, který jej spustí.
Povolte pouze nástroje potřebné pro dané cvičení a před
povolením spuštění zkontrolujte oprávnění nástrojů. Nepředpokládejte, že přidání serveru poskytuje neomezený přístup
ani že každá verze aplikace vyžaduje restart; zkontrolujte její stav a případné pokyny k
opětovnému načtení.

## Krok 2: Připojení k Microsoft Learn

Tento [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
vyhledává v oficiální dokumentaci a načítá články a ukázky kódu. Jeho
zveřejněný endpoint používá Streamable HTTP a nevyžaduje ověření.
Streamable HTTP může vracet odpověď jako proud událostí. Události odesílané serverem
(SSE) jsou formátem používaným pro takový proud; starší přenos SSE je
samostatnou možností.

1. V **Přizpůsobit** > **MCP**, vyhledejte Microsoft Learn. Pokud je uveden, vyberte
   jej a zkontrolujte výzvy k instalaci. Pokud uveden není, přidejte vlastní
   server pomocí těchto hodnot:

   | Nastavení | Hodnota |
   | --- | --- |
   | Název | `Microsoft Learn` |
   | Přenos | HTTP (Streamable HTTP), nikoli zastaralý transport SSE |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | Ověřování | Žádné; nepřidávejte přihlašovací údaje |

2. Potvrďte koncový bod a dokončete instalaci. V **Nainstalováno**, zkontrolujte
   stav připojení a případné nahlášené chyby.
3. V chatu, kde je server dostupný, odešlete:

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. Zkontrolujte vyvolání nástroje, jeho argumenty a vrácenou dokumentaci
   odkazy. Odpověď modelu bez výsledku nástroje není důkazem, že
   toto připojení fungovalo. Pokud nástroj není dostupný, zkontrolujte stav serveru,
   omezení zásad a chyby, místo abyste odpověď považovali za úspěch.

Koncový bod vrátil výsledky pomocí starší `2025-03-26` revize.
Jeho podpora pro `2026-07-28` nebyla potvrzena; úspěšné vyhledávání
neprokazuje, kterou revizi vaše aplikace použila.

Otevření koncového bodu v prohlížeči není test MCP. Dokumentace Learn
uvádí, že přístup z prohlížeče může vrátit HTTP 405. Selhání připojení také není
důvodem k vypnutí ověřování TLS ani k přidání přihlašovacích údajů k tomuto veřejnému koncovému bodu.

## Krok 3: Připojte svůj vlastní server stdio

Použijte [kalkulačku Pythonu](../../03-GettingStarted/samples/python/README.md).
Zpřístupňuje `add`, `subtract`, `multiply`, a `divide`, a nevyžaduje žádný klíč API
ani databázi.

1. V terminálu přejděte do `03-GettingStarted/samples/python` ve svém klonu,
   aktivujte virtuální prostředí popsané ve vzorovém souboru README a spusťte:

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   Stejné příkazy fungují v systému macOS i Linux po aktivaci prostředí.
   Očekávejte `1 passed`. Test spustí kalkulačku s volbou Pythonu `-u` pro
   nebufferovaný výstup. Testuje kalkulačku přes stdio, nikoli její připojení
   k aplikaci. Než budete pokračovat, vyřešte případné problémy se závislostmi nebo testy.
2. V části **Přizpůsobit** > **MCP**, přidejte vlastní server pomocí následujícího nastavení.
   Přesné názvy polí závisí na verzi aplikace; na starším snímku obrazovky níže
   je použit přenos stdio **Místní**.

   | Nastavení | Hodnota |
   | --- | --- |
   | Název | `Calculator` |
   | Přenos | stdio (Místní), nikoli HTTP nebo starší SSE |
   | Příkaz | Absolutní cesta ke spustitelnému souboru Pythonu ve vašem virtuálním prostředí |
   | Argumenty | `-u`, poté absolutní cesta k `mcp_calculator_server.py`, jako dva samostatné argumenty |
   | Proměnné prostředí | Tento vzorový příklad žádné nevyžaduje |

   Například ve Windows může příkaz vypadat takto
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   a argumentem skriptu může být
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   Obě nahraďte skutečnými cestami. Pokud cesta obsahuje mezery, ponechte
   spustitelný soubor oddělený od jeho argumentů. Zadejte `-u` před cestu ke skriptu
   a zachovejte cestu ke skriptu jako jeden argument podle pravidel pro zadávání argumentů ve formuláři
   . Tím se samostatně nastaví proces serveru aplikace, nikoli test.

   ![Snímek obrazovky staršího formuláře pro vlastní server zobrazující místní přenos, příkaz, argumenty a proměnné prostředí.](../../../../translated_images/cs/config-stdio.7f605ca4d41a23a1.webp)

   Zástupné hodnoty serveru souborového systému na snímku obrazovky nejsou hodnotami pro toto cvičení s kalkulačkou.
   Hostitelská aplikace spustí proces stdio; nespouštějte samostatný HTTP listener ani nezadávejte URL.
   Mimo Windows vyberte spustitelný soubor Pythonu z virtuálního prostředí určený pro daný operační systém.
   operační systém.

3. Uložte konfiguraci a zkontrolujte stav serveru a zpřístupněné nástroje.
4. V chatu, ve kterém je server dostupný, zadejte:

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. Ověřte, že `add` se volání skutečně spustilo s těmito argumenty a
   vrátilo `8`. Volitelně test zopakujte s `divide`, přičemž použijte `a=10` a `b=0`, abyste
   zkontrolovali chybu nástroje, místo abyste ji považovali za platný výsledek.

U stdio přenáší stdout zprávy MCP. Diagnostika serveru patří na stderr
místo toho. Proces čekající v terminálu na vstup MCP neprokazuje selhání ani úspěch;
pomocí klienta MCP ověřte objevování, výpis a volání.

Propojení aplikace s kalkulačkou a způsob zobrazování jejích chyb zde nebyly
otestovány. Samostatný test nedokládá, jakou revizi bude používat vaše
nainstalovaná aplikace.

## Krok 4: Nakonfigurujte ověřování a proměnné prostředí

U serveru HTTP, který vyžaduje ověření, postupujte podle pokynů jeho
poskytovatele. Upřednostněte podporovaný způsob přihlášení hostitele OAuth, pokud poskytovatel
vyžaduje OAuth, protokol pro udělování omezeného přístupu ke službě. OAuth
ID klienta identifikuje klienta; nejde o přístupový
token a jeho samotné zadání nedokončí autorizaci.

Pokud poskytovatel výslovně vyžaduje hlavičku s klíčem API, zadejte ji pouze do
určené konfigurace serveru a ověřte, jak ji hostitel ukládá. Nevkládejte
tokeny do výzev, snímků obrazovky, zdrojového kódu ani sdílené konfigurace. Používejte
HTTPS pro vzdálené koncové body; případný vývojový HTTP naslouchací server ponechte navázaný na
rozhraní zpětné smyčky počítače, na kterém běží klient.

![Snímek obrazovky staršího formuláře HTTP serveru zobrazujícího URL, hlavičky a volitelné pole ID klienta OAuth.](../../../../translated_images/cs/config-http.b30537274d2c549a.webp)

Tento starší formulář ukazuje pole specifická pro transport, nikoli ověřenou podporu
pro OAuth tok každého poskytovatele. Ukládání přihlašovacích údajů, registrace OAuth,
obnovování tokenů a autentizovaná připojení zde nebyly testovány.

U stdio předejte požadované proměnné prostředí podřízenému procesu, místo
abyste vkládali tajné údaje do jeho argumentů příkazového řádku. Nepředpokládejte, že se libovolné proměnné
z interaktivního shellu zdědí. Kalkulačka nevyžaduje žádné tajné údaje.
Zkontrolujte oprávnění serveru, i když nejsou vyžadovány žádné přihlašovací údaje.

## Kompatibilitu protokolů ověřte samostatně

Tato [specifikace MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
je základem, nikoli paušálním tvrzením o každém hostiteli a externí službě.

- [Verzování](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  každý moderní požadavek obsahuje metadata protokolu; neexistuje žádný `initialize`
  handshake. Servery implementují `server/discover`, kterou klienti mohou použít k
  zjištění podporovaných verzí a funkcí.
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  požadavky používají POST, hlavičky verze a metody a odpovídající metadata požadavku.
  `tools/call` vyžaduje také `Mcp-Name`. Protokolové relace a starý stream GET SSE
  jsou odstraněny. Odpověď na požadavek může být stále streamem SSE.
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  místní podřízený proces komunikuje přes stdin a stdout. Volba stdio
  sama o sobě neznamená volbu moderního protokolu.

Zastaralá **SSE** možnost přenosu není totéž co odpověď SSE na
požadavek Streamable HTTP. Použijte ji pouze tehdy, když záměrně připojujete zastaralou
službu s kompatibilním klientem. Každé připojení ke starší službě označte jako legacy,
nikoli jako důkaz moderní kompatibility.

Samostatný test kalkulačky ověřuje moderní zjišťování a volání; nedokazuje
kterou revizi aplikace zvolila. Pro vlastní připojení zaznamenejte sestavení hostitele
verzi serveru, přenos, pozorovanou revizi protokolu, argumenty nástrojů
a výsledek nebo chybu. Verze SDK ani zelený indikátor připojení nejsou důkazem na úrovni
přenosu.

## Řešení problémů

| Příznak | Co zkontrolovat |
| --- | --- |
| Microsoft Learn není uveden | Přidejte jej jako vlastní server HTTP pomocí výše uvedené adresy URL; zkontrolujte zásady vaší organizace a přístup k síti. |
| Kalkulačku se nepodařilo spustit | Zkontrolujte absolutní cesty k Pythonu a skriptu, vybraný přenos stdio a to, zda jsou závislosti nainstalované v daném prostředí Pythonu. Znovu spusťte příkaz pytest. |
| Test kalkulačky překročí časový limit při `server/discover` | Zkontrolujte verze Pythonu a SDK a test zopakujte. Test spouští server pomocí `-u`; pokud stále selhává, zaznamenejte chybu, místo abyste předpokládali, že připojení funguje. |
| Připojení aplikace ke kalkulačce překročí časový limit | Zkontrolujte, zda `-u` předchází cestě ke skriptu v argumentech serveru aplikace. Pokud připojení stále selhává, zkontrolujte stav serveru a chybu. |
| Nástroj není v chatu k dispozici | Zkontrolujte stav serveru a povolené nástroje v části **Nainstalováno**, a poté prověřte případnou výzvu k udělení oprávnění nebo chybu. Ověřte, že chat používá prostředí, ve kterém je server k dispozici. |
| Odpověď neobsahuje volání nástroje | Výslovně požádejte o uvedený nástroj a zkontrolujte jeho vyvolání. Odpověď bez použití nástroje nepovažujte za úspěšné připojení. |
| Dělení nulou vrátí chybu | To je očekávané: ukázka odmítá nulového dělitele. Pro úspěšný výsledek zkuste nenulového dělitele. |

Nevypínejte ověřování TLS ani nesdílejte přihlašovací údaje, abyste obešli chybu.

## Shrnutí

Naučili jste se nakonfigurovat hostovaný HTTP server a místní server stdio,
a poté rozlišit skutečné volání nástroje od neověřené odpovědi. Považujte
autentizaci, oprávnění nástrojů a kompatibilitu protokolu za samostatné kontroly
při připojování vlastních služeb.

Jako závěrečnou kontrolu vysvětlete, proč úspěšný `add` výsledek nedokazuje, že aplikace
použila `2026-07-28`: stejného výsledku mohlo být dosaženo i pomocí kompatibilního staršího připojení.
Až skončíte, zakažte nebo odeberte server kalkulačky v **Přizpůsobit** >
**Nainstalováno** pokud jej již nepotřebujete.

Vraťte se na [přehled modulu](../README.md#finish-the-journey) a vyberte si
další projekt nebo se podělte o to, co jste se naučili.

## Další zdroje

- [Přizpůsobení aplikace GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [Referenční příručka konfigurace repozitáře aplikace](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  Používá `.github/github-app.yml` pro nastavení repozitáře aplikace; nepředpokládejte, že jde o
  schéma konfigurace serveru MCP.
- [Server MCP Microsoft Learn](https://learn.microsoft.com/en-us/training/support/mcp)
- [Komunikační kanály komunity MCP](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->