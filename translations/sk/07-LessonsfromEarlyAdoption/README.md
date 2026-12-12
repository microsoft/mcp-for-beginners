# Poučenia z prvých adopcií

[![Video predstavujúce poučenia od prvých používateľov MCP](../../../translated_images/sk/08.980bb2babbaadd8a.webp)](https://youtu.be/jds7dSmNptE)

Ak video zobrazuje staršiu syntax SDK, použite nižšie uvedený zdroj s verziou.

MCP štandardizuje prístup k nástrojom, zdrojom a výzvam. Nevyberá
model, nevynucuje súlad s odvetvovými predpismi ani samo osebe nezaručuje bezpečnosť akcií nástroja.
Tento modul oddeľuje **ilustračné vzdelávacie scenáre** od **zdokumentovaných
externých projektov**, a potom zo scenárov vytvorí spustiteľnú lokálnu aplikáciu.

Táto lekcia vychádza zo špecifikácie [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Stredne pokročilá, s pokynmi vhodnými aj pre začiatočníkov. **Čas:** 20–40 minút
na hlavnú lekciu a lokálne cvičenie, bez prípravy a sťahovania. Na
voliteľné projekty treba viac času.

## Skôr než začnete

Pokračujte od [Modul 06: Komunita a príspevky](../06-CommunityContributions/README.md).
Zopakujte si jeho pojmy a uistite sa, že viete, ako do seba zapadajú hostiteľ, klient, server, nástroj, zdroj a
výzva.
Ak sú vám neznáme, vráťte sa k [Základným pojmom](../01-CoreConcepts/README.md).
Na lokálne cvičenie potrebujete Python a terminál; jeho
[pokyny na nastavenie](samples/python/README.md) uvádzajú potrebné verzie. Nepotrebujete cloudový
účet ani skutočné údaje zákazníkov.

V tejto lekcii je **testovacia vzorka** pevne stanovenými testovacími údajmi, **smerovanie modelu** znamená
výber poskytovateľa modelu, ktorý spracuje požiadavku, a **autorizácia** znamená
overenie, či má identita povolenie vykonať akciu.
Skratka **SDK** znamená súpravu na vývoj softvéru, **schéma** opisuje štruktúru
údajov a **transport** prenáša správy medzi klientom a serverom.
**JSON-RPC** je formát správ, ktorý MCP používa pre požiadavky, odpovede a
oznámenia; **metadáta** sú dodatočné informácie pripojené k správe.
Pojem **vyrovnávacia pamäť** označuje dočasné ukladanie výsledkov na opätovné použitie; **tenant** je
organizácia alebo iný izolovaný zákazník.

Postupujte takto: spustite lokálneho klienta, prečítajte si tri scenáre, overte si porozumenie a potom sa rozhodnite, či preskúmate
sprievodcu serverom
[od spoločnosti Microsoft](microsoft-mcp-servers.md). Sprievodca je voliteľnou
odbočkou pred pokračovaním do [Modulu 10: Vytváranie pracovných postupov MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

## Ciele vzdelávania

Na konci tohto modulu budete vedieť:

- Analyzovať požiadavky na integráciu zákazníckej podpory, zdravotníctva a financií.
- Vytvárať a skúšať aplikáciu MCP s nástrojmi, zdrojmi a výzvami.
- Rozlišovať možnosti protokolu od zásad hostiteľa, poskytovateľa a autorizácie.
- Hodnotiť externú implementáciu na základe zdrojov a spustiteľných dôkazov.
- Navrhovať experimenty so smerovaním, správou výziev a generovaním pod ľudským dohľadom.

## Spustite vzdelávaciu aplikáciu

Začnite s [ukážkou v Pythone](samples/python/README.md). Používa oficiálnu
`mcp==2.3.0` súpravu SDK a iba syntetické údaje. Nepotrebujete účet, kľúč API, stiahnutý model,
záznam pacienta, databázu ani platený zdroj.

Server [sprístupňuje](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) tri nástroje iba na čítanie, jeden zdroj
a jednu výzvu. Klient [spúšťa](../../../07-LessonsfromEarlyAdoption/samples/python/client.py) tento server cez
štandardný vstup a výstup (stdio), zisťuje jeho možnosti a volá jednotlivé
funkcie. Podľa súboru README ukážky ju raz spustite a počas čítania nasledujúcich scenárov nechajte výstup JSON otvorený. Ak zisťovanie prekročí časový limit, pozrite si
časť riešenia problémov v ukážke a použite uvedené očakávané hodnoty, aby ste mohli sledovať
preberané pojmy, kým budete skúmať
chybu.

Jazyk s jednou spustiteľnou ukážkou umožňuje porovnávať doménové poučenia. V prípade iných jazykov si
preštudujte funkčné implementácie s určenou verziou:
[ukážku v jazyku C# a](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/csharp)
ukážku v jazyku Java [Tieto ukážky sú samostatné výstupy Modulu 04, nie implementácie v jazykoch C a](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/java/containerapp).
Java#/týchto scenárov z Modulu
07.

### Čo sa v protokole zmenilo

Záznam zmien z [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
opisuje zmeny dôležité pre tieto príklady. SDK spracováva správy protokolu, takže sa kód aplikácie môže sústrediť na svoje nástroje a údaje.
Správy protokolu spracúva súprava SDK, takže sa kód aplikácie môže sústrediť na svoje nástroje a údaje.

- Moderné požiadavky sú samostatné a nevyžadujú
  `initialize`/`notifications/initialized` handshake ani reláciu na úrovni protokolu.
- `server/discover` oznamuje podporované verzie a možnosti.
- Každá požiadavka obsahuje verziu protokolu a možnosti klienta v `_meta`.
  Výsledky obsahujú `resultType` na určenie svojho typu. Pri výsledkoch, ktoré možno ukladať do vyrovnávacej pamäte,
  `ttlMs` uvádza čas platnosti v milisekundách a `cacheScope` označuje
  či je odpoveď určená na verejné alebo súkromné použitie.
- Chýbajúce zdroje používajú JSON-RPC `-32602`; nepodporované revízie používajú `-32022`.
- Požiadavky Streamable HTTP vyžadujú `Mcp-Method` a v prípade potreby aj `Mcp-Name`.
  Táto ukážka používa stdio a **netestuje hlavičky HTTP ani vzdialenú autorizáciu**.
- Nové aplikácie by nemali používať zastarané Roots, Sampling ani Logging.
  Volania poskytovateľov modelov ponechajte v aplikácii a diagnostické výpisy stdio zapisujte na stderr.

Obálky správ spracúva SDK. Samotný Python `Client(mode="2026-07-28")` nie je
dôkazom zisťovania: tento režim prednastaví lokálny výsledok zisťovania. Ukážka
explicitne odošle požiadavku na zisťovanie podprocesu a použije overenú odpoveď.
SDK môže podporovať aj starších klientov; nejde o príklad odmietania starších verzií.

## Tri ilustračné scenáre

Ide o **vymyslené tréningové scenáre**, a nie o správy od menovaných ani anonymných
zákazníkov. Nie sú podložené meraniami zníženia nákladov, zlepšenia klinických výsledkov,
zrýchlenia nasadenia ani certifikácie súladu.

### Scenár 1: Podpora podnikových zákazníkov

**Problém:** Rôzne tímy podpory chcú poskytovať konzistentné odpovede a zároveň experimentovať
s rôznymi poskytovateľmi modelov. Zdieľané znalosti by nemali závisieť od tréningových dát modelu ani mu dávať povolenie aktualizovať zákaznícke účty.
ani mu dávať povolenie aktualizovať zákaznícke účty.

**Návrh aplikácie:** Umiestnite schválené články podpory za nástroj iba na čítanie,
zviditeľnite ich revízie a sprístupnite opakovane použiteľnú výzvu na kontrolu. Hostiteľ
vyberá model a predkladá navrhovanú odpoveď kontrolórovi. Samostatný
nástroj na zápis do systému lístkov, ak sa pridá neskôr, potrebuje vlastnú autorizačnú a potvrdzovaciu
politiku; výzva so žiadosťou o schválenie nie je mechanizmom vynucovania.

**Vyskúšajte:** Vo výstupe klienta nájdite `support`. Klient zavolá
`lookup_support_article` s `topic="billing"`.
Výsledok obsahuje článok `KB-DEMO-001`, jeho revíziu, pevne stanovené pokyny a
`requires_human_review=true`. `account_access` téma varuje pred vyžadovaním
hesiel alebo prístupových tokenov. Neznáme témy vedú k explicitným chybám nástroja.

Táto `review_support_response` výzva obsahuje vybraný článok a revíziu.
Načítanie výzvy nespustí model ani neodošle odpoveď zákazníkovi. Zdroj
`training://scenarios` opisuje pevne stanovený súbor údajov a hranice údajov.

**Poučenie:** MCP štandardizuje rozhranie na prístup k schválenému kontextu. Smerovanie modelov,
ukladanie poverení, izolácia vyrovnávacej pamäte, vynucovanie kontroly a oprávnenia
v systéme lístkov zostávajú zodpovednosťou aplikácie. Anotácie nástrojov sú nápovedy,
nie prístupové kontroly.

**Cvičenie na návrh:** Navrhnite kľúč vyrovnávacej pamäte, ktorý obsahuje tenanta, revíziu článku,
kontext autorizácie a konfiguráciu modelu. Vysvetlite, ako odvolanie prístupu
zneplatní odpovede vo vyrovnávacej pamäti. Neukladajte text zákazníkov do vyrovnávacej pamäte iba preto, že dve
požiadavky vyzerajú podobne.

**Pred tvrdením o zlepšení najprv merajte:** Pre každého poskytovateľa použite rovnaké syntetické otázky a
rubriku hodnotenia. Samostatne zaznamenávajte správnosť odpovedí, uvedenie zdrojov,
latenciu, tokeny a skutočné cenové vstupy. Ukážka nevolá žiadne modely,
preto neposkytuje dôkazy o nákladoch na model ani o kvalite odpovedí.

### Scenár 2: Referenčné informácie v zdravotníctve a ľudská kontrola

**Problém:** Klinický tím chce nacvičovať kontrolu súhrnov generovaných AI
bez odhalenia údajov pacientov a bez zámeny vyhľadávania referenčných informácií za diagnostiku.

**Návrh aplikácie:** Začnite s pevne stanoveným fiktívnym prípadom a jasným uvedením pôvodu.
Skutočné nasadenie by vyžadovalo overenie identity, autorizáciu na úrovni záznamu,
prístup v nevyhnutnom rozsahu, pravidlá uchovávania a primerane chránené udalosti
auditu. Zdravotnícka organizácia musí nezávisle posúdiť príslušné právne,
klinické a zmluvné požiadavky; nastavenie SDK nemôže certifikovať súlad s HIPAA
.

**Vyskúšajte:** Vo výstupe klienta nájdite `healthcare` . Klient zavolá
`get_training_case` s `case_id="DEMO-001"` a vráti
fiktívny pracovný postup a tri kroky kontroly: overiť testovaciu vzorku, porovnať ju so
schváleným zdrojom a pri interpretácii vyžiadať posúdenie kvalifikovaným klinickým pracovníkom.
Neprijíma príznaky, anamnézu, identifikátor pacienta ani ľubovoľný dopyt.
Iné identifikátory prípadov a chýbajúce povinné argumenty spôsobia chybu.

**Poučenie:** Pred pridaním konektora k elektronickým zdravotným záznamom určite hranice údajov
(EHR) . Tento príklad načítava tréningový referenčný materiál; nediagnostikuje,
neodporúča liečbu, neintegruje sa so systémom EHR ani nedokazuje klinickú
účinnosť.

**Cvičenie na návrh:** Znázornite hranicu autorizácie medzi hostiteľom, serverom MCP
a úložiskom EHR. Rozhodnite, kde sa bude overovať
prístup žiadajúceho odborníka pri **každej požiadavke**. Opíšte užitočné udalosti auditu bez zapisovania
textu pacientov do diagnostických protokolov.

**Pred tvrdením o zlepšení najprv merajte:** S klinickými pracovníkmi schválenými syntetickými
testovacími vzorkami vyhodnoťte vernosť zdrojom a vynechané informácie. Príklad
nedokazuje klinickú bezpečnosť, účinnosť v reálnom svete ani súlad s právnymi predpismi: neprebehla žiadna
klinická štúdia, skutočné nasadenie ani posúdenie súladu.

### Scenár 3: Výpočty finančného rizika

**Problém:** Viaceré oddelenia potrebujú reprodukovateľný výpočet s explicitnými
vstupmi a sledovateľným vzorcom, nie čísla generované modelom bez kontroly.

**Návrh aplikácie:** Deterministické výpočty ponechajte v kóde aplikácie.
Prostredníctvom MCP sprístupnite ohraničené vstupy a štruktúrované výstupy. Verziujte vzorec
nezávisle od protokolu a zachovajte dostatok informácií o pôvode na kontrolu.

**Vyskúšajte:** Vo výstupe klienta nájdite `finance` . Klient zavolá
`estimate_demo_expected_loss` s týmito reťazcovými argumentmi:

```json
{
  "exposure_usd": "1000.00",
  "default_probability": "0.02",
  "recovery_rate": "0.40"
}
```

Ukážkový vzorec je expozícia vynásobená pravdepodobnosťou zlyhania,
vynásobenou hodnotou jedna mínus miera návratnosti. Očakávaná strata je `"12.00"` USD.
Výstup obsahuje vstupné reťazce, `formula_version="demo-el-v1"`,
`synthetic=true`a obmedzenie, že nejde o kalibrovaný rizikový
model ani finančné poradenstvo.

Sumy sú desatinné reťazce od nuly po `999999999.99`, s najviac dvoma
desatinnými miestami. Pravdepodobnosti a miery návratnosti sú v rozsahu od nuly do jednej, s
najviac štyrmi desatinnými miestami. Vedecký zápis, nekonečné a nečíselné hodnoty ani
hodnoty mimo rozsahu sa neprijímajú. `Decimal` Aritmetika používa desatinné čísla, čím sa predchádza chybám binárnej
aritmetiky s pohyblivou rádovou čiarkou; konečná suma sa zaokrúhľuje na centy metódou polovice nahor.

**Poučenie:** Reprodukovateľný vzorec nedokazuje kalibráciu modelu,
nestrannosť, regulačné schválenie ani vhodnosť na úverové či investičné rozhodnutia.
Na to sú potrebné nezávislé dôkazy a správa.

**Cvičenie na návrh:** Pridajte druhú verziu vzorca so syntetickými testovacími vzorkami.
Vyžadujte explicitný výber verzie a regresné prípady na hraniciach zaokrúhľovania.
Vysvetlite, ako by audítor rozlíšil zmenu vzorca od zmeny vstupov.

**Pred tvrdením o zlepšení najprv merajte:** Overte známe výstupy, hraničné prípady
a správanie pri odmietnutí. Testy overujú aritmetiku a správanie transportu,
nie presnosť predikcie rizika, odhaľovanie podvodov ani súlad s predpismi.

## Poučte sa zo zdokumentovaných externých projektov

Prečítajte si [sprievodcu servermi MCP od spoločnosti Microsoft](microsoft-mcp-servers.md) a pozrite si zdroje,
hranice nastavenia a stav kompatibility jednotlivých serverov. Verejné úložisko
ani dostupná webová stránka nedokazujú `2026-07-28` kompatibilitu na úrovni protokolu.

### Automatizácia prehliadača pomocou Playwright MCP

Zdrojový kód [Playwright MCP](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
opisuje nástroje prehliadača využívajúce štruktúrované snímky prístupnosti.
Snímka prístupnosti predstavuje prístupné prvky stránky
a ich vzájomné vzťahy vo forme štruktúrovaných údajov.
Použite implementáciu vydavateľa namiesto toho, aby ste ju nanovo vytvárali pomocou
vymysleného `createServer` rozhrania API.

Na vzdelávací experiment použite izolovaný profil prehliadača a jednorazovú
lokálnu stránku. Najprv požiadajte o navigáciu a kontrolu, potom porovnajte každý vygenerovaný
test s explicitnými kontrolnými podmienkami. Obsah stránky považujte za nedôveryhodný vstup.
Prístup k prehliadaču môže sprístupniť poverenia a vykonávať zápisy; samotné MCP
neizoluje prehliadač v karanténe ani nezaručuje auditovateľnosť každej interakcie.

Predtým, než sa spoľahnete na Playwright MCP, overte podporované revízie protokolu a
správanie prehliadača vo verzii, ktorú používate; účinky na produktivitu
merajte samostatne.

### Azure MCP a hosting sú dve odlišné veci

Súbor [README Azure MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
opisuje nástroje pre služby Azure a samostatné možnosti vzdialeného hostingu.
Azure MCP Server nie je synonymom spravovaného hostingu pre ľubovoľné aplikácie MCP.
Ak sa rozhodnete nasadiť aplikáciu, použite zdokumentované šablóny nasadenia;
v tejto lekcii sa nenachádza spustiteľný `mcp.microsoft.com/v1` vlastný prostriedok.

Pred pripojením účtu určite pre experiment jednu operáciu iba na čítanie a rolu
s najnižšími potrebnými oprávneniami. Nepovoľujte operácie zápisu
len preto, aby ste preskúmali katalóg.

Vo vlastnom prostredí si overte prístup k službám Azure, nasadenie, konfiguráciu identity, hranice
cloudových oprávnení a revízie protokolu.

### NLWeb a Foundry

Súbor [README NLWeb](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md)
opisuje konverzačné rozhrania webových stránok využívajúce štruktúrovaný webový obsah a
funkciu sprístupnenú cez MCP. `ask` Predstavuje implementácie na overenie konceptu,
nie všeobecnú záruku pre každé nasadenie.

Staré [experimentálne úložisko Foundry](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
teraz presmerúva používateľov na ukážkovú vzdialenú službu Foundry MCP Server. Neriadte sa
starými experimentálnymi pokynmi na spustenie, akoby opisovali aktuálnu službu.

Overte podporu protokolu a pripravenosť konkrétneho nasadenia na produkčné použitie;
nepredpokladajte, že ktorýkoľvek z projektov má merateľné výsledky u zákazníkov.

## Praktické projekty

Ide o zadania na rozšírenie, nie o ďalšie dokončené alebo otestované ukážky.
Začnite lokálne so syntetickými testovacími vzorkami a simulovanými poskytovateľmi.

### Projekt 1: Vytvorte smerovanie medzi viacerými poskytovateľmi

**Cieľ:** Zachovajte jedno rozhranie MCP a porovnávajte tri adaptéry modelov.

Implementujte politiku smerovania na strane hostiteľa s explicitnými ID poskytovateľov a modelov.
Začnite tromi deterministickými lokálnymi stubmi a potom otestujte nedostupných poskytovateľov,
časové limity a odlišné formáty odpovedí. Prihlasovacie údaje poskytovateľov uchovávajte mimo
promptov a systému správy verzií. Vyrovnávaciu pamäť zohľadňujúcu nájomníkov pridajte až po stanovení pravidiel jej
zneplatňovania. Zaznamenávajte rozhodnutia o smerovaní, latenciu a chyby bez
zaznamenávania citlivých tiel požiadaviek.

**Dôkazy o splnení kritérií:** Spustite rovnakú súpravu testovacích prípadov cez každý adaptér a ukážte,
ktorý poskytovateľ spracoval jednotlivé požiadavky, otestujte propagáciu časových limitov a preukážte,
že položka vyrovnávacej pamäte nemôže prekročiť hranice nájomníka ani oprávnení. Ovládací panel
je užitočný iba vtedy, ak zobrazuje tieto merania, a nie vymyslené úspory.

### Projekt 2: Spravujte schválené verzie promptov

**Cieľ:** Verzujte, kontrolujte a načítavajte prompty prostredníctvom jednotného rozhrania API.

Rozšírte scenár podpory o úložisko verzovaných promptov. Oddeľte koncepty od
schválených verzií, vynucujte schvaľovanie v kóde aplikácie a samostatne autorizujte čítanie
a zmeny. Do záznamov hodnotenia zahrňte verziu promptu.
Pri modernom MCP nezakladajte katalóg nástrojov na predchádzajúcich
požiadavkách daného pripojenia; prístup k chráneným údajom vynucujte až pri vykonávaní.

**Dôkazy o splnení kritérií:** Ukážte, že neoprávnená zmena zlyhá, neschválená
verzia sa nemôže poskytovať ako schválená a hodnotenie možno zopakovať
pre určenú verziu. Používajte iba lokálne testovacie úložisko.

### Projekt 3: Generujte obsah s kontrolou

**Cieľ:** Vytvorte pracovný postup generovania s kontrolou, spätnou väzbou a sledovateľnosťou pôvodu.

Použite nástroj podpory a prompt na prípravu kontextu pre lokálny modelový stub.
Získaný obsah uchovávajte oddelene od dôveryhodných pokynov. Pri každom návrhu uložte
revíziu zdroja, konfiguráciu modelu a rozhodnutie kontrolóra.
Zverejnenie vykonávajte ako samostatnú, výslovne autorizovanú operáciu; v rámci tohto cvičenia nepridávajte
skutočné odosielanie e-mailov ani zápis do systémov podpory či sociálnych médií.

**Dôkazy o splnení kritérií:** Predveďte generovanie návrhu, zamietnuté a schválené
postupy kontroly a vstup obsahujúci zavádzajúce vložené pokyny.
Merajte faktickú zhodu s pevne danými článkami, nielen plynulosť výstupu.

## Budúce smerovanie a výskum

Považujte tieto otázky za témy na preskúmanie, nie za implementované záruky protokolu:

- Ako by mali oprávnenia a aktuálnosť vyrovnávacej pamäte vzájomne pôsobiť naprieč organizáciami?
- Ktoré multimodálne pracovné postupy viac využívajú zdroje MCP než vstup nástroja?
- Ako môže hostiteľ pred povolením porovnať zmeny schém, oprávnení a verzií
  pred aktualizáciou servera?
- Aké dôkazy by mal register vyžadovať nad rámec opisu vydavateľa?
- Ako by malo nasadenie na okraji siete vyvažovať obmedzenia zdrojov a latenciu odpovedí?

Porovnajte návrhy s
[aktuálnou špecifikáciou](https://modelcontextprotocol.io/specification/2026-07-28/)
a [rozšíreniami](https://modelcontextprotocol.io/extensions/overview).
Nenazývajte navrhované rozšírenie na overenie súladu ani certifikačný proces
funkciou, ktorá už existuje.

## Overte si porozumenie

1. Ktoré pole vo výstupe klienta ukazuje, že prípad zo zdravotníctva je
   syntetický? Prečo tento výsledok nepotvrdzuje klinickú účinnosť?
2. Overte, že `finance.expected_loss_usd` je `"12.00"`. Vypočítajte
   1,000 × 0.02 × (1 − 0.40) a porovnajte to s výsledkom.
3. Ak prompt žiada o schválenie človekom, čo ďalšie musí aplikácia urobiť
   pred zverejnením odpovede?

**Kontrola:** Objekt zdravotnej starostlivosti má `synthetic` ako pole `true`; fiktívny
testovací prípad nie je klinickou štúdiou. Výpočet predstavuje 12 USD. Aplikácia
musí sama vynucovať kontrolu a autorizáciu: samotný text promptu
nezabráni zápisu.

## Ďalšie cvičenia

1. Nahraďte politiku aplikácie v jednom scenári a zachovajte jeho rozhranie MCP.
   Určte, ktoré testy by sa mali zmeniť a ktoré by mali zostať nezmenené.
2. Napíšte technickú špecifikáciu jedného praktického projektu vrátane hraníc
   údajov, správania pri zlyhaní a vykonateľných kritérií prijatia.
3. Vyberte externý server zo sprievodnej príručky. Zaznamenajte jeho presné vydanie,
   verziu hostiteľa, prenos, odpoveď na zistenie servera a výsledok jedného nástroja iba na čítanie.
   Zaznamenajte každý krok, ktorý nemôžete vykonať, a vysvetlite prečo.
4. Navrhnite experiment v inom odvetví. Oddeľte ilustračné ciele od
   nameraných výsledkov a uveďte, čo by vyvrátilo vašu hypotézu.

## Ďalšie zdroje

- [Oficiálna súprava SDK pre Python v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/2118f14f8a19bc158d8a1cf90af58d85d187f849)
- [Životný cyklus z 28. 7. 2026](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Autorizácia z 28. 7. 2026](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Adresár projektov MCP od Microsoftu](https://github.com/microsoft/mcp)

## Zhrnutie a ďalšie kroky

Ukážka používa MCP na sprístupnenie syntetických referenčných údajov a deterministickej
aritmetiky. Aplikácia naďalej zodpovedá za oprávnenia, kontrolu a všetky volania
modelov. Opisy externých serverov v zdrojoch nepotvrdzujú kompatibilitu
ani bezpečnosť.

Voliteľne si môžete pozrieť [sprievodcu servermi Microsoftu](microsoft-mcp-servers.md), alebo
pokračovať v riadenej ceste k [Modulu 10: Zostavovanie pracovných postupov MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->