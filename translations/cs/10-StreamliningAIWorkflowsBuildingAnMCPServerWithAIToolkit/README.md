# Vytvářejte pracovní postupy MCP pomocí Microsoft Foundry Toolkit

Předchozí lekce: [Modul 07: Poučení z raného zavádění](../07-LessonsfromEarlyAdoption/README.md).
Využijte koncepty MCP v agentovi prohlížeče, serveru počasí a
autorizovaném pracovním postupu s Gitem/v editoru.
Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jde o **pokročilejší** rozšíření kurzu pro začátečníky. Nejprve dokončete
předchozí lekce o klientech, serverech a nástrojích MCP. Každé cvičení trvá
**45–90 minut**, bez instalace softwaru, stahování a případného
zřizování cloudových prostředků. Cvičení na sebe navazují; stránka Inspector je
volitelným referenčním materiálem pro cvičení 2–4.

Agent **agent** je aplikace, která používá model a nástroje k provedení
úlohy. Proces **hostitel** spouští agenta, klient MCP **klient** jej připojuje k
**serveru**, a server zpřístupňuje funkce, například nástroje. Nástroj provádí
operaci; prostředek poskytuje data; výzva nabízí opakovaně použitelnou šablonu zprávy
Šablona **nasazení** je pojmenovaná instance modelu u vašeho poskytovatele.
Například v cvičení s prohlížečem je hostitelem agent Pythonu, `mcp.Client` je
klientem a adaptér prohlížeče je serverem.
**stdio** propojuje místního klienta a server prostřednictvím standardního vstupu a výstupu.
Streamable HTTP místo toho používá požadavky HTTP; `127.0.0.1` je
adresa zpětné smyčky aktuálního počítače, nikoli adresa veřejné sítě.

## Studijní cesta

| Cvičení | Co se naučíte | Ukázka ke spuštění |
| --- | --- | --- |
| [1: Prozkoumejte modely a agenty](lab1/README.md) | Porovnejte nasazení, navrhujte výzvy a určete hostitele/klienta/a hranici serveru | V tomto cvičení pouze s uživatelským rozhraním se nepoužívá server MCP |
| [2: Připojte agenta prohlížeče](lab2/README.md) | Objevujte nástroje, automatizujte Chromium a převádějte volání nástrojů na požadavky poskytovatele modelu | [Adaptér prohlížeče a agent](lab2/code/README.md) |
| [3: Vytvořte server počasí](lab3/README.md) | Zpřístupněte typované nástroje, prostředky a výzvy; ladění přes stdio a HTTP | [Ukázka počasí](lab3/code/weather_mcp/README.md) |
| [4: Automatizujte vývojový pracovní postup](lab4/README.md) | Autorizujte klonování z GitHubu a spouštění editoru; testujte bez externích změn | [Git/ukázka editoru](lab4/code/github_mcp_server/README.md) |

Původní [video workshopu](https://youtu.be/r34Csn3rkeQ) a snímky obrazovky
předcházejí této migraci. Řiďte se verzovaným kódem a příkazy, místo abyste
obnovovali staré soubory šablon Toolkit.

## Verze a předpoklady

Reprodukovatelným základem je CPython **3.13.17**, MCP Python SDK **2.3.0**,
OpenAI Python SDK **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, a volitelně Inspector **2.18.0** s Node.js **26.14.0 LTS**.
Uvedené verze poskytovatele modelu a knihovny prohlížeče jsou otestované dostupné verze,
nikoli tvrzení, že jde o nejnovější vydané balíčky.

Nejprve nainstalujte Python a Git. Pro vizuální cvičení nainstalujte VS Code,
rozšíření Python a Python Debugger a
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
GitHub Copilot je volitelný. Pro výchozí pracovní postupy s prohlížečem a
počasím/ani pro automatizované testy nejsou potřeba prostředky Azure ani přihlašovací údaje.

**Microsoft Foundry** je současný název produktu. Popisky v uživatelském rozhraní Toolkit a
dostupnost poskytovatelů závisí na verzi rozšíření a účtu. Název nasazení
modelu patří k vašemu prostředku; nenahrazujte jej názvem modelu ze
starého snímku obrazovky. Volitelný agent používá
[rozhraní Azure OpenAI v Microsoft Foundry Models verze v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
na adrese `/openai/v1/`, nikoli zastaralý koncový bod GitHub Models ani starší verzi rozhraní API ve verzi preview.

## Nainstalujte a otestujte celý modul

Spusťte tyto příkazy PowerShellu z tohoto adresáře. Krátká cesta k virtuálnímu prostředí
pomáhá obejít starší limit maximální délky cesty ve Windows pro `pywin32` závislost.
Použijte nové prostředí, nikoli interpret z jiného projektu.

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

Očekávejte nenulový počet testů a žádná selhání. Výchozí spuštění agenta otevře
Chromium, přejde na přibalenou stránku a vypíše `resultType: "complete"` s hodnotou
`structuredContent.title` rovnou `MCP browser lesson`. Model se nevolá.
V systému macOS/nebo Linuxu použijte `python3`, krátkou cestu, například `/tmp/mcp10-env`, a v daném
prostředí `bin/python`; systémové předpoklady Playwrightu v Linuxu mohou vyžadovat
`python -m playwright install --with-deps chromium`.

Zahrnuté soubory zámku zaznamenávají přesné verze závislostí a jejich kontrolní součty. Jako
alternativu k pip nainstalujte uv **0.13.10** a spusťte:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

Jde o lekce spouštěné přímo ze zdrojových souborů, nikoli o nainstalované distribuce Pythonu. Pokud
hostitel balíčků není dostupný, použijte schválené zrcadlo nebo vyřešte problém s TLS;
nevypínejte ověřování certifikátů. Viz
[nastavení Inspectoru](inspector/README.md) s volitelným postupem sestavení ze zdrojového kódu.

### Změna závislostí

Udržujte `pyproject.toml`, `uv.lock`a `requirements.lock` v souladu. Po
záměrné změně závislostí použijte zdokumentovanou verzi uv k opětovnému vygenerování
obou souborů zámku z tohoto adresáře:

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

V případě potřeby aktualizujte výše uvedený základ verzí. Pracovní postup ověřování ukázky
kontroluje, zda manifest odpovídá `uv.lock` a zda požadavky ověřené kontrolními součty odpovídají zmrazenému exportu. Poté otestuje
obě zdokumentované instalační cesty v samostatných čistých prostředích, včetně
testů místního HTTP klienta/a serveru
i výchozího toku agenta prohlížeče s místní stránkou. Tyto kontroly
neověřují volitelný přístup k živému modelu, přihlášení k Azure ani externí změny na GitHubu.

## Jak funguje připojení

V těchto příkladech umožňuje zjišťování klientovi poznat identitu serveru,
podporované verze a funkce. Klient použije
`Client(..., mode="2026-07-28")` a poté
`client.session.send_discover("2026-07-28")`, ověří typovanou odpověď
a přijme ji. Tím obejde syntetickou mezipaměť zjišťování naplněnou
režimem s explicitní verzí. Ověří inzerovanou verzi a nikdy se nevrátí
k `initialize`. SDK 2.3.0 zpracovává verzi pro jednotlivé požadavky, možnosti klienta
a metadata identity, hlavičky HTTP `Mcp-Method`/`Mcp-Name` , identitu serveru,
nápovědy pro mezipaměť a `resultType`. Každý požadavek HTTP je samostatný;
příklady nepoužívají `Mcp-Session-Id`, obnovitelné SSE ani implicitní stav připojení.

Testy prověřují trasy SDK pro nástroje, prostředky a výzvy. Používají
syntetické počasí, dočasný místní repozitář Git, zachycené volání editoru
a simulované odpovědi poskytovatele. Nevytvářejí repozitáře GitHubu,
neotevírají editor, nenasazují do Azure ani nevytvářejí náklady na modely.

## Připojujte a nasazujte bezpečně

Pro desktopové nástroje upřednostněte stdio. HTTP naslouchá pouze na `127.0.0.1`; seznam povolených Host/a Origin
je aktivní. Agent hostovaný v cloudu se nemůže připojit k místní adrese
zpětné smyčky. Servery HTTP v cvičení nemají ověřování a nejsou určeny pro
produkční provoz. Nevystavujte je přes veřejné tunely ani neměňte adresu
pro naslouchání na `0.0.0.0` jako zkratku.

V produkčním prostředí implementujte TLS, autorizaci MCP s tokeny vázanými na cílovou službu,
oprávnění nástrojů pro jednotlivé uživatele, explicitní seznam povolených originů, kvóty, časové limity
a izolované pracovní procesy. Nepředávejte přihlašovací údaje poskytovatele serverům MCP ani
nepovažujte text stránky serveru/za oprávnění k provádění změn. Před nasazením si prostudujte
[osvědčené postupy zabezpečení MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
.

## Řešení problémů

- Pokud `python --version` není verze 3.13.17, nainstalujte tuto verzi a před instalací souboru zámku
  znovu vytvořte prostředí.
- Pokud není nainstalováno Chromium, spusťte příkaz `playwright install chromium` znovu
  se stejným `$python` interpretem, který používáte ke spuštění agenta.
- Pokud se port 3001 již používá, před spuštěním dalšího serveru zastavte
  ten stávající, nebo nastavte `PORT` a aktualizujte adresu URL klienta.
- Pokud `server/discover` vyprší časový limit, zkontrolujte verzi Pythonu, prostředí a
  chyby serveru. Spuštění není úspěšné, dokud se nedokončí zjišťování.
- Test využívající fixture nepotvrzuje, že funguje živý poskytovatel, klonování z GitHubu
  ani desktopový hostitel. Volitelné kroky pro živé prostředí proveďte zvlášť podle jednotlivých cvičení.

## Další kroky

Začněte [cvičením 1](lab1/README.md). Po cvičení 4 pokračujte na
[Modul 11: Praktická cvičení se servery MCP](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->