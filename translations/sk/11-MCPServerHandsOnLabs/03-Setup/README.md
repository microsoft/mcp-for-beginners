# Nastavenie prostredia

Táto lekcia sa riadi [špecifikáciou MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite CPython **3.13.17**, **mcp 2.3.0**, a voliteľný Inspector **2.18.0**.
Toto [nastavenie riešenia](../solution/README.md) je autoritatívnym návodom na spustenie.
Na laboratórnu úlohu si vyhraďte 45 až 90 minút, bez započítania sťahovania a zriaďovania cloudových zdrojov.
Najprv si prečítajte [bezpečnostné pokyny](../02-Security/README.md) a pripravte si Python, Git a
editor. Databáza a Azure sú pri offline cvičení voliteľné.

## Ciele vzdelávania

- Nainštalovať a nakonfigurovať vývojové nástroje.
- Zriadiť zdroje Azure potrebné na voliteľné cvičenia s poskytovateľom.
- Nastaviť PostgreSQL a voliteľné kontajnery.
- Pred použitím MCP overiť pripojenie.
- Riešiť problémy s konfiguráciou a závislosťami.
- Porozumieť štruktúre súborov a vývojovému postupu.

## Začnite offline

Nainštalujte podporovanú verziu CPythonu z lokality
[na stiahnutie Pythonu](https://www.python.org/downloads/release/python-31317/).
Použite Git a editor. V koreňovom priečinku úložiska spustite v PowerShelli:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Overte, že interpret vypisuje `3.13.17`. Offline sada testov používa iba
externé závislosti určené na testovanie a skutočnú súpravu SDK MCP. Nepotrebuje prihlasovacie údaje k databáze/ani ku cloudu
. Bez
`TEST_DATABASE_URL`sa očakáva explicitne preskočený živý test RLS; nejde o úspešný test RLS.

V systéme macOS/a Linux použite rovnaké príkazy s `.venv/bin/python` namiesto
cesty k spustiteľnému súboru systému Windows a syntaxou premenných adresára/vášho shellu.
Pri oprave sťahovania balíka nevypínajte overovanie certifikátov.

## Nakonfigurujte skutočnú databázu

Použite **vyhradenú, dočasnú** databázu PostgreSQL s nainštalovaným pgvector.
Dostupnosť verzií PostgreSQL a pgvector sa líši podľa poskytovateľa a
spôsobu inštalácie. Pomocou
[laboratórnej úlohy s databázou](../04-Database/README.md) vytvorte schému, naplňte ju dátami a
vytvorte obmedzené prihlasovacie konto. Zabezpečenie na transportnej vrstve ((TLS)) chráni sieťovú
komunikáciu medzi aplikáciou a databázovou službou.

Skopírujte `.env.example` do `.env` ako referenciu pre vlastnú konfiguráciu. Python
tento súbor nenačíta automaticky. Hodnoty zadajte cez shell alebo pomocou
mechanizmu tajných údajov/hostiteľa. `.env` je ignorovaný systémom Git a vylúčený z kontextu zostavenia
kontajnera. Premenná prostredia je pomenovaná hodnota poskytnutá procesu; názov zdroja údajov
(DSN) (je pripájací reťazec, ktorý identifikuje) databázu a prihlasovacie konto.
databázu a prihlasovacie konto.

Nastavte `DATABASE_URL` na DSN obmedzeného prihlasovacieho konta používaného za behu a nastavte
`ALLOWED_STORES=seattle` v dôveryhodnej konfigurácii procesu. Heslá neuvádzajte
v histórii príkazov ani v súbore sledovanom systémom správy verzií. Vo VS Code použite konfiguráciu
založenú na výzve [v laboratórnej úlohe 09](../09-VS-Code/README.md).

## Microsoft Foundry pridajte iba v prípade potreby

Nástroje pre predajné/schémy/a stav systému nepotrebujú nasadenie modelu na vkladanie. Vyhľadávanie a
príjem dát ho potrebujú. Použite schválený postup zriaďovania vo vašej organizácii:

1. Vyberte zamýšľané predplatné Azure, oblasť, skupinu zdrojov a rozpočet.
1. V Microsoft Foundry zriaďte zdroj Azure OpenAI a nasaďte
   model na vkladanie, ktorý podporuje požadovaných 1536 dimenzií v ukážke.
1. Udeľte identite používané za behu/na príjem dát minimálne potrebné oprávnenia, napríklad
   `Cognitive Services OpenAI User`, s rozsahom obmedzeným na daný zdroj.
1. Nastavte `AZURE_OPENAI_ENDPOINT` na koncový bod zdroja a
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` na **názov vášho nasadenia**.
1. Prihláste sa lokálne pomocou schválenej identity Azure CLI alebo použite spravovanú
   identitu v schválenom prostredí Azure.

Koncový bod zdroja nie je URL adresa projektu Foundry. Názov, dostupnosť ani limity tokenov či cenu nasadenia modelu neodhadujte podľa príkladu.
nasadenia modelu, jeho dostupnosti, limitov tokenov ani ceny na základe príkladu.
Postupujte podľa [aktuálnej príručky pre vkladanie](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
Zriaďovanie cloudových zdrojov a spoplatnené volania sú voliteľné cvičenia, nie súčasť
predvoleného testovacieho príkazu.

## Voliteľný postup práce s kontajnermi

Použite [poskytnutý súbor Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) ako miestne cvičenie s balením pre stdio
a pred spustením si prečítajte [obmedzenia nasadenia](../10-Deployment/README.md)
Pred cestou offline nie je potrebné inštalovať Docker, povoliť virtualizáciu ani nasadzovať
cloudovú infraštruktúru.

## Riešte problémy po jednotlivých vrstvách

| Príznak | Kontrola |
| --- | --- |
| Chyba pri importe SDK | Overte vybratý interpret a `mcp==2.3.0` jeho prostredie. |
| Chýbajúca premenná prostredia | Zadajte dôveryhodné hodnoty pre `DATABASE_URL` a `ALLOWED_STORES`; nepridávajte príliš povoľujúce predvolené hodnoty. |
| Prístup k databáze zlyhá | Samostatne overte heslo, TLS, sieťovú trasu, členstvo v rolách, schému a inštaláciu pgvector. |
| Prázdna zostava | Overte syntetické počiatočné údaje, dátumy a autorizovaný obchod. Nevypínajte RLS. |
| 401 od poskytovateľa/403 | Skontrolujte samostatne cieľovú skupinu tokenu poskytovateľa a rolu identity priradenú k danému zdroju. |
| 404 od poskytovateľa | Skontrolujte koncový bod zdroja a skutočný názov nasadenia. |
| Chyba dimenzie vektora | Zlaďte schému, príjem dát, vektory dotazov a konfiguráciu nasadenia. Po zmene modelu znova prijmite dáta. |
| Hostiteľ používa starý protokol | Aktualizujte hostiteľa alebo použite oficiálneho klienta; neupravujte túto ukážku tak, aby znovu používala nadviazanie spojenia. |

## Cvičenie

Spustite offline postup v novom virtuálnom prostredí. Zaznamenajte interpret,
verziu SDK, výsledok príkazu a explicitne preskočené testy. Potom sa rozhodnite, či
zriadite externé služby; tieto výsledky oddeľte od offline dôkazov.

Skontrolujte výsledok: pytest by sa mal dokončiť bez zlyhaní. Bez
`TEST_DATABASE_URL`sa živý test databázy preskočí; toto preskočenie nedokazuje,
že izolácia PostgreSQL funguje.

## Čo ste sa naučili

Užitočné nastavenie sa začína reprodukovateľnou lokálnou kontrolou, nie nasadením v cloude.
[Predchádzajúce: zabezpečenie](../02-Security/README.md) |
[Nasledujúce: návrh databázy](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->