# Používanie serverov MCP v aplikácii GitHub Copilot

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Predchádzajúce:** [Prehľad modulu 12](../README.md)

**Úroveň:** Stredne pokročilá. **Čas:** 45–90 minút, bez inštalácie,
sťahovania závislostí a zriaďovania cloudovej infraštruktúry.

Pripojte dokumentačný server a lokálnu kalkulačku k
[aplikácii GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Aplikácia je **hostiteľ**: jej klient MCP sa pripája ku každému serveru a sprístupňuje vybrané
nástroje dostupné agentovi. Jeden **nástroj** je operácia, ktorú server ponúka, napríklad
sčítanie dvoch čísel. Samotný prompt nedokazuje, že sa nástroj spustil; skontrolujte
volanie nástroja a jeho výsledok.

Cvičenia používajú dva spôsoby komunikácie, nazývané **transporty**. HTTP sa pripája
k sieťovému koncovému bodu alebo URL. Pri **stdio**, aplikácia spustí lokálny serverový
proces a vymieňa si správy prostredníctvom jeho štandardného vstupu a výstupu.

## Ciele vzdelávania

- Nájdite a spravujte servery MCP v aplikácii.
- Pripojte hostovaný server dokumentácie a skontrolujte výsledky jeho nástrojov.
- Zaregistrujte lokálny server stdio so spustiteľným súborom a argumentmi.
- Rozlišujte nastavenia prenosu, overovanie a kompatibilitu protokolu.

## Skôr než začnete

Potrebujete aplikáciu [GitHub Copilot app](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
prihlásený účet s oprávnením na jej používanie a povolenie pridávať servery MCP.
Cvičenie Microsoft Learn vyžaduje prístup na internet. Cvičenie s kalkulačkou
vyžaduje lokálnu reláciu, klon tohto úložiska a CPython 3.13.17.
Cloudové zdroje a kľúče API nie sú potrebné.

V rámci lokálneho cvičenia vytvorte virtuálne prostredie a nainštalujte
[závislosti ukážky kalkulačky](../../03-GettingStarted/samples/python/README.md).
Aplikácia nemusí zdediť aktivované prostredie vášho terminálu ani pracovný
adresár, preto si zaznamenajte absolútne cesty k jej spustiteľnému súboru Pythonu a k
`mcp_calculator_server.py`.

Postupujte podľa [pokynov na prispôsobenie aplikácie](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Snímky obrazovky zobrazujú staršie rozloženie. Aktuálne rozhranie aplikácie a jeho pripojenie
k týmto serverom tu neboli testované, takže označenia a výzvy sa môžu líšiť.
Ak vám v pokračovaní bráni politika organizácie, obráťte sa na správcu.

## Krok 1: Nájdite ovládacie prvky MCP

1. Na bočnom paneli aplikácie vyberte **Prispôsobiť**, potom **MCP**.
2. Prezrite si dostupné servery alebo vyberte možnosť pridania vlastného servera.
3. Ak chcete spravovať už nainštalovaný server, otvorte **Nainštalované**.

Servery MCP nakonfigurované na úrovni repozitára a CLI sú dostupné aj aplikácii,
podľa oficiálnych pokynov. Pred zmenou skontrolujte rozsah konfigurácie:
osobná inštalácia a server definovaný v repozitári nie sú rovnaké nastavenie.
Nekopírujte nastavenia VS Code do aplikácie ani nepredpokladajte, že každý klient
používa rovnakú schému konfigurácie.

Skontrolujte vydavateľa servera, zdroj, požadovaný prístup a príkaz na spustenie
pred inštaláciou. Lokálny server spúšťa kód na počítači, ktorý ho spustí.
Povoľte iba nástroje potrebné na cvičenie a pred
povolením spustenia skontrolujte oprávnenia nástrojov. Nepredpokladajte, že pridaním servera získate neobmedzený prístup
ani že každá verzia aplikácie vyžaduje reštart; skontrolujte jej stav a prípadné pokyny na opätovné
načítanie.

## Krok 2: Pripojenie k Microsoft Learn

Tento [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
vyhľadáva v oficiálnej dokumentácii a získava články a ukážky kódu. Jeho
zverejnený koncový bod používa Streamable HTTP a nevyžaduje overenie.
Streamable HTTP môže vrátiť odpoveď ako prúd udalostí. Udalosti odosielané serverom
(SSE) sú formátom používaným pre takýto prúd; starší transport SSE je
samostatnou možnosťou.

1. V **Prispôsobiť** > **MCP**, vyhľadajte Microsoft Learn. Ak je uvedená, vyberte
   ju a skontrolujte výzvy na inštaláciu. Ak nie je uvedená, pridajte vlastný
   server pomocou týchto hodnôt:

   | Nastavenie | Hodnota |
   | --- | --- |
   | Názov | `Microsoft Learn` |
   | Prenos | HTTP (Streamable HTTP), nie zastaraný transport SSE |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | Autentifikácia | Žiadne; nepridávajte prihlasovacie údaje |

2. Potvrďte koncový bod a dokončite inštaláciu. V časti **Nainštalované**, skontrolujte
   stav pripojenia a prípadné nahlásené chyby.
3. V chate, v ktorom je server k dispozícii, zadajte:

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. Skontrolujte vyvolanie nástroja, jeho argumenty a vrátenú dokumentáciu
   odkazy. Odpoveď modelu bez výsledku nástroja nedokazuje, že
   toto pripojenie fungovalo. Ak nástroj nie je k dispozícii, skontrolujte stav servera,
   obmedzenia pravidiel a chyby, namiesto toho, aby ste odpoveď považovali za úspech.

Koncový bod vrátil výsledky pomocou zastaranej `2025-03-26` revízie.
Jeho podpora pre `2026-07-28` nebola stanovená; úspešné vyhľadávanie
nepreukazuje, ktorú revíziu vaša aplikácia použila.

Otvorenie endpointu v prehliadači nie je test MCP. Dokumentácia Learn
uvádza, že prístup cez prehliadač môže vrátiť HTTP 405. Neúspešné pripojenie tiež nie je
dôvodom na vypnutie overovania TLS ani na pridanie prihlasovacích údajov k tomuto verejnému endpointu.

## Krok 3: Pripojte vlastný server stdio

Použite [kalkulačku Pythonu](../../03-GettingStarted/samples/python/README.md).
Poskytuje `add`, `subtract`, `multiply`a `divide`a nevyžaduje kľúč API
ani databázu.

1. V termináli prejdite do `03-GettingStarted/samples/python` vo svojom klone,
   aktivujte virtuálne prostredie opísané v ukážkovom súbore README a spustite:

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   Po aktivácii prostredia fungujú rovnaké príkazy v systémoch macOS aj Linux.
   Očakávajte `1 passed`. Test spustí kalkulačku pomocou `-u` pre nebufferovaný výstup. Testuje kalkulačku cez stdio, nie jej spojenie
   s aplikáciou. Pred pokračovaním vyriešte prípadné problémy so závislosťami alebo testami.
   s aplikáciou. Pred pokračovaním vyriešte prípadné problémy so závislosťami alebo testami.
2. V ponuke **Prispôsobiť** > **MCP**, pridajte vlastný server s nasledujúcimi nastaveniami.
   Presné názvy polí závisia od verzie aplikácie; na staršej snímke obrazovky nižšie
   sa používa prenos stdio **Miestny**.

   | Nastavenie | Hodnota |
   | --- | --- |
   | Názov | `Calculator` |
   | Prenos | stdio (Miestny), nie HTTP ani zastarané SSE |
   | Príkaz | Absolútna cesta k spustiteľnému súboru Pythonu vo vašom virtuálnom prostredí |
   | Argumenty | `-u`a potom absolútnu cestu k `mcp_calculator_server.py`, ako dva samostatné argumenty |
   | Premenné prostredia | Táto ukážka nevyžaduje žiadne |

   Napríklad v systéme Windows môže príkaz vyzerať takto
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   a argumentom so skriptom môže byť
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   Obe cesty nahraďte svojimi skutočnými cestami. Ak cesta obsahuje medzery, ponechajte
   spustiteľný súbor oddelene od jeho argumentov. Zadajte `-u` pred cestou k skriptu,
   a zachovajte cestu k skriptu ako jeden argument podľa pravidiel zadávania argumentov vo formulári.
   Týmto nakonfigurujete proces servera aplikácie oddelene od testu.

   ![Snímka obrazovky staršieho formulára na pridanie vlastného servera, ktorý zobrazuje miestny prenos, príkaz, argumenty a premenné prostredia.](../../../../translated_images/sk/config-stdio.7f605ca4d41a23a1.webp)

   Zástupné hodnoty servera súborového systému na snímke obrazovky nie sú hodnotami pre toto
   cvičenie s kalkulačkou. Hostiteľ spustí proces stdio; nespúšťajte samostatný
   HTTP listener ani nezadávajte URL. V systéme, ktorý nie je Windows, vyberte spustiteľný súbor Pythonu z virtuálneho prostredia pre
   daný operačný systém.

3. Uložte konfiguráciu a skontrolujte stav servera a sprístupnené nástroje.
4. V chate, v ktorom je server dostupný, zadajte:

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. Overte, či sa `add` volanie skutočne vykonalo s týmito argumentmi a
   vrátilo `8`. Voliteľne zopakujte postup s `divide`, pričom použite `a=10` a `b=0`, aby ste
   skontrolovali chybu nástroja namiesto toho, aby ste ju považovali za platný výsledok.

Pri stdio prenáša stdout správy MCP. Diagnostické správy servera patria na stderr
namiesto toho. Proces čakajúci v termináli na vstup MCP nedokazuje ani zlyhanie, ani
úspech; na overenie zisťovania, vypisovania a volania použite klienta MCP.

Prepojenie aplikácie s kalkulačkou a zobrazenie jej chýb tu neboli
tu testované. Samostatný test neurčuje, ktorú revíziu bude vaša
nainštalovaná aplikácia používať.

## Krok 4: Konfigurácia autentifikácie a premenných prostredia

V prípade servera HTTP, ktorý vyžaduje overenie totožnosti, postupujte podľa poskytovateľových
pokynov. Uprednostnite hostiteľom podporovaný proces prihlasovania cez OAuth, keď poskytovateľ
vyžaduje OAuth, protokol na udeľovanie obmedzeného prístupu k službe. ID klienta OAuth
identifikuje klienta; nejde o prístupový
token a jeho samotné zadanie nedokončí autorizáciu.

Ak poskytovateľ výslovne vyžaduje hlavičku kľúča API, zadajte ju iba do
určenej konfigurácie servera a overte si, ako ju hostiteľ ukladá. Nevkladajte
tokeny do výziev, snímok obrazovky, zdrojového kódu ani zdieľanej konfigurácie. Používajte
HTTPS pre vzdialené koncové body; každý vývojový HTTP listener nechajte naviazaný na
loopback na počítači, na ktorom beží klient.

![Snímka obrazovky staršieho formulára HTTP servera zobrazujúceho URL, hlavičky a voliteľné pole ID klienta OAuth.](../../../../translated_images/sk/config-http.b30537274d2c549a.webp)

Táto staršia forma ilustruje polia špecifické pre transport, nie overenú podporu
toku OAuth každého poskytovateľa. Ukladanie prihlasovacích údajov, registrácia OAuth,
obnovovanie tokenov a autentifikované pripojenia tu neboli testované.

V prípade stdio odovzdajte požadované premenné prostredia podriadenému procesu namiesto toho
aby ste vkladali tajomstvá do jeho argumentov príkazového riadka. Nepredpokladajte, že sa zdedia ľubovoľné premenné
z interaktívneho shellu. Kalkulačka nevyžaduje žiadne tajomstvá.
Skontrolujte oprávnenia servera, aj keď sa nevyžadujú žiadne prihlasovacie údaje.

## Kompatibilitu protokolu skontrolujte samostatne

Táto [špecifikácia MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
je základom, nie všeobecným tvrdením o každom hostiteľovi a externej službe.

- [Verziovanie](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  každá moderná požiadavka obsahuje metadáta protokolu; neexistuje `initialize`
  úvodný handshake. Servery implementujú `server/discover`, ktorý môžu klienti použiť na
  zistenie podporovaných verzií a funkcií.
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  požiadavky používajú POST, hlavičky verzie a metódy a zodpovedajúce metadáta požiadavky.
  `tools/call` vyžaduje aj `Mcp-Name`. Protokolové relácie a starý prúd GET SSE
  sa odstránili. Odpoveď na požiadavku však stále môže byť prúdom SSE.
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  lokálny podproces komunikuje cez stdin a stdout. Samotný výber stdio
  neznamená výber moderného protokolu.

Zastaraná **SSE** možnosť prenosu nie je to isté ako odpoveď SSE na
požiadavku Streamable HTTP. Používajte ju iba vtedy, keď zámerne pripájate zastaranú
službu s kompatibilným klientom. Každé zastarané pripojenie zaznamenajte ako zastarané,
nie ako dôkaz modernej kompatibility.

Samostatný test kalkulačky kontroluje moderné zisťovanie a volania; nedokazuje
to, ktorú revíziu aplikácia vybrala. Pri vlastnom pripojení zaznamenajte zostavenie hostiteľa,
verziu servera, prenos, pozorovanú revíziu protokolu, argumenty nástrojov
a výsledok alebo chybu. Verzie SDK a zelený indikátor pripojenia nie sú dôkazom
na úrovni prenosu.

## Riešenie problémov

| Príznak | Čo skontrolovať |
| --- | --- |
| Microsoft Learn nie je uvedený | Pridajte ho ako vlastný HTTP server pomocou vyššie uvedenej adresy URL; skontrolujte pravidlá svojej organizácie a prístup k sieti. |
| Kalkulačka sa nespustí | Skontrolujte absolútne cesty k Pythonu a skriptu, vybratý prenos stdio a to, či sú závislosti nainštalované v danom prostredí Pythonu. Znova spustite príkaz pytest. |
| Test kalkulačky vyprší časový limit pri `server/discover` | Skontrolujte verzie Pythonu a SDK a zopakujte test. Test spúšťa server pomocou `-u`; ak problém pretrváva, zaznamenajte chybu namiesto toho, aby ste predpokladali, že pripojenie funguje. |
| Pripojenie aplikácie ku kalkulačke vyprší časový limit | Skontrolujte, či `-u` predchádza ceste k skriptu v argumentoch servera aplikácie. Ak pripojenie stále zlyháva, skontrolujte stav servera a chybu. |
| Nástroj nie je dostupný v chate | Skontrolujte stav servera a povolené nástroje v časti **Nainštalované**, a potom skontrolujte výzvu na udelenie povolenia alebo chybu. Overte, či chat používa prostredie, v ktorom je server dostupný. |
| Odpoveď neobsahuje volanie nástroja | Výslovne požiadajte o pomenovaný nástroj a skontrolujte jeho vyvolanie. Odpoveď bez použitia nástroja nepovažujte za úspešné pripojenie. |
| Delenie nulou vráti chybu | Je to očakávané: ukážková implementácia odmieta nulového deliteľa. Skúste nenulového deliteľa, aby ste získali úspešný výsledok. |

Nevypínajte overovanie TLS ani nezdieľajte prihlasovacie údaje, aby ste obišli chybu.

## Zhrnutie

Naučili ste sa nakonfigurovať hostovaný HTTP server a lokálny stdio server,
a potom rozlíšiť skutočné volanie nástroja od neoverenej odpovede. Kontrolujte
autentifikáciu, povolenia nástrojov a kompatibilitu protokolu oddelene
pri pripájaní vlastných služieb.

Ako záverečnú kontrolu vysvetlite, prečo úspešný `add` výsledok nedokazuje, že aplikácia
použila `2026-07-28`: kompatibilné staršie pripojenie mohlo priniesť rovnaký výsledok.
Po dokončení vypnite alebo odstráňte server kalkulačky v **Prispôsobiť** >
**Nainštalované** ak ho už nepotrebujete.

Vráťte sa k [prehľadu modulu](../README.md#finish-the-journey) a vyberte si
ďalší projekt alebo sa podeľte o to, čo ste sa naučili.

## Ďalšie zdroje

- [Prispôsobte aplikáciu GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [Referenčná príručka konfigurácie úložiska aplikácie](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  Používa `.github/github-app.yml` na nastavenia úložiska aplikácie; nepredpokladajte, že ide o
  schému konfigurácie servera MCP.
- [Server MCP pre Microsoft Learn](https://learn.microsoft.com/en-us/training/support/mcp)
- [Komunikačné kanály komunity MCP](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->