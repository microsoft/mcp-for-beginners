# Zabezpečte pokročilú aplikáciu MCP

Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Príklady v Pythone používajú **3.13.17** a `mcp` **2.3.0**. Chránená ukážka v jazyku Java
používa Javu **25.0.5.1+2**, Spring AI **2.1.0**, a MCP Java SDK **2.2.0**.
Pozrite si [pripnuté verzie v Pythone](../../../../05-AdvancedTopics/requirements.txt) a
[ukážku OAuth](../mcp-oauth2-demo/README.md) pre kompletné nastavenie.

**Fáza 5 · Pokročilá úroveň · Odhadovaný čas 60–120 minút**, bez nastavenia, sťahovania,
a zriaďovania cloudových služieb. Najprv dokončite [zabezpečenie modulu 02](../../02-Security/README.md),
[jednoduché overovanie](../../03-GettingStarted/11-simple-auth/README.md),
a lekcie [OAuth](../mcp-oauth2-demo/README.md) a
[Entra ID](../mcp-security-entra/README.md) vo fáze 3.

Rozhodnutie o autorizácii zisťuje, či autentifikovaný volajúci môže vykonať
operáciu. Súhlas zaznamenáva udelenie povolenia osobou; nenahrádza
kontrolu autorizácie na strane servera. Falšovanie požiadaviek na strane servera (SSRF) nastáva
keď útočník prinúti server načítať neúmyselne zvolenú sieťovú adresu.
Falšovanie požiadaviek medzi lokalitami (CSRF) oklame prehliadač, aby odoslal nechcenú
požiadavku pomocou už existujúcich prihlasovacích údajov používateľa.
Požiadavka s viacerými kolami komunikácie (MRTR) umožňuje serveru vyžiadať si vstup skôr, než klient
zopakuje operáciu s odpoveďou.

## Ciele vzdelávania

- Oddeľte autentifikáciu, autorizáciu, súhlas a bezpečnosť modelu.
- Uplatňujte aktuálne požiadavky na zisťovanie OAuth a tokeny viazané na zdroj.
- Zabráňte správaniu zmäteného zástupcu, prenášaniu tokenov, SSRF a zneužívaniu obslužných funkcií.
- Obmedzte vykonávanie nástrojov a s načítanými pokynmi zaobchádzajte ako s nedôveryhodnými údajmi.
- Naplánujte prevádzkové monitorovanie a opatrenia na kontrolu dodávateľského reťazca bez preháňania rozsahu pokrytia.

## Identifikujte hranice dôvery

Hostiteľ MCP obsahuje klientske komponenty, ktoré komunikujú so servermi. Model môže
navrhnúť volanie nástroja, no za pravidlá naďalej zodpovedajú hostiteľ a server.
Popisy nástrojov, prompty a anotácie výstupov nie sú autorizáciou.
Autentifikujte volajúceho, skontrolujte oprávnenia pre danú operáciu a validujte jej
argumenty, získajte požadovaný súhlas a až potom ju vykonajte.

Pri stdio hostiteľ spustí lokálny proces a poskytne prihlasovacie údaje prostredníctvom
jeho prostredia alebo mechanizmu tajomstiev. Toky HTTP OAuth nie sú mechanizmom
autentifikácie pre stdio. Lokálny proces stále potrebuje izoláciu súborového systému,
minimálne oprávnenia a skontrolovanú konfiguráciu spustenia.

## Kontrolný zoznam autorizácie HTTP

Používajte normatívnu
[špecifikáciu autorizácie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
spolu s
[osvedčenými bezpečnostnými postupmi](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

| Hranica | Požadované správanie implementácie |
| --- | --- |
| Zisťovanie zdrojov | Metadáta RFC 9728 a verejná výzva 401 |
| Zisťovanie vydavateľa | Overiť podľa RFC 8414/metadáta vydavateľa OpenID Connect |
| Tok v prehliadači | PKCE S256, state a presné registrované URI presmerovania |
| Cielenie tokenu | RFC 8707 `resource` pre kanonický zdroj MCP |
| Odpoveď autorizácie | Naviazať na očakávaného vydavateľa; overiť prítomné `iss` |
| Deklarovanú `iss` podporu | Odmietnuť chýbajúce `iss` keď je podpora deklarovaná |
| Overenie tokenu | Podpis, vydavateľ, publikum, platnosť, rozsahy alebo roly |
| Ukladanie poverení | Izolovať poverenia podľa vydavateľa autorizačného servera |
| Registrácia klienta | CIMD alebo predregistrácia; DCR je zastarané |

Pre interaktívnych klientov použite tok autorizačného kódu s PKCE S256. Posielajte
RFC 8707 `resource` v autorizačných požiadavkách aj v požiadavkách na token. Zaznamenajte
očakávaného vydavateľa spolu s transakciou PKCE a prípadnú hodnotu v odpovedi porovnajte
`iss` presnou zhodou reťazcov pred uplatnením autorizačného kódu. Ak metadáta nastavujú
`authorization_response_iss_parameter_supported: true`, odmietnite aj chýbajúcu hodnotu
`iss` tiež. Overte token a oprávnenia špecifické pre danú operáciu pri každej
požiadavke na zdroj, nielen počas zisťovania.

Uprednostnite dokumenty metadát ID klienta (CIMD) ak sú podporované, alebo
predregistráciu. Po zmene vydavateľa nepoužívajte poverenia klienta opakovane.

CIMD nezaručuje bezpečnosť ľubovoľných metadát HTTPS. Obmedzte veľkosť a čas načítavania,
overte presmerovania, zistite cieľové adresy a znova ich overte a blokujte
súkromné ciele, ciele typu loopback a link-local a ciele cloudových metadát, pokiaľ ich výslovne
nepovolí samostatná politika lokálneho vývoja. Rovnaké ochrany proti SSRF uplatnite
na metadáta zdrojov, metadáta vydavateľa a načítavanie URL iniciované nástrojmi.

Verejní klienti nedokážu uchovávať tajný kľúč klienta. Dôverní klienti musia chrániť
svoje prihlasovacie údaje, ideálne prostredníctvom spravovanej identity alebo bezpečného úložiska
poverení. Nepoužívajte schopnosť modelu zopakovať tajný údaj ako spôsob overenia.

## Bez preposielania tokenov

Server MCP musí odmietnuť tokeny, ktoré neboli vydané pre jeho vlastnú cieľovú skupinu zdrojov.
Neprijímajte token určený pre Microsoft Graph alebo Foundry a nepreposielajte ho
nezmenený. Získajte samostatné poverenie pre nadväzujúcu službu prostredníctvom výslovne
autorizovanej výmeny, delegovaného toku alebo identity úlohy. Vynucujte autorizáciu operácie MCP aj autorizáciu
nadväzujúceho rozhrania API.

Ak fungujete ako proxy OAuth, získajte **súhlas pre každého klienta pred** spustením
nadväzujúceho toku. Súhlas naviažte na používateľa, ID klienta, rozsahy a presnú
URI presmerovania. Súbor cookie so súhlasom u nadradeného poskytovateľa neoprávňuje
novo zaregistrovaného klienta MCP. Použite ochranu CSRF, jednorazový stav, zabezpečené
súbory cookie a ochranu pred vložením do rámca pri udeľovaní súhlasu v prehliadači.

## Bezstavový neznamená bez potreby povolenia

V aktuálnom jadre neexistuje protokolová relácia ani inicializačné nadviazanie spojenia.
Každá požiadavka prenáša verziu a možnosti v `_meta`; smerovanie HTTP používa
`Mcp-Method` a `Mcp-Name` tam, kde sa to vyžaduje. Tieto polia sú nedôveryhodné metadáta,
nie identita. Nikdy neautorizujte na základe názvu klienta, ID pripojenia ani zapamätanej
relácie.

Tento [kontextový príklad](../../../../05-AdvancedTopics/samples/advanced_server.py) demonštruje explicitné
identifikátory vydané serverom s dobou platnosti, možnosťou odvolania a kontrolou vlastníka. Ich väzba na používateľa OS
sa vzťahuje iba na lokálne stdio. Vzdialený server musí naviazať tieto identifikátory na
overenú identitu a pri každom použití znova overiť oprávnenie podľa zdieľaného úložiska. Odolnosť voči uhádnutiu
sama osebe nepredstavuje autorizáciu.

MRTR `requestState` je pod kontrolou útočníka, keď ho klient vráti.
Chráňte stav ovplyvňujúci obchodnú logiku väzbami na integritu, identitu, operáciu,
parameter a dobu platnosti. Pridajte na strane servera vynucovanie jednorazového použitia pre
jednorazové akcie. Nepovažujte vyžiadanie údajov z formulára za náhradu za
autentifikáciu alebo schválenie vedľajšieho účinku.

## Miestne ovládacie prvky dopravy

Tento [testovací HTTP server](../../../../05-AdvancedTopics/samples/http_server.py) počúva na `127.0.0.1`
a umožňuje explicitné zoznamy povolených hodnôt hlavičiek Host a Origin. Sprístupňuje iba aritmetické
operácie a je **nie** zabezpečeným produkčným koncovým bodom. Kontroly loopback adresy a Origin
zmierňujú útoky DNS rebinding; nenahrádzajú autentifikáciu.

Použite [uvítanie OAuth](../mcp-oauth2-demo/README.md) pre chránený lokálny
tok medzi strojmi. Jeho testy overujú skutočné vydávanie tokenov, odmietnutie nesprávneho
zdroja, kontroly vydavateľa a publika a volania nástrojov oficiálneho SDK.
Nie je to produkčný autorizačný server ani implementácia prihlasovania cez prehliadač.

## Bezpečnosť modelov a nástrojov

Považujte úryvky z vyhľadávania, dokumenty, výstup nástrojov a argumenty agentov za
nedôveryhodné údaje. Oddeľujte pokyny, zachovávajte pôvod, povoľujte iba
nástroje a cieľové miesta a vyžadujte výslovné schválenie citlivých akcií.
Obmedzte veľkosť vstupu, veľkosť výstupu, súbežnosť, čas vykonávania a náklady poskytovateľa.
Používajte izoláciu procesov/kontajnerov pre spustiteľné úlohy; nevystavujte
neobmedzený shell ani nástroj na zapisovanie súborov ako príklad pre začiatočníkov.

Microsoft Prompt Shields a Azure AI Content Safety môžu pridať detekčné
signály; nie sú dôkazom ochrany pred injekciou promptu ani bezpečnostnou
hranicou autorizácie. Pred ich povolením otestujte falošne pozitívne a falošne negatívne výsledky, výpadky a požiadavky na uchovávanie údajov.
Žiadna aktívna integrácia Content Safety sa tu
netvrdí.

## Monitorovanie a dodávateľský reťazec

Zapisujte protokoly stdio do stderr a používajte OpenTelemetry alebo svoj schválený telemetrický
kanál pre nasadenia. Maskujte tokeny, kľúče API v reťazcoch dopytu, osobný
obsah a nespracované výnimky poskytovateľa. Zaznamenávajte názvy operácií, bezpečné stavové
kódy, trvania, identifikátory korelácie a rozhodnutia zásad. Obmedzte
prístup k telemetrii a nastavte dobu uchovávania uvážene.

Pripínajte závislosti, kontrolujte vydania upstreamu, spúšťajte natívne skenovanie závislostí,
a zachovávajte otestované súbory lock, ak ich daný ekosystém používa. Úspešný jednotkový test
nepotvrdzuje rozsah pokrytia skenovaním závislostí. Preskúmajte nahlásené
bezpečnostné zistenia v rámci súkromného bezpečnostného procesu repozitára.

## Cvičenie a dôkazy

Z `05-AdvancedTopics`, spustite:

```powershell
python -m pytest tests -q
```

Preskúmajte cielené testy pre nesprávneho vlastníka/expirované handly, neplatný Host a
Origin, chyby verzie protokolu, zlyhania poskytovateľa a výslovné schválenie Foundry.
Spustite samostatné ukážkové testy Java z jej adresára podľa dokumentácie.
Ide o kontroly správania, nie o penetračný test ani bezpečnostnú previerku.
Tieto kontroly neoverujú živé Entra, externé OAuth, nasadenie Azure ani
volania bezpečnostnej služby; tie vyžadujú nakonfigurované prostriedky a poverenia.

## Kontrola a zhrnutie

Stačí token OAuth pre iné API na volanie tohto zdroja MCP? Nie.
Overte zamýšľanú audienciu tokenu a oprávnenie pre každú operáciu.
Metadáta zisťovania a identifikátor poskytnutý klientom nie sú dôkazom identity.

## Čo ďalej

**Predchádzajúce:** [škálovanie](../mcp-scaling/README.md) ·
**Nasledujúce:** [vyhľadávanie na webe](../web-search-mcp/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->