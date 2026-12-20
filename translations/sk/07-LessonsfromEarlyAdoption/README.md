# Poučenia z raného prijatia

[![Video predstavujúce poučenia od prvých používateľov MCP](../../../translated_images/sk/08.980bb2babbaadd8a.webp)](https://youtu.be/jds7dSmNptE)

Ak video zobrazuje staršiu syntax SDK, použite nižšie uvedený zdroj s verziou.

MCP štandardizuje prístup k nástrojom, zdrojom a výzvam. Nevyberá
model, nevynucuje súlad s odvetvovými predpismi a samo osebe nezaručuje bezpečnosť činnosti nástroja.
Tento modul oddeľuje **ilustračné vzdelávacie scenáre** od **zdokumentovaných
externých projektov**, a potom prevedie scenáre na spustiteľnú lokálnu aplikáciu.

Táto lekcia vychádza zo špecifikácie [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Stredne pokročilá, s usmerneniami vhodnými aj pre začiatočníkov. **Čas:** 20–40 minút
na hlavnú lekciu a lokálne cvičenie, bez prípravy a sťahovania. Voliteľné
projekty zaberú viac času.

## Skôr než začnete

Pokračujte od [Modul 06: Komunita a príspevky](../06-CommunityContributions/README.md).
Zopakujte si jeho pojmy a uistite sa, že viete, ako spolu súvisia hostiteľ, klient, server, nástroj, zdroj a
výzva.
Ak tieto pojmy nepoznáte, vráťte sa k [základným pojmom](../01-CoreConcepts/README.md).
Na lokálne cvičenie potrebujete Python a terminál; jeho
[pokyny na nastavenie](samples/python/README.md) uvádzajú požadované verzie. Nepotrebujete cloudový
účet ani skutočné údaje zákazníkov.

V tejto lekcii je **testovacia vzorka** pevne určenými testovacími údajmi, **smerovanie modelov** znamená
výber poskytovateľa modelu, ktorý spracuje požiadavku, a **autorizácia** znamená
overenie, či má určitá identita povolenie vykonať danú činnosť.
Skratka **SDK** označuje súpravu na vývoj softvéru, **schéma** opisuje štruktúru
údajov a **transport** prenáša správy medzi klientom a serverom.
**JSON-RPC** je formát správ, ktorý MCP používa pre požiadavky, odpovede a
oznámenia; **metadáta** sú dodatočné informácie pripojené k správe.
Vyrovnávacia pamäť **cache** dočasne uchováva výsledky na opätovné použitie; **tenant** je
organizácia alebo iný izolovaný zákazník.

Postupujte takto: spustite lokálneho klienta, prečítajte si tri scenáre, overte si porozumenie a potom sa rozhodnite, či preskúmate
sprievodcu serverom
[od spoločnosti Microsoft](microsoft-mcp-servers.md). Sprievodca predstavuje voliteľnú
odbočku pred pokračovaním do [Modulu 10: Vytváranie pracovných postupov MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

## Ciele vzdelávania

Na konci tohto modulu budete vedieť:

- Analyzovať požiadavky na integráciu v zákazníckej podpore, zdravotníctve a financiách.
- Vytvoriť a otestovať aplikáciu MCP s nástrojmi, zdrojmi a výzvami.
- Rozlišovať medzi schopnosťami protokolu a pravidlami hostiteľa, poskytovateľa a autorizácie.
- Vyhodnotiť externú implementáciu na základe zdrojov a spustiteľných dôkazov.
- Navrhovať experimenty so smerovaním, správou výziev a generovaním s kontrolou.

## Spustenie vzdelávacej aplikácie

Začnite [ukážkou v jazyku Python](samples/python/README.md). Používa oficiálne
`mcp==2.3.0` SDK a iba syntetické údaje. Nepotrebujete účet, kľúč API, stiahnutý model,
záznam o pacientovi, databázu ani platený zdroj.

Tento [server](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) sprístupňuje tri nástroje iba na čítanie, zdroj
a výzvu. Tento [klient](../../../07-LessonsfromEarlyAdoption/samples/python/client.py) spúšťa server cez
štandardný vstup a výstup (stdio), zisťuje jeho schopnosti a volá jednotlivé
funkcie. Podľa súboru README ukážky ju raz spustite a počas čítania scenárov si nechajte otvorený výstup JSON.
Ak zisťovanie prekročí časový limit, pozrite si časť venovanú riešeniu problémov v ukážke a použite uvedené očakávané hodnoty na sledovanie
súvislostí, kým budete skúmať chybu.
—

Jazyk s jedinou spustiteľnou ukážkou uľahčuje porovnávanie poučení z jednotlivých oblastí. V prípade iných jazykov
si pozrite funkčné implementácie vo verziách
[C# a](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/csharp)
a v [ukážke v jazyku Java](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/java/containerapp).
Ide o samostatné artefakty z modulu 04, nie o implementácie v jazykoch C a#/Java
pre tieto scenáre z modulu 07.

### Čo sa zmenilo v protokole

Záznam zmien z [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
opisuje zmeny dôležité pre tieto príklady. SDK spracúva správy protokolu, takže sa aplikačný kód môže sústrediť na svoje nástroje a údaje.
—

- Moderné požiadavky sú samostatné; nevyžadujú
  `initialize`/`notifications/initialized` handshake ani reláciu na úrovni protokolu.
- `server/discover` oznamuje podporované verzie a schopnosti.
- Každá požiadavka obsahuje verziu protokolu a schopnosti klienta v `_meta`.
  Výsledky obsahujú `resultType` na určenie svojho typu. Pri výsledkoch vhodných na ukladanie do vyrovnávacej pamäte
  `ttlMs` uvádza čas platnosti v milisekundách a `cacheScope` označuje
  či je odpoveď určená na verejné alebo súkromné použitie.
- Chýbajúce zdroje používajú JSON-RPC `-32602`; nepodporované revízie používajú `-32022`.
- Požiadavky Streamable HTTP vyžadujú `Mcp-Method` a prípadne `Mcp-Name`.
  Táto ukážka používa stdio a **netestuje hlavičky HTTP ani vzdialenú autorizáciu**.
- Nové aplikácie by nemali používať zastarané Roots, Sampling ani Logging.
  Volania poskytovateľov modelov ponechajte v aplikácii a diagnostické správy stdio posielajte na stderr.

Obálky správ spracúva SDK. Samotný jazyk Python `Client(mode="2026-07-28")` nie je
dôkazom zisťovania: tento režim vloží lokálny výsledok zisťovania. Ukážka
výslovne odošle požiadavku na zisťovanie podprocesu a použije overenú odpoveď.
SDK môže podporovať aj starších klientov; nejde o príklad odmietania staršej verzie.

## Tri ilustračné scenáre

Ide o **vymyslené vzdelávacie scenáre**, a nie o správy o pomenovaných ani anonymných
zákazníkoch. Nie sú podložené meraniami zníženia nákladov, zlepšenia klinických výsledkov,
zrýchlenia nasadenia ani certifikácie súladu s predpismi.

### Scenár 1: Podpora podnikových zákazníkov

**Problém:** Rôzne tímy podpory chcú poskytovať konzistentné odpovede a zároveň experimentovať
s rôznymi poskytovateľmi modelov. Zdieľané znalosti by nemali závisieť od tréningových
údajov modelu ani mu dávať oprávnenie aktualizovať zákaznícke účty.

**Návrh aplikácie:** Umiestnite schválené články podpory za nástroj iba na čítanie,
zviditeľnite ich revízie a sprístupnite opakovane použiteľnú výzvu na kontrolu. Hostiteľ
vyberie model a predloží navrhovanú odpoveď na kontrolu. Samostatný nástroj na
zápis do tiketov, ak ho neskôr pridáte, potrebuje vlastné pravidlá autorizácie a potvrdenia;
výzva žiadajúca o schválenie nie je mechanizmom vynucovania pravidiel.

**Vyskúšajte:** Vo výstupe klienta nájdite `support`. Klient zavolá
`lookup_support_article` s `topic="billing"`.
Výsledok obsahuje článok `KB-DEMO-001`, jeho revíziu, pevne stanovené pokyny a
`requires_human_review=true`. `account_access` Téma varuje pred vyžiadaním
hesiel alebo prístupových tokenov. Neznáme témy vracajú výslovné chyby nástroja.

Táto `review_support_response` výzva obsahuje vybraný článok a jeho revíziu.
Načítanie výzvy nespustí model ani neodošle odpoveď zákazníkovi. Tento
`training://scenarios` zdroj opisuje pevnú množinu údajov a hranice používania údajov.

**Poučenie:** MCP štandardizuje rozhranie na prístup k schválenému kontextu. Smerovanie modelov,
ukladanie poverení, izolácia vyrovnávacej pamäte, vynucovanie kontroly a oprávnenia
v tiketovom systéme zostávajú zodpovednosťou aplikácie. Anotácie nástrojov sú pomôcky,
nie riadiace prvky prístupu.

**Návrhové cvičenie:** Navrhnite kľúč vyrovnávacej pamäte obsahujúci tenanta, revíziu článku,
kontext autorizácie a konfiguráciu modelu. Vysvetlite, ako odvolanie prístupu
zneplatní odpovede vo vyrovnávacej pamäti. Neukladajte text zákazníka do vyrovnávacej pamäte len preto,
že dve požiadavky vyzerajú podobne.

**Pred tvrdením o zlepšení vykonajte merania:** Pre každého poskytovateľa použite rovnaké syntetické otázky a
rubriku na kontrolu. Samostatne zaznamenávajte správnosť odpovedí, uvádzanie zdrojov,
latenciu, počet tokenov a skutočné cenové vstupy. Ukážka nevolá žiadny model,
preto neposkytuje dôkazy o nákladoch na model ani o kvalite odpovedí.

### Scenár 2: Zdravotnícke referencie a kontrola človekom

**Problém:** Klinický tím chce nacvičovať kontrolu súhrnov generovaných AI
bez zverejnenia údajov pacientov a bez zámeny vyhľadávania referencií za diagnózu.

**Návrh aplikácie:** Začnite pevne stanoveným fiktívnym prípadom a výslovným uvedením pôvodu údajov.
Skutočné nasadenie by vyžadovalo overenie identity, autorizáciu na úrovni záznamu,
prístup v nevyhnutnom rozsahu, pravidlá uchovávania a primerane chránené záznamy
o audite. Zdravotnícka organizácia musí samostatne posúdiť príslušné právne,
klinické a zmluvné požiadavky; nastavenie SDK nemôže potvrdiť súlad s HIPAA.
—

**Vyskúšajte:** Nájdite `healthcare` vo výstupe klienta. Klient zavolá
`get_training_case` s `case_id="DEMO-001"` a vráti
fiktívny pracovný postup a tri kroky kontroly: potvrdiť testovaciu vzorku, porovnať ju so
schváleným zdrojom a požiadať o odbornú klinickú kontrolu interpretácie.
Neprijíma žiadne príznaky, anamnézu, identifikátor pacienta ani ľubovoľný dopyt.
Iné ID prípadov a chýbajúce povinné argumenty vyvolajú chybu.

**Poučenie:** Pred pridaním konektora k elektronickému zdravotnému záznamu definujte hranice používania údajov
(EHR) . Tento príklad načítava vzdelávaciu referenciu; neurčuje
diagnózu, neodporúča liečbu, neintegruje sa s EHR a nepreukazuje klinickú
účinnosť.

**Návrhové cvičenie:** Nakreslite hranice autorizácie medzi hostiteľom, serverom
MCP a úložiskom EHR. Rozhodnite, kde sa bude overovať
prístup požadujúceho zdravotníckeho pracovníka pri **každej požiadavke**. . Opíšte užitočné udalosti auditu bez zaznamenávania
textu pacienta do diagnostických záznamov.

**Pred tvrdením o zlepšení vykonajte merania:** Pomocou syntetických údajov
schválených klinickými pracovníkmi vyhodnoťte vernosť zdrojom a vynechané informácie. Príklad
nepreukazuje klinickú bezpečnosť, účinnosť v reálnom svete ani súlad s právnymi predpismi: neuskutočnila sa
klinická štúdia, reálne nasadenie ani posúdenie súladu.

### Scenár 3: Výpočty finančného rizika

**Problém:** Viaceré oddelenia potrebujú reprodukovateľný výpočet s výslovne určenými
vstupmi a sledovateľným vzorcom namiesto čísel generovaných modelom bez kontroly.

**Návrh aplikácie:** Deterministické výpočty ponechajte v aplikačnom kóde.
Prostredníctvom MCP sprístupnite obmedzené vstupy a štruktúrované výstupy. Verziujte vzorec
nezávisle od protokolu a zachovajte dostatočné údaje o pôvode na kontrolu.

**Vyskúšajte:** Nájdite `finance` vo výstupe klienta. Klient zavolá
`estimate_demo_expected_loss` s týmito reťazcovými argumentmi:

```json
{
  "exposure_usd": "1000.00",
  "default_probability": "0.02",
  "recovery_rate": "0.40"
}
```

Ukážkový vzorec násobí expozíciu pravdepodobnosťou zlyhania a
následne výsledok násobí jedným mínus mierou návratnosti. Očakávaná strata je `"12.00"` USD.
Výstup obsahuje vstupné reťazce, `formula_version="demo-el-v1"`,
`synthetic=true`a upozornenie, že nejde o kalibrovaný model rizika
ani o finančné poradenstvo.

Sumy sú desatinné reťazce od nuly po `999999999.99`, s najviac dvoma
desatinnými miestami. Pravdepodobnosti a miery návratnosti sú od nuly po jeden, s
najviac štyrmi desatinnými miestami. Zápis v exponenciálnom tvare, nekonečné hodnoty a
hodnoty mimo povoleného rozsahu sa odmietajú. `Decimal` Aritmetika s desatinnými číslami zabraňuje odchýlkam
spôsobeným reprezentáciou s pohyblivou rádovou čiarkou; konečná suma sa zaokrúhľuje na centy metódou polovice nahor.

**Poučenie:** Reprodukovateľný vzorec nepreukazuje kalibráciu modelu,
spravodlivosť, regulačné schválenie ani vhodnosť na poskytovanie úverov či investovanie.
Na to sú potrebné nezávislé dôkazy a riadenie.

**Návrhové cvičenie:** Pridajte druhú verziu vzorca pomocou syntetických testovacích vzoriek.
Vyžadujte výslovný výber verzie a regresné prípady na hraniciach zaokrúhľovania.
Vysvetlite, ako by audítor rozlíšil zmenu vzorca od zmeny vstupov.

**Pred tvrdením o zlepšení vykonajte merania:** Overte známe výstupy, hraničné prípady
a správanie pri odmietnutí. Testy overujú aritmetiku a správanie transportu,
nie presnosť predikcie rizika, odhaľovanie podvodov ani súlad s regulačnými požiadavkami.

## Poučenia zo zdokumentovaných externých projektov

Prečítajte si [sprievodcu servermi MCP od spoločnosti Microsoft](microsoft-mcp-servers.md) so zdrojmi,
hranicami nastavenia a stavom kompatibility jednotlivých serverov. Verejné úložisko
ani prístupná webová stránka nedokazujú `2026-07-28` kompatibilitu na úrovni protokolu.

### Automatizácia prehliadača pomocou Playwright MCP

V [zdrojovom kóde Playwright MCP](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
sa opisujú nástroje prehliadača využívajúce štruktúrované snímky prístupnosti.
Snímka prístupnosti predstavuje prístupné prvky stránky a
ich vzájomné vzťahy ako štruktúrované údaje.
Použite implementáciu vydavateľa namiesto toho, aby ste ju rekonštruovali pomocou
vymysleného `createServer` rozhrania API.

Na vzdelávací experiment použite izolovaný profil prehliadača a jednorazovú
lokálnu stránku. Najskôr požiadajte o navigáciu a kontrolu, potom porovnajte každý vygenerovaný
test s výslovnými tvrdeniami. Obsah stránky považujte za nedôveryhodný vstup.
Prístup k prehliadaču môže sprístupniť poverenia a vykonávať zápisy; MCP samo osebe
nesandboxuje prehliadač ani nezaručuje auditovateľnosť každej interakcie.

Predtým, než sa spoľahnete na Playwright MCP, overte podporované revízie protokolu a
správanie prehliadača vo verzii, ktorú používate; vplyv na produktivitu
merajte osobitne.

### Azure MCP a hosting sú rozdielne témy

V [súbore README pre Azure MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
sa opisujú nástroje pre služby Azure a samostatné možnosti vzdialeného hostingu.
Azure MCP Server nie je synonymom spravovaného hostingu ľubovoľných aplikácií MCP.
Ak sa rozhodnete nasadiť aplikáciu, použite zdokumentované šablóny nasadenia;
v tejto lekcii nie je spustiteľný `mcp.microsoft.com/v1` vlastný prostriedok.

Pri experimente pred pripojením účtu určte jednu operáciu iba na čítanie a rolu
s najnižšími potrebnými oprávneniami. Nepovoľujte operácie zápisu
len preto, aby ste preskúmali katalóg.

Vo vlastnom prostredí overte prístup k službám Azure, nasadenie, konfiguráciu identity, hranice
cloudových oprávnení a revízie protokolu.

### NLWeb a Foundry

V [súbore README pre NLWeb](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md)
sa opisujú konverzačné rozhrania webových stránok využívajúce štruktúrovaný webový obsah a
schopnosť určenú pre MCP `ask` . Predstavuje implementácie na overenie koncepcie,
nie všeobecnú záruku pre každé nasadenie.

Staré [experimentálne úložisko Foundry](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
teraz používateľov presmerúva na vzdialenú ukážkovú verziu servera Foundry MCP. Neriaďte sa
starými experimentálnymi pokynmi na spustenie, akoby opisovali aktuálnu službu.

Overte podporu protokolu a pripravenosť na produkčné nasadenie pre konkrétne nasadenie;
nepredpokladajte, že ktorýkoľvek z projektov má namerané výsledky u zákazníkov.

## Praktické projekty

Ide o zadania na rozšírenie, nie o ďalšie dokončené alebo otestované ukážky.
Začnite lokálne so syntetickými testovacími vzorkami a napodobnenými poskytovateľmi.

### Projekt 1: Vytvorenie smerovania medzi viacerými poskytovateľmi

**Cieľ:** Zachovať jedno rozhranie MCP a porovnať tri adaptéry modelov.

Implementujte smerovaciu politiku na strane hostiteľa s explicitnými ID poskytovateľov a modelov.
Začnite tromi deterministickými lokálnymi stubmi a potom otestujte nedostupných poskytovateľov,
časové limity a odlišné formáty odpovedí. Poverenia poskytovateľov držte mimo
promptov a správy zdrojového kódu. Vyrovnávaciu pamäť zohľadňujúcu nájomníkov pridajte až po stanovení pravidiel
jej zneplatňovania. Zaznamenávajte rozhodnutia o smerovaní, latenciu a chyby bez
ukladania citlivých tiel požiadaviek do protokolu.

**Dôkazy o splnení kritérií:** Spustite rovnakú sadu testovacích prípadov cez každý adaptér; ukážte,
ktorý poskytovateľ spracoval jednotlivé požiadavky, otestujte šírenie časových limitov a preukážte,
že položka vo vyrovnávacej pamäti nemôže prekročiť hranice nájomníka ani oprávnení. Ovládací panel
je užitočný len vtedy, ak odráža tieto merania, a nie vymyslené úspory.

### Projekt 2: Správa schválených verzií promptov

**Cieľ:** Verzujte, kontrolujte a načítavajte prompty prostredníctvom jednotného API.

Rozšírte scenár podpory o úložisko verzovaných promptov. Oddeľte koncepty a
schválené verzie, vynucujte schválenie v kóde aplikácie a samostatne povoľujte čítanie
a zmeny. Zahrňte verziu promptu do záznamov hodnotenia.
Pri modernom MCP nezávisí katalóg nástrojov od predchádzajúcich požiadaviek
pripojenia; prístup k chráneným údajom vynucujte pri vykonávaní.

**Dôkazy o splnení kritérií:** Ukážte, že neoprávnená zmena zlyhá, neschválená
verzia sa nemôže poskytovať ako schválená a hodnotenie možno zopakovať
voči určenej verzii. Používajte iba lokálne testovacie úložisko.

### Projekt 3: Generovanie obsahu s kontrolou

**Cieľ:** Vytvorte pracovný postup generovania s kontrolou, spätnou väzbou a sledovateľnosťou pôvodu.

Použite nástroj podpory a prompt na prípravu kontextu pre lokálny stub modelu.
Získaný obsah uchovávajte oddelene od dôveryhodných pokynov. Pri každom návrhu uložte
verziu zdroja, konfiguráciu modelu a rozhodnutie kontrolóra.
Zverejnenie nastavte ako samostatnú, výslovne autorizovanú operáciu; v tomto cvičení nepridávajte
skutočné odosielanie e-mailov ani zápisy do systémov podpory či sociálnych médií.

**Dôkazy o splnení kritérií:** Predveďte generovanie návrhu, zamietnutie a schválenie
v rámci kontroly a vstup obsahujúci zavádzajúce vložené pokyny.
Merajte vecnú zhodu s pevne danými článkami, nielen plynulosť výstupu.

## Budúce smery a výskum

Považujte tieto body za otázky na preskúmanie, nie za implementované záruky protokolu:

- Ako by mali oprávnenia a aktuálnosť vyrovnávacej pamäte spolu fungovať naprieč organizáciami?
- Ktorým multimodálnym pracovným postupom viac vyhovujú zdroje MCP než vstup nástroja?
- Ako môže hostiteľ pred povolením
  aktualizovaného servera porovnať zmeny schémy, oprávnení a verzií?
- Aké dôkazy by mal register vyžadovať okrem opisu vydavateľa?
- Ako by malo nasadenie na okraji vyvažovať obmedzenia zdrojov a latenciu odpovede?

Porovnajte návrhy so
[súčasnou špecifikáciou](https://modelcontextprotocol.io/specification/2026-07-28/)
a [rozšíreniami](https://modelcontextprotocol.io/extensions/overview).
Nenazývajte navrhované rozšírenie súladu ani certifikačný proces funkciou, ktorá už
existuje.

## Overte si porozumenie

1. Ktoré pole vo výstupe klienta ukazuje, že prípad zo zdravotníctva je
   syntetický? Prečo tento výsledok nedokazuje klinickú účinnosť?
2. Overte, že `finance.expected_loss_usd` je `"12.00"`. Vypočítajte
   1,000 × 0.02 × (1 − 0.40) a porovnajte ho s výsledkom.
3. Ak prompt vyžaduje schválenie človekom, čo ďalšie musí aplikácia urobiť
   pred zverejnením odpovede?

**Overenie:** Pole zdravotníckeho objektu `synthetic` je `true`; fiktívny
testovací prípad nie je klinická štúdia. Výpočet je 12 USD. Aplikácia
musí sama vynucovať kontrolu a oprávnenia: samotný text promptu nezabráni
zápisu.

## Ďalšie cvičenia

1. Nahraďte politiku aplikácie v jednom scenári a zároveň zachovajte jeho rozhranie MCP.
   Určte, ktoré testy by sa mali zmeniť a ktoré by mali zostať nezmenené.
2. Napíšte technickú špecifikáciu jedného praktického projektu vrátane hraníc údajov,
   správania pri zlyhaní a vykonateľných kritérií prijatia.
3. Vyberte externý server zo sprievodnej príručky. Zaznamenajte jeho presné vydanie,
   verziu hostiteľa, prenos, odpoveď na zisťovanie a výsledok jedného nástroja iba na čítanie.
   Zaznamenajte každý krok, ktorý nemôžete vykonať, a vysvetlite prečo.
4. Navrhnite experiment v inom odvetví. Oddeľte ilustračné ciele od
   nameraných výsledkov a uveďte, čo by vyvrátilo vašu hypotézu.

## Ďalšie zdroje

- [Oficiálna súprava SDK pre Python v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/2118f14f8a19bc158d8a1cf90af58d85d187f849)
- [Životný cyklus k 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Oprávnenia k 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Adresár projektov MCP spoločnosti Microsoft](https://github.com/microsoft/mcp)

## Zhrnutie a ďalšie kroky

Ukážka používa MCP na sprístupnenie syntetických referencií a deterministických
aritmetických výpočtov. Za oprávnenia, kontrolu aj prípadné volania modelov však naďalej zodpovedá aplikácia.
Opisy externých serverov v zdrojoch nedokazujú kompatibilitu
ani bezpečnosť.

Voliteľne si pozrite [príručku k serverom Microsoft](microsoft-mcp-servers.md), alebo
pokračujte v sprievodcovi na [Module 10: Vytváranie pracovných postupov MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->