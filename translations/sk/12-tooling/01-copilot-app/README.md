# Používanie serverov MCP v aplikácii GitHub Copilot

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Predchádzajúce:** [Prehľad modulu 12](../README.md)

**Úroveň:** Stredne pokročilá. **Čas:** 45–90 minút, bez započítania inštalácie,
sťahovania závislostí a zriaďovania cloudových služieb.

Pripojte server dokumentácie a lokálnu kalkulačku k
[aplikácii GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Aplikácia je **hostiteľom**: jej klient MCP sa pripája ku každému serveru a sprístupňuje vybrané
nástroje dostupné agentovi. **Nástroj** je operácia, ktorú server ponúka, napríklad
sčítanie dvoch čísel. Samotná výzva nedokazuje, že sa nástroj spustil; skontrolujte
volanie nástroja a jeho výsledok.

Cvičenia používajú dva spôsoby komunikácie, nazývané **transporty**. HTTP sa pripája
ku koncovému bodu siete alebo URL. Pri **stdio**, aplikácia spustí lokálny serverový
proces a vymieňa si správy prostredníctvom svojho štandardného vstupu a výstupu.

## Vzdelávacie ciele

- Vyhľadávajte a spravujte servery MCP v aplikácii.
- Pripojte hostovaný server dokumentácie a skontrolujte výsledky jeho nástrojov.
- Zaregistrujte lokálny server stdio so spustiteľným súborom a argumentmi.
- Rozlišujte nastavenia prenosu, autentifikáciu a kompatibilitu protokolu.

## Skôr než začnete

Potrebujete [aplikáciu GitHub Copilot](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
účet, do ktorého ste prihlásení a ktorý má povolené jej používanie, a povolenie pridávať servery MCP.
Cvičenie Microsoft Learn vyžaduje prístup na internet. Cvičenie s kalkulačkou
vyžaduje lokálnu reláciu, klon tohto repozitára a CPython 3.13.17.
Cloudové zdroje ani kľúče API nie sú potrebné.

Pri lokálnom cvičení vytvorte virtuálne prostredie a nainštalujte
[závislosti ukážky kalkulačky](../../03-GettingStarted/samples/python/README.md).
Aplikácia nemusí zdediť aktivované prostredie vášho terminálu ani pracovný
adresár, preto si zaznamenajte absolútne cesty k jej spustiteľnému súboru Pythonu a k
`mcp_calculator_server.py`.

Postupujte podľa [pokynov na prispôsobenie aplikácie](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Snímky obrazovky zobrazujú staršie rozloženie. Aktuálne rozhranie aplikácie a jeho pripojenie
k týmto serverom sa tu netestovali, takže označenia a výzvy sa môžu líšiť.
Ak vám v tom bráni politika organizácie, požiadajte správcu.

## Krok 1: Nájdite ovládacie prvky MCP

1. V bočnom paneli aplikácie vyberte **Prispôsobiť**, potom **MCP**.
2. Prehľadajte dostupné servery alebo vyberte možnosť pridať vlastný server.
3. Ak chcete spravovať už nainštalovaný server, otvorte **Nainštalované**.

Servery MCP nakonfigurované v repozitári aj cez CLI sú dostupné aj aplikácii,
podľa oficiálnych pokynov. Pred
zmenou skontrolujte rozsah konfigurácie: osobná inštalácia a server definovaný v repozitári nie sú
rovnakým nastavením. Nekopírujte nastavenia VS Code do aplikácie ani nepredpokladajte, že každý klient
používa rovnakú schému konfigurácie.

Pred inštaláciou skontrolujte vydavateľa servera, zdroj, požadovaný prístup a príkaz na spustenie
pred inštaláciou. Lokálny server spúšťa kód na počítači, z ktorého sa spustí.
Povoľte iba nástroje potrebné na cvičenie a pred
povolením vykonávania. Nepredpokladajte, že pridaním servera získate neobmedzený prístup
ani že každá verzia aplikácie vyžaduje reštart; skontrolujte jej stav a postup na opätovné načítanie podľa
pokynov.

## Krok 2: Pripojte sa k Microsoft Learn

Služba [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
vyhľadáva v oficiálnej dokumentácii a získava články a ukážky kódu. Jeho
publikovaný koncový bod používa Streamable HTTP a nevyžaduje overenie totožnosti.
Streamable HTTP môže vrátiť odpoveď ako prúd udalostí. Udalosti odosielané serverom
(SSE) je formát používaný pre takýto prúd; starší prenos SSE je
samostatná možnosť.

1. V **Prispôsobiť** > **MCP**, vyhľadajte Microsoft Learn. Ak je uvedený, vyberte
   ho a skontrolujte výzvy na inštaláciu. Ak nie je uvedený, pridajte vlastný
   server pomocou týchto hodnôt:

   | Nastavenie | Hodnota |
   | --- | --- |
   | Názov | `Microsoft Learn` |
   | Prenos | HTTP (Streamable HTTP), nie zastaraný prenos SSE |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | Autentifikácia | Žiadna; nepridávajte prihlasovacie údaje |

2. Potvrďte koncový bod a dokončite inštaláciu. V časti **Nainštalované**, skontrolujte
   stav pripojenia a všetky nahlásené chyby.
3. V chate, v ktorom je server dostupný, odošlite:

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. Skontrolujte volanie nástroja, jeho argumenty a vrátené dokumentačné
   odkazy. Odpoveď modelu bez výsledku nástroja nie je dôkazom, že
   toto pripojenie fungovalo. Ak nástroj nie je dostupný, skontrolujte stav servera,
   obmedzenia zásad a chyby namiesto toho, aby ste odpoveď považovali za úspech.

Koncový bod vrátil výsledky pomocou zastaranej `2025-03-26` revízie.
Jeho podpora pre `2026-07-28` nebola potvrdená; úspešné vyhľadávanie
nepotvrdzuje, ktorú revíziu vaša aplikácia použila.

Otvorenie koncového bodu v prehliadači nie je test MCP. Dokumentácia Learn
uvádza, že prístup cez prehliadač môže vrátiť HTTP 405. Neúspešné pripojenie tiež nie je
dôvodom na vypnutie overovania TLS ani na pridanie prihlasovacích údajov do tohto verejného koncového bodu.

## Krok 3: Pripojte svoj vlastný stdio server

Použite [kalkulačku Pythonu](../../03-GettingStarted/samples/python/README.md).
Sprístupňuje `add`, `subtract`, `multiply`, a `divide`, a nevyžaduje kľúč API
ani databázu.

1. V termináli prejdite do `03-GettingStarted/samples/python` vo svojom klone,
   aktivujte virtuálne prostredie opísané v ukážkovom súbore README a spustite:

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   Rovnaké príkazy fungujú v systémoch macOS a Linux po aktivácii prostredia.
   Očakávajte `1 passed`. Test spustí kalkulačku pomocou Pythonu s jeho `-u` voľbou
   pre nebufferovaný výstup. Testuje kalkulačku cez stdio, nie jej spojenie
   s aplikáciou. Pred pokračovaním vyriešte všetky problémy so závislosťami alebo testami.
2. V časti **Prispôsobiť** > **MCP**, pridajte vlastný server s nasledujúcimi nastaveniami.
   Presné názvy polí závisia od verzie aplikácie; na staršom obrázku nižšie
   sa používa transport stdio **Miestny**.

   | Nastavenie | Hodnota |
   | --- | --- |
   | Názov | `Calculator` |
   | Transport | stdio (Miestny), nie HTTP ani zastaraný SSE |
   | Príkaz | Absolútna cesta k spustiteľnému súboru Pythonu vo vašom virtuálnom prostredí |
   | Argumenty | `-u`a potom absolútna cesta k `mcp_calculator_server.py`ako dva argumenty |
   | Premenné prostredia | Tento príklad žiadne nevyžaduje |

   Napríklad v systéme Windows môže byť príkaz
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   a argumentom skriptu môže byť
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   Obe cesty nahraďte svojimi skutočnými cestami. Ak cesta obsahuje medzery, ponechajte
   spustiteľný súbor oddelený od jeho argumentov. Pred cestu k skriptu zadajte `-u` a cestu k skriptu ponechajte ako jeden argument podľa nastavení formulára na zadávanie argumentov
   pravidiel. Tým nakonfigurujete proces servera aplikácie oddelene od testu.
   Táto konfigurácia nastavuje proces servera aplikácie oddelene od testu.

   ![Snímka obrazovky staršieho formulára na pridanie vlastného servera, ktorá zobrazuje miestny transport, príkaz, argumenty a premenné prostredia.](../../../../translated_images/sk/config-stdio.7f605ca4d41a23a1.webp)

   Zástupné hodnoty pre súborový server na snímke obrazovky nie sú určené pre toto cvičenie s kalkulačkou.
   Hostiteľská aplikácia spustí proces stdio; nespúšťajte samostatný HTTP listener ani nezadávajte URL.
   Mimo systému Windows vyberte spustiteľný súbor Pythonu vo svojom virtuálnom prostredí
   pre daný operačný systém.

3. Uložte konfiguráciu a skontrolujte stav servera a sprístupnené nástroje.
4. V chate, v ktorom je server dostupný, odošlite:

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. Potvrďte, že `add` volanie sa skutočne vykonalo s týmito argumentmi a
   vrátilo `8`Voliteľne zopakujte postup s `divide`pomocou `a=10` a `b=0`a
   skontrolujte chybu nástroja namiesto toho, aby ste ju považovali za platný výsledok.

Pri stdio prenáša stdout správy MCP. Diagnostika servera patrí na stderr
namiesto toho. Proces čakajúci v termináli na vstup MCP nedokazuje zlyhanie ani
úspech; na overenie zisťovania, výpisu a volania použite klienta MCP.

Prepojenie aplikácie s kalkulačkou ani spôsob zobrazovania chýb pri ňom tu neboli
testované. Samostatný test nedokazuje, akú revíziu bude používať vaša
nainštalovaná aplikácia.

## Krok 4: Konfigurácia autentifikácie a premenných prostredia

Pri serveri HTTP, ktorý vyžaduje autentifikáciu, sa riaďte pokynmi jeho
poskytovateľa. Uprednostnite podporovaný spôsob prihlásenia cez OAuth na hostiteľovi, keď poskytovateľ
vyžaduje OAuth, protokol na udeľovanie obmedzeného prístupu k službe. ID klienta OAuth
identifikuje klienta; nejde o prístupový
token a jeho samotné zadanie nedokončí autorizáciu.

Ak poskytovateľ výslovne vyžaduje hlavičku s kľúčom API, zadajte ju iba do
určenej konfigurácie servera a overte, ako ju hostiteľ ukladá. Nevkladajte
tokeny do výziev, snímok obrazovky, zdrojového kódu ani zdieľanej konfigurácie. Používajte
HTTPS pre vzdialené koncové body; všetky vývojové HTTP listenery ponechajte naviazané na
rozhranie loopback na počítači, na ktorom je spustený klient.

![Snímka obrazovky staršieho formulára HTTP servera s URL, hlavičkami a voliteľným poľom ID klienta OAuth.](../../../../translated_images/sk/config-http.b30537274d2c549a.webp)

Táto staršia forma ilustruje polia špecifické pre prenos, nie overenú podporu
pre tok OAuth každého poskytovateľa. Ukladanie prihlasovacích údajov, registrácia OAuth,
obnovovanie tokenov a autentifikované pripojenia tu neboli testované.

Pri stdio odovzdajte podriadenému procesu potrebné premenné prostredia namiesto toho
aby ste vkladali tajomstvá do argumentov jeho príkazového riadka. Nepredpokladajte, že ľubovoľné premenné
z interaktívneho shellu sa dedia. Kalkulačka nevyžaduje žiadne tajomstvá.
Skontrolujte oprávnenia servera, aj keď nevyžaduje žiadne prihlasovacie údaje.

## Skontrolujte kompatibilitu protokolu samostatne

Táto [špecifikácia MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
je základným východiskom, nie všeobecným tvrdením o každom hostiteľovi a externej službe.

- [Verziovanie](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  každá moderná požiadavka obsahuje metadáta protokolu; neprebieha žiadne `initialize`
  dohodnutie spojenia. Servery implementujú `server/discover`, ktoré klienti môžu použiť na
  zistenie podporovaných verzií a možností.
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  požiadavky používajú hlavičky POST, version a method a zodpovedajúce metadáta požiadavky.
  `tools/call` vyžaduje aj `Mcp-Name`. Protokolové relácie a starý prúd GET SSE
  sa odstraňujú. Odpoveď na požiadavku môže byť stále prúdom SSE.
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  lokálny podriadený proces komunikuje cez stdin a stdout. Výber stdio
  sám osebe nevyberá moderný protokol.

Zastaralá **SSE** možnosť prenosu nie je to isté ako odpoveď SSE na
požiadavku Streamable HTTP. Použite ju iba vtedy, keď sa zámerne pripájate k zastaralej
službe prostredníctvom kompatibilného klienta. Každé zastarané pripojenie zaznamenajte ako zastarané,
nie ako dôkaz modernej kompatibility.

Samostatný test kalkulačky kontroluje moderné vyhľadávanie a volania; nepotvrdzuje
ktorú revíziu aplikácia vybrala. Pri vlastnom pripojení zaznamenajte hostiteľské
zostavenie, verziu servera, transport, pozorovanú revíziu protokolu, argumenty nástroja,
a výsledok alebo chybu. Verzie SDK a zelený indikátor pripojenia nie sú dôkazom na komunikačnej
linke.

## Riešenie problémov

| Príznak | Čo skontrolovať |
| --- | --- |
| Microsoft Learn nie je uvedený | Pridajte ho ako vlastný HTTP server pomocou vyššie uvedenej URL; skontrolujte zásady svojej organizácie a prístup k sieti. |
| Kalkulačka sa nespustí | Skontrolujte absolútne cesty k Pythonu a skriptu, vybratý transport stdio a to, či sú závislosti nainštalované v danom prostredí Pythonu. Znova spustite príkaz pytest. |
| Test kalkulačky prekročí časový limit pri `server/discover` | Skontrolujte verzie Pythonu a SDK a test zopakujte. Test spustí server pomocou `-u`; ak stále zlyhá, zaznamenajte chybu namiesto toho, aby ste predpokladali, že pripojenie funguje. |
| Časový limit pripojenia kalkulačky aplikácie vyprší | Skontrolujte, či `-u` predchádza ceste k skriptu v argumentoch servera aplikácie. Ak pripojenie stále zlyháva, skontrolujte stav servera a chybu. |
| Nástroj nie je dostupný v chate | Skontrolujte stav servera a povolené nástroje v **Nainštalované**, potom skontrolujte prípadnú výzvu na povolenie alebo chybu. Potvrďte, že chat používa prostredie, v ktorom je server dostupný. |
| Odpoveď neobsahuje volanie nástroja | Výslovne požiadajte o pomenovaný nástroj a skontrolujte jeho vyvolanie. Odpoveď bez použitia nástroja nepovažujte za úspešné pripojenie. |
| Delenie nulou vráti chybu | Toto sa očakáva: ukážka odmieta nulový deliteľ. Ak chcete dosiahnuť úspešný výsledok, skúste nenulový deliteľ. |

Nevypínajte overovanie TLS ani nezdieľajte prihlasovacie údaje, aby ste obišli chybu.

## Zhrnutie

Naučili ste sa nakonfigurovať hosťovaný HTTP server a lokálny server stdio,
a potom rozlišovať skutočné vyvolanie nástroja od neoverenej odpovede. Nezabúdajte
kontrolovať autentifikáciu, oprávnenia nástrojov a kompatibilitu protokolu samostatne
pri pripájaní vlastných služieb.

Ako záverečnú kontrolu vysvetlite, prečo úspešný `add` výsledok nedokazuje, že aplikácia
použila `2026-07-28`: kompatibilné staršie pripojenie mohlo priniesť rovnaký výsledok.
Po dokončení vypnite alebo odstráňte server kalkulačky v **Prispôsobiť** >
**Nainštalované** ak ho už nepotrebujete.

Vráťte sa na [prehľad modulu](../README.md#finish-the-journey) a vyberte si
ďalší projekt alebo sa podeľte o to, čo ste sa naučili.

## Ďalšie zdroje

- [Prispôsobenie aplikácie GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [Referenčná príručka konfigurácie úložiska aplikácie](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  Používa `.github/github-app.yml` na nastavenia úložiska aplikácie; nepredpokladajte, že ide o
  schému konfigurácie servera MCP.
- [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
- [Komunikačné kanály komunity MCP](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->