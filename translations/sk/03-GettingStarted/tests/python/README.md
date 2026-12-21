# Overenie ukážok Pythonu v module 03

Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použite CPython **3.13.17** a MCP Python SDK. **2.3.0**.

## Čo sa naučíte

Túto voliteľnú referenciu pre pokročilých použite spolu s lekciou
[Testovanie a ladenie](../../08-testing/README.md).
Je súčasťou odhadu 45 až 90 minút na túto lekciu, bez času na prípravu.
Spustíte kontrolné testy ukážok v Pythone a rozlíšite skutočnú komunikáciu MCP od
simulovaných odpovedí poskytovateľa.

## Predpoklady

Dokončite lekciu [Prvý server v Pythone](../../01-first-server/solution/python/README.md)
a prečítajte si [Modul 02](../../../02-Security/README.md) pred príkladmi
autorizácie. Ak si chcete osviežiť poznatky o klientoch, nástrojoch a prenosoch, pozrite si
[Základné koncepty](../../../01-CoreConcepts/README.md). Začnite v
koreňovom adresári repozitára s aktívnym virtuálnym prostredím lekcie o prvom serveri. Spustením
`python --version` potvrďte interpreter.

## Ako kontroly fungujú

Testovacia *pomôcka* pripraví test a po ňom vykoná potrebné vyčistenie. Tieto pomôcky spúšťajú
servery na lokálnom počítači a generujú dočasné podpisovacie kľúče. Poskytovateľ
modelu je simulovaný; požiadavky na servery MCP sú skutočné. Nepotrebujete
cloudový účet ani prístupový token.

## Spustenie testovacieho balíka

### Krok 1: Nainštalujte testovacie balíky

V aktívnom prostredí spustite:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### Krok 2: Spustite obe skupiny testov

Odovzdajte pytest oba adresáre, aby ste skontrolovali ukážky aj kalkulačku:

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Úspešné spustenie sa končí počtom testov v pyteste `passed` a bez zlyhaní. Ak
pytest nedokáže importovať balík, pomocou `python -m pip --version` skontrolujte
prostredie a potom zopakujte krok 1. Ak test zlyhá, spustite krok 2 znova s
`-x` aby sa beh zastavil pri prvom zlyhaní a zobrazil sa jeho názov.

## Pokrytie podľa koreňového adresára ukážok

Všetky cesty nižšie sú relatívne k `03-GettingStarted`. Terminológiu tokenov,
(JWT a verejné kľúče používané na overenie tokenu), nájdete v téme
[Jednoduchá autentifikácia](../../11-simple-auth/README.md).
MRTR znamená [požiadavku s viacerými spiatočnými cestami][mrtr]:
server môže požiadať svojho klienta o ďalšie vstupy.

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| Koreňový adresár ukážky | Pokrytie |
| --- | --- |
| `01-first-server/solution/python` | Vyhľadávanie, oba nástroje a šablóna |
| `02-client/solution/python` | Klient spustený mimo vlastného adresára; voliteľné vyhľadanie kódu cez stdio |
| `03-llm-client/solution/python` | Výsledok nástroja odovzdaný simulovanému modelu |
| `05-stdio-server/solution/python` | Štyri nástroje a neplatné argumenty |
| `06-http-streaming/solution/python` | Priebeh, smerovanie a hlavičky HTTP |
| `10-advanced/code/python` | Definície nástrojov, validácia a klient |
| `11-simple-auth/code/basic/python` | Overovanie tokenov a `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | Podpisovanie tokenov; bez servera MCP |
| `11-simple-auth/solution/python` | Overovanie tokenov a `Admin.Write` |
| `16-foundry-toolbox/python` | Hlavička Bearer, zoznam nástrojov a metadáta schválení voči lokálnej náhrade; bez Azure |
| `samples/python` | Nástroje kalkulačky, delenie nulou a klient |

Niektoré príklady používajú spoločné pomocné funkcie: obe ukážky autentifikácie používajú rovnaké
kontroly tokenov.
Vykonajte obe cesty v kroku 2, aby ste otestovali zdieľaný kód aj
kalkulačku. Testovací balík tiež skompiluje úryvky Pythonu z vybraných lekcií
a offline spustí príklad testovania a kalkulačku Toolkit.

## Kontroly protokolu a zabezpečenia

Pri vyhľadávaní sa serveru odošle otázka, čo podporuje. Klienti pripnú `mode="2026-07-28"`,
odošlú skutočný `server/discover` pomocou
`client.session.send_discover("2026-07-28")`overia `DiscoverResult`a
prevezmú ho. V tomto SDK `session.discover()` samotné vracia syntetický
výsledok uložený v pamäti cache a nastavený režimom pripnutia. Automatický návrat k staršiemu režimu a
syntetický výsledok nie sú dôkazom podpory moderného protokolu.
Ďalšie testy priamo kontrolujú správy. Overujú typ výsledku,
či možno výsledky opätovne použiť, či opakované zoznamy nástrojov zostávajú v
rovnakom poradí a či sa pri nepodporovanej verzii vráti `-32022`.
Testy preverujú nástroje, zdroje a šablóny zdrojov. Tieto
servery nepodporujú výzvy.

Kontroly HTTP vyžadujú požiadavky POST so zhodnými metadátami verzie/a metódy/a názvu, bez
staršej inicializácie, hlavičiek relácie či samostatného prúdu GET.
Testy autorizácie rozlišujú chýbajúce alebo neplatné prihlasovacie údaje (401)
od prihlasovacích údajov bez oprávnenia na danú operáciu (403). Kontrolujú aj
podpisy, platnosť a vydavateľa aj zamýšľaného príjemcu tokenu.
Testy MRTR používajú [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py), testovací
server na vyžiadanie vstupov namiesto odstránených príkladov Sampling. Testujú
skutočné volania cez stdio a HTTP, schválenie,/zamietnutie,/zrušenie, neoprávnenú úpravu, uplynutie platnosti,
zmenené argumenty, odmietnutie pokračovania medzi nástrojmi a volajúcimi
a opakované prehratie totožnej požiadavky. Test autentifikovanej identity stále používa skutočný JWT
overovač z riešenia autentifikácie.

## Obmedzenia

Testovací balík nekontroluje skutočného poskytovateľa modelu, prihlasovanie ani nasadenie.
Testovacia pomôcka uchováva záznamy v pamäti; po reštarte sa stratia.
Zapečatený stav nezabráni tomu, aby opakované prehratie totožnej požiadavky vytvorilo ďalší
záznam. Zmeny v produkčnom prostredí vyžadujú trvalú idempotenciu viazanú na volajúceho a
autorizáciu pre každú operáciu. Táto pomôcka nie je ukážkou nasadenia.

Ďalšie čítanie: [oficiálne testovanie SDK](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
a [autorizácia](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Overte si, čo ste sa naučili

Ak test klienta modelu prejde, ktorú cestu overil? Simulovaný model
môže požiadať o nástroj a dostať jeho výsledok prostredníctvom skutočného klienta MCP a
servera. Test neoveril váš aktívny účet u poskytovateľa.

## Zhrnutie a ďalší krok

Lokálne kontroly môžete použiť na testovanie nástrojov, prenosov a autorizácie
bez odosielania údajov poskytovateľovi. Vráťte sa k téme
[Testovanie a ladenie](../../08-testing/README.md) a navrhnite si vlastnú kontrolu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->