# Poučení z raného zavádění

[![Video představující zkušenosti prvních uživatelů MCP](../../../translated_images/cs/08.980bb2babbaadd8a.webp)](https://youtu.be/jds7dSmNptE)

Pokud video ukazuje starší syntaxi SDK, použijte níže uvedený verzovaný zdrojový kód.

MCP standardizuje přístup k nástrojům, zdrojům a promptům. Nevybírá
model, nevynucuje dodržování oborových předpisů ani sám o sobě nezajišťuje bezpečnost akcí nástrojů.
Tento modul rozlišuje **ilustrativní výukové scénáře** od **dokumentovaných
externích projektů**, a poté ze scénářů vytvoří spustitelnou místní aplikaci.

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Středně pokročilá, s pokyny vhodnými i pro začátečníky. **Doba:** 20–40 minut
na hlavní lekci a místní cvičení, bez přípravy a stahování. Dokončení
volitelných projektů zabere více času.

## Než začnete

Navazujte na [Modul 06: Komunita a příspěvky](../06-CommunityContributions/README.md).
Projděte si jeho pojmy a seznamte se s tím, jak spolu souvisejí hostitel, klient, server, nástroj, zdroj a
prompt.
Pokud vám nejsou známé, vraťte se k [základním pojmům](../01-CoreConcepts/README.md).
Místní cvičení vyžaduje Python a terminál; pokyny k
[nastavení](samples/python/README.md) uvádějí potřebné verze. Není potřeba cloudový
účet ani skutečná zákaznická data.

V této lekci je **testovací fixture** pevně danými testovacími daty, **směrování modelu** znamená
volbu poskytovatele modelu, který zpracuje požadavek, a **autorizace** znamená
ověření, zda má určitá identita oprávnění provést akci.
Zkratka **SDK** označuje sadu pro vývoj softwaru, **schéma** popisuje strukturu
dat a **transport** přenáší zprávy mezi klientem a serverem.
**JSON-RPC** je formát zpráv, který MCP používá pro požadavky, odpovědi a
oznámení; **metadata** jsou doplňující informace připojené ke zprávě.
Mezipaměť **cache** dočasně ukládá výsledky pro opakované použití; **tenant** je
organizace nebo jiný izolovaný zákazník.

Postupujte takto: spusťte místního klienta, přečtěte si tři scénáře, ověřte si
porozumění a pak se rozhodněte, zda prozkoumáte
[příručku k serverům Microsoft](microsoft-mcp-servers.md). Příručka představuje volitelnou
odbočku před pokračováním do [Modulu 10: Vytváření pracovních postupů MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

## Cíle učení

Na konci tohoto modulu budete umět:

- Analyzovat požadavky na integraci zákaznické podpory, zdravotnictví a finančních služeb.
- Vytvořit a používat aplikaci MCP s nástroji, zdroji a prompty.
- Rozlišit možnosti protokolu od zásad hostitele, poskytovatele a autorizace.
- Vyhodnotit externí implementaci na základě zdrojů a spustitelných důkazů.
- Navrhovat experimenty se směrováním, správou promptů a generováním podléhajícím kontrole.

## Spuštění výukové aplikace

Začněte ukázkou v jazyce [Python](samples/python/README.md). Používá oficiální
`mcp==2.3.0` SDK a pouze syntetická data. Není potřeba účet, klíč API, stažení modelu,
záznam pacienta, databáze ani placený zdroj.

Tento [server](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) zpřístupňuje tři nástroje pouze pro čtení, zdroj
a prompt. Tento [klient](../../../07-LessonsfromEarlyAdoption/samples/python/client.py) spouští server přes
standardní vstup a výstup (stdio), zjišťuje jeho možnosti a volá jednotlivé
funkce. Jednou spusťte ukázku podle souboru README a při čtení níže uvedených scénářů si ponechte výstup JSON otevřený.
Pokud zjišťování možností vyprší, podívejte se do části věnované řešení problémů v ukázce a použijte uvedené očekávané hodnoty, abyste mohli sledovat
probírané koncepty, zatímco budete zkoumat
chybu.

Jeden spustitelný jazyk usnadňuje porovnání oborových lekcí. V případě jiných jazyků
si prohlédněte funkční implementace ve verzovaných ukázkách
[C# a](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/csharp)
a [Java](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/java/containerapp).
Jde o samostatné artefakty modulu 04, nikoli o implementace v C a#/Java
těchto scénářů modulu 07.

### Co se změnilo v protokolu

V [protokolu změn z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
jsou popsány změny důležité pro tyto příklady. SDK zpracovává zprávy protokolu, takže se aplikační kód může soustředit na nástroje a data.
Zprávy protokolu zpracovává SDK, takže se aplikační kód může soustředit na nástroje a data.

- Moderní požadavky jsou soběstačné; nevyžadují
  `initialize`/`notifications/initialized` navázání spojení ani relaci na úrovni protokolu.
- `server/discover` oznamuje podporované verze a možnosti.
- Každý požadavek obsahuje verzi protokolu a možnosti klienta v `_meta`.
  Výsledky obsahují `resultType` pro určení svého typu. U výsledků, které lze ukládat do mezipaměti,
  `ttlMs` uvádí dobu platnosti v milisekundách a `cacheScope` označuje
  zda je odpověď určena pro veřejné, nebo soukromé použití.
- Chybějící zdroje používají chybu JSON-RPC `-32602`; nepodporované revize používají `-32022`.
- Požadavky přes Streamable HTTP vyžadují `Mcp-Method` a případně také `Mcp-Name`.
  Tato ukázka používá stdio a **netestuje hlavičky HTTP ani vzdálenou autorizaci**.
- Nové aplikace by neměly používat zastaralé Roots, Sampling ani Logging.
  Volání poskytovatelů modelů ponechte v aplikaci a diagnostické výpisy stdio zapisujte do stderr.

Obálky zpráv zpracovává SDK. Samotný jazyk `Client(mode="2026-07-28")` Python není
důkazem zjištění možností: tento režim předává jako počáteční hodnotu místní výsledek zjišťování. Ukázka
výslovně odesílá požadavek na zjištění podprocesu a přijímá ověřenou odpověď.
SDK může podporovat i starší klienty; nejde o ukázku odmítání zastaralých verzí.

## Tři ilustrativní scénáře

Jde o **vymyšlené výukové scénáře**, nikoli o zprávy týkající se jmenovaných ani anonymních
zákazníků. Nejsou podloženy žádným měřeným snížením nákladů, zlepšením klinických výsledků,
zrychlením nasazení ani certifikací shody.

### Scénář 1: Podpora podnikových zákazníků

**Problém:** Různé týmy podpory chtějí poskytovat konzistentní odpovědi a zároveň experimentovat
s různými poskytovateli modelů. Sdílené znalosti by neměly záviset na trénovacích datech modelu
ani mu umožňovat měnit zákaznické účty.

**Návrh aplikace:** Schválené články podpory zpřístupněte prostřednictvím nástroje pouze pro čtení,
zviditelněte jejich revize a nabídněte opakovaně použitelný prompt pro kontrolu. Hostitel
vybírá model a předkládá navrženou odpověď ke kontrole. Samostatný
nástroj pro zápis do ticketů, pokud bude později přidán, vyžaduje vlastní zásady autorizace a potvrzování;
prompt žádající o schválení není mechanismus vynucování.

**Vyzkoušejte:** Ve výstupu klienta najděte `support`. Klient zavolá
`lookup_support_article` s `topic="billing"`.
Výsledek obsahuje článek `KB-DEMO-001`, jeho revizi, pevně stanovené pokyny a
`requires_human_review=true`. `account_access` Téma
varuje před vyžadováním hesel nebo přístupových tokenů. Neznámá témata vracejí výslovné chyby nástroje.

Tento `review_support_response` prompt obsahuje vybraný článek a revizi.
Načtení promptu nespouští model ani neodesílá zákaznickou odpověď. Zdroj
`training://scenarios` popisuje pevně danou datovou sadu a hranice použití dat.

**Poučení:** MCP standardizuje rozhraní pro schválené kontextové informace. Směrování modelů,
ukládání přihlašovacích údajů, izolace mezipaměti, vynucování kontroly a oprávnění v systému
ticketů zůstávají odpovědností aplikace. Anotace nástrojů jsou vodítka,
nikoli mechanismy řízení přístupu.

**Cvičení k návrhu:** Navrhněte klíč mezipaměti obsahující tenanta, revizi článku,
kontext autorizace a konfiguraci modelu. Vysvětlete, jak zrušení přístupu
zneplatní odpovědi uložené v mezipaměti. Neukládejte text zákazníků do mezipaměti jen proto, že dva
požadavky vypadají podobně.

**Než budete tvrdit, že došlo ke zlepšení, měřte:** Pro každého poskytovatele použijte stejné syntetické otázky a
kritéria pro hodnocení. Samostatně zaznamenávejte správnost odpovědi, přiřazení zdrojů,
latenci, počet tokenů a skutečné cenové vstupy. Ukázka nevolá žádné modely,
a neposkytuje tedy důkazy o nákladech na model ani o kvalitě odpovědí.

### Scénář 2: Zdravotnické reference a lidská kontrola

**Problém:** Klinický tým chce nacvičovat kontrolu souhrnů generovaných umělou inteligencí,
aniž by odhalil údaje o pacientech nebo zaměňoval vyhledání referenčních informací za diagnózu.

**Návrh aplikace:** Začněte s pevně daným fiktivním případem a výslovně uveďte původ informací.
Skutečné nasazení by vyžadovalo ověřování identity, autorizaci na úrovni záznamu,
přístup pouze k nezbytným údajům, pravidla uchovávání a náležitě chráněné auditní
události. Zdravotnická organizace musí samostatně posoudit příslušné právní,
klinické a smluvní požadavky; nastavení SDK nemůže certifikovat shodu s předpisy HIPAA.
Požadavky na shodu s předpisy HIPAA.

**Vyzkoušejte:** Najděte `healthcare` ve výstupu klienta. Klient zavolá
`get_training_case` s `case_id="DEMO-001"` a vrátí
fiktivní pracovní postup a tři kroky kontroly: ověřte testovací fixture, porovnejte ji se
schváleným zdrojem a v případě interpretace vyhledejte odbornou klinickou kontrolu.
Nepřijímá žádné příznaky, anamnézu, identifikátor pacienta ani libovolný dotaz.
Ostatní ID případů a chybějící povinné argumenty skončí chybou.

**Poučení:** Než přidáte konektor k elektronickému zdravotnímu záznamu, určete hranice dat
(EHR) . Tento příklad načítá výukové referenční informace; nestanovuje
diagnózu, nedoporučuje léčbu, neintegruje se s EHR ani neprokazuje klinickou
účinnost.

**Cvičení k návrhu:** Znázorněte hranici autorizace mezi hostitelem, serverem
MCP a úložištěm EHR. Určete, kde ověřovat oprávnění zdravotnického pracovníka
při **každém požadavku**. Popište užitečné auditní události, aniž byste do diagnostických protokolů zapisovali
text pacientů.

**Než budete tvrdit, že došlo ke zlepšení, měřte:** Pomocí syntetických testovacích dat schválených klinickými pracovníky
vyhodnoťte věrnost zdrojům a vynechané informace. Tento příklad neprokazuje klinickou bezpečnost, účinnost v praxi ani právní
shodu: nebyla provedena žádná klinická studie, skutečné nasazení ani posouzení souladu.
shodu: nebyla provedena žádná klinická studie, skutečné nasazení ani posouzení souladu.

### Scénář 3: Finanční výpočet rizika

**Problém:** Více oddělení potřebuje reprodukovatelný výpočet s výslovně uvedenými
vstupy a dohledatelným vzorcem namísto čísel generovaných modelem bez kontroly.

**Návrh aplikace:** Deterministické výpočty ponechte v aplikačním kódu.
Prostřednictvím MCP zpřístupněte omezené vstupy a strukturované výstupy. Verzi vzorce
spravujte nezávisle na protokolu a zachovejte dostatek údajů o původu pro kontrolu.

**Vyzkoušejte:** Najděte `finance` ve výstupu klienta. Klient zavolá
`estimate_demo_expected_loss` s těmito řetězcovými argumenty:

```json
{
  "exposure_usd": "1000.00",
  "default_probability": "0.02",
  "recovery_rate": "0.40"
}
```

Ukázkový vzorec násobí expozici pravděpodobností selhání
a následně jedničkou minus mírou návratnosti. Očekávaná ztráta činí `"12.00"` USD.
Výstup obsahuje vstupní řetězce, `formula_version="demo-el-v1"`,
`synthetic=true`, a upozornění, že nejde o kalibrovaný model rizika
ani o finanční poradenství.

Částky jsou desetinné řetězce od nuly do `999999999.99`, nejvýše se dvěma
desetinnými místy. Pravděpodobnosti a míry návratnosti jsou v rozmezí od nuly do jedné,
nejvýše se čtyřmi desetinnými místy. Vědecký zápis, nekonečné hodnoty a
hodnoty mimo povolený rozsah jsou odmítnuty. `Decimal` Aritmetika s
desetinnými čísly předchází nepřesnostem binární reprezentace s plovoucí desetinnou čárkou; výsledná částka se zaokrouhluje na centy metodou half-up.

**Poučení:** Reprodukovatelný vzorec nedokazuje kalibraci modelu,
spravedlivost, regulatorní schválení ani vhodnost pro poskytování úvěrů či investování.
To vyžaduje nezávislé důkazy a řádnou správu.

**Cvičení k návrhu:** Přidejte druhou verzi vzorce s využitím syntetických testovacích dat.
Vyžadujte výslovný výběr verze a regresní testovací případy na hranicích zaokrouhlování.
Vysvětlete, jak by auditor rozlišil změnu vzorce od změny vstupů.

**Než budete tvrdit, že došlo ke zlepšení, měřte:** Ověřte známé výstupy, hraniční případy
a chování při odmítnutí. Testy ověřují aritmetiku a chování transportu,
nikoli přesnost predikce rizik, odhalování podvodů ani soulad s předpisy.

## Poučení z dokumentovaných externích projektů

Přečtěte si [příručku k serverům MCP od Microsoftu](microsoft-mcp-servers.md) včetně zdrojů,
omezení nastavení a stavu kompatibility jednotlivých serverů. Veřejné úložiště
ani dostupná webová stránka samy o sobě nedokládají `2026-07-28` kompatibilitu na úrovni protokolu.

### Automatizace prohlížeče pomocí Playwright MCP

Zdrojový kód [Playwright MCP](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
popisuje nástroje pro prohlížeč využívající strukturované snímky přístupnosti.
Snímek přístupnosti představuje přístupné prvky stránky
a jejich vzájemné vztahy ve strukturované podobě.
Použijte implementaci vydavatele, místo abyste ji rekonstruovali pomocí
vymyšleného `createServer` rozhraní API.

Pro výukový experiment použijte izolovaný profil prohlížeče a dočasnou
místní stránku. Nejprve vyzkoušejte navigaci a kontrolu a potom porovnejte případný vygenerovaný
test s výslovnými kontrolními podmínkami. Obsah stránky považujte za nedůvěryhodný vstup.
Přístup k prohlížeči může odhalit přihlašovací údaje a umožnit zápis; MCP samo o sobě
neizoluje prohlížeč v sandboxu ani nezaručuje auditovatelnost každé interakce.

Než se na Playwright MCP spolehnete, ověřte podporované revize protokolu a
chování prohlížeče pro používanou verzi; vliv na produktivitu
měřte samostatně.

### Azure MCP a hostování jsou různé záležitosti

Soubor [README Azure MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
popisuje nástroje pro služby Azure a samostatné možnosti vzdáleného hostování.
Azure MCP Server není totéž co spravované hostování libovolných aplikací MCP.
Pokud se rozhodnete aplikaci nasadit, použijte dokumentované šablony nasazení;
v této lekci není žádný spustitelný `mcp.microsoft.com/v1` vlastní prostředek.

Před připojením účtu pro experiment určete jednu operaci pouze pro čtení a roli
s nejnižšími potřebnými oprávněními. Nezapínejte operace zápisu
jen proto, abyste prozkoumali katalog.

Ve vlastním prostředí ověřte přístup ke službám Azure, nasazení, konfiguraci identity,
hranice oprávnění cloudu a revize protokolu.

### NLWeb a Foundry

Soubor [README NLWeb](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md)
popisuje konverzační rozhraní webových stránek využívající strukturovaný webový obsah a
možnost `ask` přístupu přes MCP. Představuje implementace jako ověření konceptu,
nikoli jako obecnou záruku pro každé nasazení.

Staré experimentální úložiště [Foundry](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
nyní uživatele přesměrovává na vzdálenou předběžnou verzi Foundry MCP Serveru. Neřiďte se
starými experimentálními pokyny ke spuštění, jako by šlo o aktuální službu.

Ověřte podporu protokolu a připravenost konkrétního nasazení pro produkční provoz;
nepředpokládejte, že kterýkoli projekt prokázal měřitelné výsledky u zákazníků.

## Praktické projekty

Jde o zadání rozšíření, nikoli o další hotové nebo otestované ukázky.
Začněte místně se syntetickými testovacími daty a napodobenými poskytovateli.

### Projekt 1: Vytvoření směrování mezi více poskytovateli

**Cíl:** Zachovat jedno rozhraní MCP a porovnat tři adaptéry modelů.

Implementujte směrovací zásadu na straně hostitele s explicitními ID poskytovatelů a modelů.
Začněte třemi deterministickými lokálními stuby a poté otestujte nedostupné poskytovatele,
časové limity a odlišné formáty odpovědí. Přihlašovací údaje poskytovatelů uchovávejte mimo
prompty a správu zdrojového kódu. Mezipaměť zohledňující tenanty přidejte až po stanovení jejích
pravidel zneplatňování. Zaznamenávejte rozhodnutí o směrování, latenci a chyby, aniž byste
zaznamenávali citlivá těla požadavků.

**Důkazy o splnění kritérií:** Proveďte stejnou sadu testovacích dat přes každý adaptér; ukažte,
který poskytovatel zpracoval každý požadavek, otestujte předávání časových limitů a předveďte,
že záznam v mezipaměti nemůže překročit hranice tenantů ani oprávnění. Řídicí panel
je užitečný pouze tehdy, pokud odráží tato měření, nikoli vymyšlené úspory.

### Projekt 2: Správa schválených verzí promptů

**Cíl:** Verzujte, kontrolujte a načítejte prompty prostřednictvím jednotného rozhraní API.

Rozšiřte scénář podpory o úložiště promptů s verzováním. Oddělte koncepty od
schválených verzí, vynucujte schvalování v kódu aplikace a zvlášť autorizujte čtení
a změny. Do záznamů hodnocení zahrňte verzi promptu.
U moderního MCP nezávisí katalog nástrojů na předchozích
požadavcích připojení; přístup k chráněným datům vynucujte až při vykonání.

**Důkazy o splnění kritérií:** Ukažte, že neautorizovaná změna selže, neschválenou
verzi nelze poskytovat jako schválenou a hodnocení lze zopakovat
pro konkrétní verzi. Používejte pouze lokální testovací úložiště.

### Projekt 3: Generování obsahu s kontrolou

**Cíl:** Vytvořte pracovní postup generování s kontrolou, zpětnou vazbou a doložením původu.

Pomocí nástroje podpory a promptu připravte kontext pro lokální stub modelu.
Načtený obsah uchovávejte odděleně od důvěryhodných pokynů. U každého návrhu ukládejte
revizi zdroje, konfiguraci modelu a rozhodnutí kontrolora.
Zveřejnění proveďte jako samostatnou, výslovně autorizovanou operaci; pro toto cvičení
nepřidávejte skutečné zápisy do e-mailů, tiketů ani sociálních médií.

**Důkazy o splnění kritérií:** Předveďte generování návrhu, zamítnutí i schválení
při kontrole a vstup obsahující zavádějící vložené pokyny.
Měřte věcnou shodu s pevně danými články, nejen plynulost výstupu.

## Budoucí směry a výzkum

Považujte následující body za otázky k prozkoumání, nikoli za záruky implementované protokolem:

- Jak by měly autorizace a aktuálnost mezipaměti vzájemně působit napříč organizacemi?
- Které multimodální pracovní postupy těží z prostředků MCP namísto vstupu nástroje?
- Jak může hostitel před povolením porovnat změny schématu, oprávnění a verzí
  před aktualizací serveru?
- Jaké důkazy by měl registr vyžadovat nad rámec popisu vydavatele?
- Jak by mělo nasazení na okraji sítě vyvažovat omezené zdroje a latenci odpovědi?

Porovnejte návrhy s
[aktuální specifikací](https://modelcontextprotocol.io/specification/2026-07-28/)
a [rozšířeními](https://modelcontextprotocol.io/extensions/overview).
Nepopisujte navrhované rozšíření pro zajištění souladu ani certifikační proces jako
funkci, která již existuje.

## Ověřte si porozumění

1. Které pole ve výstupu klienta ukazuje, že zdravotnický případ je
   syntetický? Proč tento výsledek neprokazuje klinickou účinnost?
2. Ověřte, že `finance.expected_loss_usd` je `"12.00"`. Vypočítejte
   1,000 × 0.02 × (1 − 0.40) a porovnejte výsledek.
3. Pokud prompt požaduje schválení člověkem, co dalšího musí aplikace udělat
   před zveřejněním odpovědi?

**Kontrola:** Pole `synthetic` zdravotnického objektu je `true`; fiktivní
testovací data nejsou klinickou studií. Výpočet činí 12 USD. Aplikace
musí sama vynucovat kontrolu a autorizaci: samotný text promptu
nezabrání zápisu.

## Další cvičení

1. Nahraďte zásadu aplikace v jednom scénáři a přitom zachovejte jeho rozhraní MCP.
   Určete, které testy by se měly změnit a které by měly zůstat stejné.
2. Sepište technickou specifikaci jednoho praktického projektu včetně hranic
   dat, chování při selhání a spustitelných kritérií přijetí.
3. Vyberte externí server z doprovodné příručky. Zaznamenejte jeho přesné vydání,
   verzi hostitele, transport, odpověď na zjišťování a výsledek jednoho nástroje pouze pro čtení.
   Zaznamenejte všechny kroky, které nelze provést, a vysvětlete proč.
4. Navrhněte experiment v jiném odvětví. Oddělte ilustrativní cíle od
   naměřených výsledků a uveďte, co by vaši hypotézu vyvrátilo.

## Další zdroje

- [Oficiální Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/2118f14f8a19bc158d8a1cf90af58d85d187f849)
- [Životní cyklus k 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Autorizace k 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Adresář projektů MCP společnosti Microsoft](https://github.com/microsoft/mcp)

## Shrnutí a další kroky

Ukázka používá MCP ke zpřístupnění syntetických referencí a deterministické
aritmetiky. Aplikace má stále na starosti oprávnění, kontrolu i veškerá volání
modelů. Popisy externích serverů ve zdrojích nezaručují kompatibilitu
ani bezpečnost.

Volitelně si prostudujte [příručku serverů Microsoft](microsoft-mcp-servers.md), nebo
pokračujte v průvodci [Modul 10: Vytváření pracovních postupů MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->