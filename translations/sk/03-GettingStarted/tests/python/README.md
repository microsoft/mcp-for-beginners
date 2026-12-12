# Overte ukážky Pythonu v module 03

Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použite CPython **3.13.17** a Python SDK MCP **2.3.0**.

## Čo sa naučíte

Tento voliteľný referenčný materiál pre stredne pokročilých použite spolu s
[Testovanie a ladenie](../../08-testing/README.md).
Je súčasťou odhadovaného času tejto lekcie 45 až 90 minút, bez započítania nastavenia.
Spustíte kontroly ukážok v Pythone a rozlíšite skutočnú komunikáciu MCP od
simulovaných odpovedí poskytovateľa.

## Požiadavky

Dokončite [Prvý server v Pythone](../../01-first-server/solution/python/README.md)
a prečítajte si [Modul 02](../../../02-Security/README.md) pred príkladmi autorizácie
Na zopakovanie klientov, nástrojov a transportov si pozrite
[Základné koncepty](../../../01-CoreConcepts/README.md). Začnite v koreňovom priečinku repozitára
s aktívnym virtuálnym prostredím lekcie prvého servera. Spustite
`python --version` na potvrdenie interpretera.

## Ako fungujú kontroly

Testovacia *fixture* pripraví test a po ňom vykoná upratanie. Tieto testovacie prípravky spúšťajú
servery na lokálnom počítači a vytvárajú dočasné podpisovacie kľúče. Poskytovateľ
modelu je simulovaný; požiadavky na servery MCP sú skutočné. Nepotrebujete
cloudový účet ani prístupový token.

## Spustenie sady testov

### Krok 1: Inštalácia testovacích balíkov

V aktívnom prostredí spustite:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### Krok 2: Spustite obe sady testov

Odovzdajte oba priečinky pytestu, aby ste skontrolovali ukážky aj kalkulačku:

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Úspešné spustenie sa končí súhrnom pytestu `passed` a bez zlyhaní. Ak
pytest nedokáže importovať balík, použite `python -m pip --version` na kontrolu
prostredia pred opakovaním kroku 1. Ak test zlyhá, zopakujte krok 2 s
`-x` na zastavenie pri prvom zlyhaní a zobrazenie jeho názvu.

## Pokrytie podľa koreňového priečinka ukážky

Všetky nižšie uvedené cesty sú relatívne k `03-GettingStarted`Pojmy týkajúce sa tokenov
(JWT a verejné kľúče používané na jeho overenie), nájdete v
[Jednoduchá autentifikácia](../../11-simple-auth/README.md).
MRTR znamená [viacnásobnú spiatočnú požiadavku][mrtr]: teda
server môže požiadať svojho klienta o ďalší vstup.

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| Koreň ukážky | Pokrytie |
| --- | --- |
| `01-first-server/solution/python` | Zisťovanie, oba nástroje a šablóna |
| `02-client/solution/python` | Klient spustený mimo vlastného adresára; voliteľné vyhľadávanie kódu cez stdio |
| `03-llm-client/solution/python` | Výsledok nástroja vrátený simulovanému modelu |
| `05-stdio-server/solution/python` | Štyri nástroje a neplatné argumenty |
| `06-http-streaming/solution/python` | Priebeh, smerovanie a hlavičky HTTP |
| `10-advanced/code/python` | Definície nástrojov, validácia a klient |
| `11-simple-auth/code/basic/python` | Overenie tokenu a `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | Podpisovanie tokenov; bez servera MCP |
| `11-simple-auth/solution/python` | Overenie tokenu a `Admin.Write` |
| `16-foundry-toolbox/python` | Hlavička Bearer, výpis nástrojov a metadáta schválenia voči lokálnej náhrade; bez Azure |
| `samples/python` | Nástroje kalkulačky, delenie nulou a klient |

Niektoré príklady zdieľajú pomocné funkcie: obe ukážky autentifikácie používajú rovnaké
kontroly tokenov.
Spustite obe cesty v kroku 2, aby ste okrem
kalkulačky otestovali aj zdieľaný kód. Sada tiež skompiluje úryvky Pythonu z vybraných lekcií
a offline spustí príklad testovania a kalkulačku Toolkit.

## Kontroly protokolu a zabezpečenia

Zisťovanie sa servera pýta, čo podporuje. Klienti pripnú `mode="2026-07-28"`,
a odošlú skutočný `server/discover` pomocou
`client.session.send_discover("2026-07-28")`, overia `DiscoverResult`a
prijmú ho. V tomto SDK `session.discover()` samotný vráti syntetický
výsledok uložený vo vyrovnávacej pamäti, ktorý nainštaluje režim pripnutia. Automatický prechod späť na starší režim ani
syntetický výsledok nedokazujú podporu moderného protokolu.
Ostatné testy kontrolujú správy priamo. Overujú typ výsledku,
či možno výsledky znova použiť, či sa opakované zoznamy nástrojov zachovávajú v
rovnakom poradí a či nepodporovaná verzia vráti `-32022`.
Testy skúšajú nástroje, zdroje a šablóny zdrojov. Tieto
servery neposkytujú výzvy.

Kontroly HTTP vyžadujú požiadavky POST so zhodnými metadátami/verzie/metódy
zastaraného inicializačného postupu, hlavičiek relácie ani samostatného streamu GET.
Testy autorizácie rozlišujú chýbajúce alebo neplatné prihlasovacie údaje (401)
od údajov bez oprávnenia na danú operáciu (403). Kontrolujú tiež
podpisy, platnosť a vydavateľa a zamýšľaného príjemcu tokenu.
Testy MRTR používajú [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py)testovací server
na vyžiadanie vstupu, namiesto odstránených príkladov Sampling. Testujú
skutočné volania cez stdio a HTTP, schválenie/odmietnutie/zrušenie, manipuláciu, vypršanie platnosti,
zmenené argumenty, odmietnutie pokračovania medzi nástrojmi a volajúcimi a
opakované prehratie totožnej požiadavky. Test overenia autentifikovaného subjektu stále používa skutočný JWT
overovač z riešenia autentifikácie.

## Obmedzenia

Sada nekontroluje skutočného poskytovateľa modelu, prihlasovanie ani nasadenie.
Testovací fixture uchováva záznamy v pamäti; po reštarte sa tieto údaje stratia.
Zapečatený stav nezabráni tomu, aby identické opakované prehratie vytvorilo ďalší
záznam. Zmeny v produkcii vyžadujú trvalú idempotenciu viazanú na volajúceho a
autorizáciu pre každú operáciu. Fixture nie je ukážkou nasadenia.

Ďalšie čítanie: [oficiálne testovanie SDK](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
a [autorizácia](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Overte si, či ste porozumeli

Ak test modelového klienta prejde, ktorú cestu overil? Simulovaný model
môže požiadať o nástroj a dostať jeho výsledok cez skutočného klienta MCP a
server. Netestoval váš živý účet poskytovateľa.

## Zhrnutie a ďalší krok

Pomocou lokálnych kontrol môžete skúšať nástroje, transporty a autorizáciu
bez odosielania údajov poskytovateľovi. Vráťte sa k
[Testovanie a ladenie](../../08-testing/README.md) a navrhnite vlastnú kontrolu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->