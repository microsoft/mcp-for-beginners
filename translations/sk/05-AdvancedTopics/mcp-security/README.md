# Zabezpečte pokročilú aplikáciu MCP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Príklady v Pythone používajú **3.13.17** a `mcp` **2.3.0**. Chránená ukážka v jazyku Java
používa verziu Java **25.0.5.1+2**, Spring AI **2.1.0**, a MCP Java SDK **2.2.0**.
Pozrite si [uzamknuté verzie Pythonu](../../../../05-AdvancedTopics/requirements.txt) a
[ukážku OAuth](../mcp-oauth2-demo/README.md) pre kompletné nastavenie.

**5. etapa · Pokročilá úroveň · Odhadovaný čas: 60–120 minút**, bez započítania nastavenia, sťahovania,
a zriaďovania cloudových služieb. Najprv absolvujte [bezpečnostný modul 02](../../02-Security/README.md),
[jednoduché overovanie](../../03-GettingStarted/11-simple-auth/README.md),
a lekcie [OAuth](../mcp-oauth2-demo/README.md) a
[Entra ID](../mcp-security-entra/README.md) v 3. etape.

Rozhodnutie o autorizácii zisťuje, či overený volajúci môže vykonať
operáciu. Súhlas zaznamenáva povolenie osoby; nenahrádza
kontrolu autorizácie na serveri. Falšovanie požiadaviek na strane servera (SSRF) nastáva
keď útočník spôsobí, že server načíta nezamýšľaný sieťový cieľ.
Falšovanie požiadaviek medzi stránkami (CSRF) oklamáva prehliadač, aby odoslal nechcenú
požiadavku s použitím existujúcich prihlasovacích údajov používateľa.
Požiadavka s viacerými kolami komunikácie (MRTR) umožňuje serveru vyžiadať si vstup predtým, než klient
zopakuje operáciu s odpoveďou.

## Ciele vzdelávania

- Oddeľte autentifikáciu, autorizáciu, súhlas a bezpečnosť modelu.
- Uplatňujte aktuálne požiadavky na zisťovanie OAuth a tokeny viazané na zdroj.
- Predchádzajte správaniu zmäteného zástupcu, preposielaniu tokenov, SSRF a zneužitiu handle-ov.
- Obmedzte vykonávanie nástrojov a s pokynmi získanými z externých zdrojov zaobchádzajte ako s nedôveryhodnými údajmi.
- Naplánujte prevádzkové monitorovanie a opatrenia na zabezpečenie dodávateľského reťazca bez zveličovania rozsahu pokrytia.

## Identifikujte hranice dôvery

Hostiteľ MCP obsahuje klientske komponenty, ktoré komunikujú so servermi. Model môže
navrhnúť volanie nástroja, ale za pravidlá naďalej zodpovedajú hostiteľ a server.
Popisy nástrojov, prompty a anotácie výstupu nie sú oprávnením.
Overte totožnosť volajúceho, skontrolujte oprávnenia pre danú operáciu a overte jej
argumenty, získajte požadovaný súhlas a vykonajte ju až potom.

V prípade stdio hostiteľ spustí lokálny proces a poskytne prihlasovacie údaje prostredníctvom
jeho prostredia alebo mechanizmu na správu tajných údajov. Toky HTTP OAuth nie sú autentifikačným mechanizmom stdio.
Lokálny proces stále potrebuje izoláciu súborového systému, minimálne oprávnenia
a skontrolovanú konfiguráciu spustenia.

## Kontrolný zoznam autorizácie HTTP

Použite normatívnu
[špecifikáciu autorizácie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
spolu s
[osvedčenými bezpečnostnými postupmi](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

| Hranica | Požadované správanie implementácie |
| --- | --- |
| Objavovanie zdrojov | Metadáta RFC 9728 a verejná výzva 401 |
| Zisťovanie vydavateľa | Overiť RFC 8414/metadáta vydavateľa OpenID Connect |
| Tok v prehliadači | PKCE S256, state a presné registrované URI na presmerovanie |
| Cielenie tokenu | RFC 8707 `resource` pre kanonický zdroj MCP |
| Odpoveď autorizácie | Naviazať na očakávaného vydavateľa; overiť, ak je prítomný `iss` |
| Inzerovaná `iss` podpora | Odmietnuť chýbajúce `iss` keď je inzerovaná podpora |
| Validácia tokenu | Podpis, vydavateľ, publikum, platnosť, rozsahy alebo roly |
| Ukladanie prihlasovacích údajov | Izolovať prihlasovacie údaje podľa vydavateľa autorizačného servera |
| Registrácia klienta | CIMD alebo predregistrácia; DCR je zastarané |

Pri interaktívnych klientoch použite tok autorizačného kódu s PKCE S256. Odošlite
RFC 8707 `resource` v požiadavkách na autorizáciu aj na token. Zaznamenajte
očakávaného vydavateľa spolu s transakciou PKCE a porovnajte každú prítomnú odpoveď
`iss` presným porovnaním reťazcov pred výmenou kódu. Ak metadáta uvádzajú
`authorization_response_iss_parameter_supported: true`, odmietnite aj chýbajúci
`iss` Overte token a oprávnenia špecifické pre operáciu pri každej
požiadavke na zdroj, nielen počas zisťovania.

Uprednostnite dokumenty metadát ID klienta (CIMD) ak sú podporované, alebo
predbežnú registráciu. Po zmene vydavateľa znova nepoužívajte prihlasovacie údaje klienta.

CIMD nezaručuje bezpečnosť ľubovoľných metadát HTTPS. Obmedzte veľkosť a čas načítavania,
overujte presmerovania, preložte a znova overte cieľové adresy a blokujte
súkromné, loopbackové, link-local a cloudové ciele metadát, pokiaľ ich výslovne
nepovolí samostatná politika lokálneho vývoja. Uplatnite rovnaké kontroly SSRF
na metadáta zdrojov, metadáta vydavateľa a načítavanie URL riadené nástrojmi.

Verejní klienti nemôžu bezpečne uchovávať tajný kľúč klienta. Dôverní klienti musia chrániť
svoje poverenia, najlepšie prostredníctvom spravovanej identity alebo zabezpečeného
úložiska poverení. Nepoužívajte schopnosť modelu zopakovať tajný kľúč na autentifikáciu.

## Bez preposielania tokenov

Server MCP musí odmietať tokeny, ktoré neboli vydané s publikom zodpovedajúcim jeho vlastnému zdroju.
Neprijímajte token určený pre Microsoft Graph alebo Foundry a neposielajte ho ďalej
v nezmenenej podobe. Získajte samostatné poverenie pre nadväzujúcu službu prostredníctvom výslovne
autorizovanej výmeny, delegovaného toku alebo identity pracovnej záťaže. Zabezpečte uplatňovanie oboch
autorizácie operácie MCP aj autorizácie nadväzujúceho rozhrania API.

Ak vystupujete ako proxy server OAuth, získajte **súhlas pre každého klienta pred** spustením
nadväzujúceho toku. Súhlas viažte na používateľa, ID klienta, rozsahy a presnú
URI presmerovania. Existujúci súbor cookie so súhlasom u poskytovateľa upstream neoprávňuje
novo zaregistrovaného klienta MCP. Používajte ochranu proti CSRF, jednorazový parameter state, zabezpečené
súbory cookie a ochranné opatrenia proti zobrazovaniu v rámcoch pri súhlase v prehliadači.

## Bezstavovosť neznamená prístup bez povolenia

V aktuálnom jadre neexistuje protokolová relácia ani inicializačné nadviazanie spojenia.
Každá požiadavka obsahuje verziu a možnosti v `_meta`; smerovanie HTTP používa
`Mcp-Method` a `Mcp-Name` tam, kde sa to vyžaduje. Tieto polia sú nedôveryhodné metadáta,
nie identita. Nikdy neautorizujte na základe názvu klienta, ID pripojenia ani zapamätanej
relácie.

Tento [príklad kontextu](../../../../05-AdvancedTopics/samples/advanced_server.py) demonštruje explicitne
serverom vydávané tokeny s dobou platnosti, možnosťou odvolania a kontrolou vlastníka. Jeho väzba na používateľa OS
platí iba pre lokálne stdio. Vzdialený server musí viazať tokeny na
overený bezpečnostný subjekt a pri každom použití znova overiť oprávnenie voči zdieľanému úložisku. Hádanie
odolnosť sama osebe nepredstavuje autorizáciu.

MRTR `requestState` je pod kontrolou útočníka, keď ho vráti klient.
Chráňte stav ovplyvňujúci obchodnú logiku väzbou na integritu, identitu subjektu, operáciu,
parameter a dobu platnosti. Pri jednorazových akciách vynucujte použitie iba raz na strane servera.
Nevnímajte vyžiadanie údajov z formulára ako náhradu za
autentifikáciu alebo schválenie vedľajšieho účinku.

## Ovládacie prvky miestnej dopravy

Tento [HTTP testovací server](../../../../05-AdvancedTopics/samples/http_server.py) počúva na `127.0.0.1`
a umožňuje explicitné zoznamy povolených hodnôt hlavičiek Host a Origin. Sprístupňuje iba aritmetické
a **nie** je zabezpečeným produkčným koncovým bodom.
Kontroly loopbacku a Origin zmierňujú riziko útokov DNS rebinding; nenahrádzajú autentifikáciu.

Použite [uvítaciu správu OAuth](../mcp-oauth2-demo/README.md) pre chránený lokálny
tok medzi strojmi. Jeho testy overujú skutočné vydávanie tokenov, odmietnutie nesprávneho
zdroja, kontroly vydavateľa a publika a volania nástrojov prostredníctvom oficiálnych SDK.
Nejde o produkčný autorizačný server ani o implementáciu prihlasovania cez prehliadač.

## Bezpečnosť modelov a nástrojov

Považujte výsledky vyhľadávania, dokumenty, výstupy nástrojov a argumenty agentov za
nedôveryhodné údaje. Oddeľujte pokyny, zachovávajte pôvod informácií, povoľujte iba nástroje a ciele zo zoznamu povolených
a pri citlivých akciách vyžadujte výslovné schválenie.
Obmedzte veľkosť vstupov a výstupov, súbežnosť, čas vykonávania a náklady poskytovateľa.
Používajte izoláciu procesov/kontajnerov pri spustiteľných úlohách; nevystavujte neobmedzený shell ani nástroj na zapisovanie súborov ako
príklad pre začiatočníkov.

Microsoft Prompt Shields a Azure AI Content Safety môžu pridať detekčné
signály; nie sú dôkazom ochrany pred injekciou promptu ani hranicou
autorizácie. Otestujte falošne pozitívne a falošne negatívne výsledky, výpadky a požiadavky na uchovávanie údajov
pred ich povolením. Netvrdí sa tu, že živá integrácia Content Safety je
súčasťou tohto riešenia.

## Monitorovanie a dodávateľský reťazec

Zapisujte protokoly stdio do stderr a pri nasadzovaní používajte OpenTelemetry alebo schválené telemetrické
potrubie. Redigujte tokeny, kľúče API v reťazci dopytu, osobný
obsah a nespracované výnimky poskytovateľa. Zaznamenávajte názvy operácií, bezpečné stavové
kódy, trvania, identifikátory korelácie a rozhodnutia o politikách. Obmedzte
prístup k telemetrii a zámerne nastavte dobu uchovávania.

Pripnite závislosti, kontrolujte vydania upstreamu, spúšťajte natívne skenovanie závislostí,
a uchovávajte otestované uzamykacie súbory, keď ich ekosystém používa. Úspešný jednotkový test
nepreukazuje rozsah skenovania závislostí. Preskúmajte nahlásené
bezpečnostné zistenia prostredníctvom súkromného bezpečnostného procesu repozitára.

## Cvičenie a dôkazy

Z `05-AdvancedTopics`, spustite:

```powershell
python -m pytest tests -q
```

Skontrolujte cielené testy pre nesprávneho vlastníka/expirované handly, neplatnú hlavičku Host a
Origin, chyby verzie protokolu, zlyhania poskytovateľa a výslovné schválenie Foundry
Spustite samostatné testy ukážky Java z jej adresára podľa dokumentácie.
Tieto kontroly overujú správanie, nejde o penetračný test ani bezpečnostnú previerku.
Tieto kontroly neoverujú živé Entra, externé OAuth, nasadenie Azure ani
volania bezpečnostnej služby; tie vyžadujú nakonfigurované zdroje a poverenia.

## Kontrola a rekapitulácia

Stačí token OAuth pre iné API na zavolanie tohto zdroja MCP? Nie.
Overte zamýšľané publikum tokenu a oprávnenie na každú operáciu.
Metadáta zisťovania a identifikátor poskytnutý klientom nie sú dôkazom identity.

## Čo ďalej

**Predchádzajúce:** [škálovanie](../mcp-scaling/README.md) ·
**Nasledujúce:** [vyhľadávanie na webe](../web-search-mcp/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->