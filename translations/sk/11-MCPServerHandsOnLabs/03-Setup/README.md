# Nastavenie prostredia

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite CPython **3.13.17**, **mcp 2.3.0**, a voliteľný Inspector **2.18.0**.
Súbor [nastavenie riešenia](../solution/README.md) je záväzným návodom na spustenie.
Na laboratórne cvičenie si vyhraďte 45–90 minút, bez času na sťahovanie a zriaďovanie cloudových služieb.
Najprv si prečítajte [bezpečnostné pokyny](../02-Security/README.md) a pripravte si Python, Git a
editor. Databáza a Azure sú pri offline cvičení voliteľné.

## Ciele vzdelávania

- Nainštalovať a nakonfigurovať vývojové nástroje.
- Zriadiť prostriedky Azure potrebné na voliteľné cvičenia s poskytovateľom.
- Nastaviť PostgreSQL a voliteľné kontajnery.
- Overiť pripojenie pred použitím MCP.
- Riešiť problémy s konfiguráciou a závislosťami.
- Porozumieť štruktúre súborov a vývojovému postupu.

## Začnite offline

Nainštalujte podporovanú verziu CPythonu z
[stránky na stiahnutie Pythonu](https://www.python.org/downloads/release/python-31317/).
Použite Git a editor. V koreňovom priečinku úložiska v PowerShelli spustite:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Overte, že interpreter vypisuje `3.13.17`. Offline testovacia súprava používa závislosti určené iba na testovanie spolu so skutočnou súpravou SDK MCP. Nepotrebuje databázové
ani externé/cloudové
poverenia. Ak nie je k dispozícii
`TEST_DATABASE_URL`, očakáva sa, že živý test RLS bude preskočený; nejde o úspešne overené RLS.

V systéme macOS/a Linuxe použite rovnaké príkazy, pričom `.venv/bin/python` namiesto
cesty k spustiteľnému súboru systému Windows použite cestu k adresáru/a syntax premenných prostredia príslušnú vášmu shellu.
Pri riešení problémov so sťahovaním balíkov nevypínajte overovanie certifikátov.

## Nakonfigurujte skutočnú databázu

Použite **vyhradenú, dočasnú** databázu PostgreSQL s nainštalovaným pgvector.
Dostupnosť verzií PostgreSQL a pgvector sa líši podľa poskytovateľa a
spôsobu inštalácie. Použite
[cvičenie s databázou](../04-Database/README.md) na vytvorenie schémy, naplnenie údajmi a
vytvorenie obmedzeného prihlasovacieho účtu. Zabezpečenie transportnej vrstvy ((TLS)) chráni sieťovú
komunikáciu medzi aplikáciou a databázovou službou.

Skopírujte `.env.example` do `.env` ako referenčný príklad vlastnej konfigurácie. Python
tento súbor nenačítava automaticky. Hodnoty zadajte cez shell alebo pomocou
mechanizmu tajných údajov vášho hostiteľa/. `.env` je vylúčený z Gitu a vynechaný z
kontextu zostavenia kontajnera. Premenná prostredia je pomenovaná hodnota odovzdaná
procesu; názov zdroja údajov ((DSN)) je pripájací reťazec, ktorý identifikuje
databázu a prihlasovací účet.

Nastavte `DATABASE_URL` na DSN obmedzeného prihlasovacieho účtu pre beh aplikácie a nastavte
`ALLOWED_STORES=seattle` v dôveryhodnej konfigurácii procesu. Heslá neukladajte
do histórie príkazov ani do súboru sledovaného systémom správy verzií. Vo VS Code použite konfiguráciu s výzvami
v [cvičení 09](../09-VS-Code/README.md).

## Microsoft Foundry pridajte, len keď ho potrebujete

Predajná/schéma/a nástroje na kontrolu stavu nepotrebujú nasadený model na tvorbu vektorových reprezentácií. Vyhľadávanie a
príjem údajov ho potrebujú. Postupujte podľa schváleného procesu zriaďovania vo vašej organizácii:

1. Vyberte požadované predplatné Azure, oblasť, skupinu prostriedkov a rozpočet.
1. Zriaďte prostriedok Azure OpenAI v Microsoft Foundry a nasaďte
   model na tvorbu vektorových reprezentácií, ktorý podporuje požadovaných 1536 dimenzií v ukážke.
1. Udeľte identite/načítavania údajov minimálne potrebné oprávnenia, napríklad
   `Cognitive Services OpenAI User`, obmedzené na daný prostriedok.
1. Nastavte `AZURE_OPENAI_ENDPOINT` na koncový bod prostriedku a
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` na **názov vášho nasadenia**.
1. Prihláste sa lokálne pomocou schválenej identity Azure CLI alebo použite spravovanú
   identitu v schválenom prostredí Azure.

Koncový bod prostriedku nie je URL projektu Foundry. Neodhadujte názov
nasadenia modelu, jeho dostupnosť, limity tokenov ani cenu na základe ukážky.
Postupujte podľa pokynov v [aktuálnom sprievodcovi pre vektorové reprezentácie](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
Zriaďovanie cloudových prostriedkov a spoplatnené volania sú voliteľné cvičenia, nie súčasť
predvoleného testovacieho príkazu.

## Voliteľný postup s kontajnermi

Použite [poskytnutý súbor Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) ako cvičenie na lokálne zabalenie aplikácie stdio. Pred spustením si prečítajte
Prečítajte si [obmedzenia nasadenia](../10-Deployment/README.md)
pred jeho spustením. Inštalácia Dockeru, povolenie virtualizácie ani nasadenie
cloudovej infraštruktúry nie sú pre offline postup potrebné.

## Riešte problémy po jednotlivých vrstvách

| Príznak | Kontrola |
| --- | --- |
| Chyba pri importe SDK | Overte vybraný interpreter a `mcp==2.3.0` v danom prostredí. |
| Chýba premenná prostredia | Zadajte dôveryhodné hodnoty pre `DATABASE_URL` a `ALLOWED_STORES`; nepridávajte príliš povoľujúce predvolené hodnoty. |
| Prístup k databáze zlyháva | Samostatne overte heslo, TLS, sieťovú trasu, členstvo v rolách, schému a inštaláciu pgvector. |
| Prázdny výkaz | Overte syntetické počiatočné údaje, dátumy a oprávnený obchod. Nevypínajte RLS. |
| Chyba poskytovateľa 401/403 | Skontrolujte samostatne cieľovú skupinu tokenu poskytovateľa a rolu identity obmedzenú na daný prostriedok. |
| Chyba poskytovateľa 404 | Skontrolujte koncový bod prostriedku a skutočný názov nasadenia. |
| Chyba rozmeru vektora | Zlaďte schému, načítavanie údajov, vektory dopytov a konfiguráciu nasadenia. Po zmene modelu údaje načítajte znova. |
| Hostiteľ používa starý protokol | Aktualizujte hostiteľa alebo použite oficiálneho klienta; nevracajte túto ukážku k výmene úvodných správ. |

## Cvičenie

Spustite offline postup v novom virtuálnom prostredí. Zaznamenajte interpreter,
verziu SDK, výsledok príkazu a výslovne preskočené testy. Potom sa rozhodnite, či
zriadite externé služby; tieto výsledky evidujte oddelene od offline overení.

Skontrolujte výsledok: pytest by sa mal dokončiť bez chýb. Ak nie je k dispozícii
`TEST_DATABASE_URL`, živý test databázy sa preskočí; toto preskočenie nedokazuje,
že izolácia v PostgreSQL funguje.

## Čo ste sa naučili

Užitočné nastavenie sa začína opakovateľným lokálnym overením, nie nasadením do cloudu.
[Predchádzajúce: bezpečnosť](../02-Security/README.md) |
[Nasledujúce: návrh databázy](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->