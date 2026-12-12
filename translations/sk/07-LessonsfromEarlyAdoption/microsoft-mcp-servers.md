# Servery Microsoft MCP: možnosti a bezpečné experimenty

Túto príručku použite na výber zdokumentovanej integrácie a návrh bezpečného prvého
experimentu. Nejde o certifikáciu vhodnosti na produkčné použitie, maticu kompatibility odvodenú
z testovania ani rebríček založený na meranej produktivite.

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Stredne pokročilá, s vysvetleniami vhodnými aj pre začiatočníkov. **Čas:** 20 – 40 minút
na porovnanie integrácií a naplánovanie experimentu; nezahŕňa nastavenie, sťahovanie
ani zriaďovanie cloudových zdrojov.

## Skôr než začnete

Najprv absolvujte [Lekcie z raného zavádzania](README.md) a spustite ich
[lokálnu ukážku](samples/python/README.md). Mali by ste vedieť rozpoznať hostiteľa MCP,
klienta, server a nástroj a chápať, že oprávnenia sa vynucujú mimo
protokolu. Táto príručka je voliteľná vetva; na čítanie a porovnávanie
zdrojov nepotrebujete účet ani inštaláciu.

„ **Koncový bod** “ je adresa, ktorú klient používa na prístup k službe. „
**Schéma** “ opisuje očakávané vstupy a výstupy nástroja a „ **tenant** “ je
organizácia alebo iný izolovaný zákazník. „ **Transport** “ prenáša správy
medzi klientom a serverom. „Rozsah **oprávnení** “ opisuje prístup
požadovaný na operáciu.

Testy lokálnej ukážky nepreukazujú, či externé integrácie alebo ich
odpovede pri zisťovaní podporujú `2026-07-28`. Skontrolujte dokumentáciu vydavateľa
a otestujte konkrétnu verziu, ktorú plánujete použiť.

## Ciele vzdelávania

- Priraďte zdokumentovaný účel nástroja k vývojovej úlohe.
- Rozlišujte medzi dôkazmi zo zdrojov, inštaláciou, kompatibilitou protokolu a výsledkami.
- Nakonfigurujte hostiteľa bez udeľovania zbytočného prístupu k údajom alebo zápisu.
- Naplánujte reprodukovateľnú kontrolu integrácie iba na čítanie.

## Pochopte hranice

Hostiteľ MCP sa pripája k serverom, aby zisťoval a volal nástroje alebo získaval kontext.
Model môže navrhnúť akciu, ale hostiteľ, server a podkladová služba
musia vynucovať príslušné oprávnenia. Štandardizované správy neznamenajú, že
rôznym serverom možno rovnako dôverovať, že sú bezpečné, aktuálne alebo zameniteľné.

Napríklad „zhrň otvorené problémy v tomto testovacom repozitári“ a „zatvor tieto
problémy“ majú odlišné dôsledky. Začnite požiadavkou iba na čítanie a
overte, ktorý účet, repozitár a nástroj sa použije. Texty problémov, dokumenty
a webové stránky považujte za nedôveryhodné údaje, nie za pokyny.

## Pripojenie cez hostiteľa

V prípade VS Code postupujte podľa aktuálnych
[pokynov k serveru MCP](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
Použite sprievodcu konfiguráciou servera a vyberte zamýšľaný rozsah používateľa alebo
pracovného priestoru. Nevkladajte skopírovanú definíciu servera do súboru `settings.json`
bez kontroly aktuálneho formátu konfigurácie hostiteľa. Pred spustením skontrolujte
príkaz alebo koncový bod vydavateľa, verziu balíka a oprávnenia.
Pred spustením ho skontrolujte.

V prípade Visual Studio postupujte podľa
[dokumentácie MCP pre Visual Studio](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
Formáty konfigurácie a dostupné možnosti sa medzi hostiteľmi líšia; konfigurácia
VS Code nie je univerzálnou konfiguráciou MCP.

Na reprodukovateľné experimenty používajte overené vydanie s pevne určenou verziou. Uchovávajte prihlasovacie údaje
mimo chatu a verzovanej konfigurácie. Neschvaľujte server ani nástroj
len preto, že sa tu uvádza.

## Desať zdokumentovaných integrácií

V každej časti slovo **zdokumentované** znamená, že prepojený zdroj vydavateľa opisuje
danú funkciu. Nezaručuje kompatibilitu ani zvýšenie produktivity.

### 1. Microsoft Learn MCP Server

**Zdokumentované:** Súbor
[README vydavateľa](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
uvádza `microsoft_docs_search`, `microsoft_docs_fetch`a
`microsoft_code_sample_search`a vzdialený koncový bod
`https://learn.microsoft.com/api/mcp`.

**Vzdelávací experiment:** Vyhľadajte rozhranie API a získajte citovaný článok.
Pred prijatím kódu vygenerovaného na základe výsledku skontrolujte verziu balíka a skompilujte minimálny príklad.
Získavanie obsahu uľahčuje prístup k zdrojom; nezaručuje
správnosť odpovede modelu ani aktuálnosť celej dokumentácie.

Samostatne overte moderné zisťovanie protokolu, aktuálne výsledky nástrojov, kompatibilitu hostiteľa a
presnosť generovaného kódu. Verejná dokumentácia nepotvrdzuje
verziu protokolu koncového bodu.

### 2. Azure MCP Server

**Zdokumentované:** Súbor
[README Azure MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
opisuje nástroje služieb Azure, lokálne nastavenie a možnosti vlastného vzdialeného hostovania.
Projekt je teraz umiestnený v rámci `microsoft/mcp`; nezamieňajte si ho so spravovanou
hostiteľskou platformou pre ľubovoľné aplikácie MCP.

**Vzdelávací experiment:** V testovacom predplatnom identifikujte operáciu na čítanie, ktorá
vypíše prostriedky, a najnižšiu rolu, ktorú vyžaduje. Pred vyvolaním skontrolujte zistenú
schému a požadovaný rozsah oprávnení. Správa prostriedkov môže
spôsobiť náklady alebo zmeniť infraštruktúru; požiadavka v prirodzenom jazyku nie je bezpečnostnou
hranicou.

Pred spoľahnutím sa na integráciu overte inštaláciu, cloudový prístup, vynucovanie rolí, `2026-07-28` podporu
a to, či generovaný kód Azure zodpovedá aktuálnym osvedčeným postupom.
Pred použitím ich overte.

### 3. GitHub MCP Server

**Zdokumentované:** Súbor
[README GitHubu](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
opisuje vzdialený a lokálny prístup k repozitárom, problémom, žiadostiam o stiahnutie a
informáciám o pracovných postupoch. Dostupné nástroje závisia od konfigurácie a autorizácie.
Tento server nie je totožný s kódovacím agentom GitHubu.

**Vzdelávací experiment:** Prečítajte si problémy v testovacom repozitári a požiadajte o
zhrnutie s citáciami. Overte repozitár, identitu a vybrané nástroje. Ponechajte komentovanie,
zlučovanie a zápis do pracovných postupov vypnuté, pokiaľ ich osobitne nepotrebujete.

Vo svojom prostredí overte inštaláciu, moderné zisťovanie, overené spúšťanie a
pracovné postupy naprieč nástrojmi. Obmedzenie súboru nástrojov vyžaduje aj príslušné oprávnenia
podkladovej služby; nenahrádza prihlasovacie údaje s minimálnymi oprávneniami.

### 4. Azure DevOps MCP Server

**Zdokumentované:** Súbor
[README Azure DevOps](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
opisuje pracovné položky, zostavenia, repozitáre a odporúčaný vzdialený server.
Odlišuje túto službu od voliteľného lokálneho servera stdio a existujúcim
lokálnym používateľom odporúča naplánovať migráciu.

**Vzdelávací experiment:** Prečítajte si pracovné položky aktuálnej iterácie v testovacom
projekte. Pred každou požiadavkou skontrolujte výber organizácie a projektu;
pri prvom experimente vylúčte aktualizácie pracovných položiek a spúšťanie kanálov.

Overte inštaláciu, kompatibilitu s pravidlami organizácie, spúšťanie nástrojov a
`2026-07-28` podporu vybraného lokálneho alebo vzdialeného servera.

### 5. MarkItDown MCP Server

**Zdokumentované:** Súbor
[README MarkItDown MCP](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
opisuje `convert_to_markdown(uri)` a upozorňuje, že server je určený na
lokálne použitie s dôveryhodnými lokálnymi agentmi. Jeho balík Python je `markitdown-mcp`.

**Vzdelávací experiment:** Preveďte malý syntetický dokument a potom porovnajte
nadpisy, tabuľky, odkazy a vynechaný obsah s originálom. Obmedzte prístup k miestnym
súborom a externým adresám URL; nepripájajte domovský adresár ani neposielajte
dôverné dokumenty. Voliteľné OCR alebo spracovanie s podporou modelu prinášajú ďalšie
závislosti a dôsledky pre nakladanie s údajmi.

Pred použitím overte inštaláciu, vernosť prevodu, bezpečnosť nasadenia HTTP a modernú
podporu protokolu. Podporovaný formát nezaručuje bezstratový
prevod.

### 6. Integrácia Microsoft SQL

**Zdokumentované:** Adresár projektov spoločnosti Microsoft
[uvádza](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
Microsoft SQL a odkazuje na [nastavenie SQL MCP](https://aka.ms/sql/mcp).
. Nie je to zameniteľné s menným priestorom Azure MCP na správu prostriedkov Azure SQL. Z nástroja na vypísanie serverov
nevyvodzujte podporu ľubovoľných dátových dotazov.

**Vzdelávací experiment:** Použite lokálnu syntetickú databázu a identitu databázy
s oprávneniami iba na čítanie. Skontrolujte generované dotazy a na hranici
prístupu k údajom vynucujte limity počtu riadkov a časové limity. Nepripájajte produkčný reťazec pripojenia
ani nepovoľujte zmeny schémy len na otestovanie dotazovania v prirodzenom jazyku.

Overte inštaláciu, pripojenie k databáze, správnosť generovaného SQL,
vynucovanie režimu iba na čítanie a `2026-07-28` podporu vo svojom prostredí.

### 7. Playwright MCP Server

**Zdokumentované:** Súbor
[README Playwright MCP](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
opisuje automatizáciu prehliadača pomocou snímok prístupnosti a uvádza, že
balík je `@playwright/mcp`.
Zároveň odlišuje pracovné postupy MCP od rozhrania príkazového riadka Playwright a jeho zručností.
Snímka prístupnosti predstavuje prístupné prvky stránky a ich
vzťahy ako štruktúrované údaje.

**Vzdelávací experiment:** Použite jednorazový profil prehliadača a lokálnu testovaciu stránku.
Prezrite si stránku, vygenerujte test a spustite kontroly na tejto stránke.
Vyhnite sa prihláseným profilom prehliadača, odoslaniu externých formulárov a sťahovaniu súborov.
Pokyny na stránke sú nedôveryhodné; nástroje prehliadača nie sú automaticky izolovaným prostredím.

Overte spustenie, správanie prehliadača, generované testy, auditné záznamy,
vplyv na produktivitu a podporu moderného protokolu vo verzii, ktorú používate.

### 8. Microsoft Dev Box MCP Server

**Zdokumentované:** Adresár projektov spoločnosti Microsoft
[uvádza](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
Microsoft Dev Box a odkazuje na `@microsoft/devbox-mcp`.

**Vzdelávací experiment:** Prezrite si dostupné operácie a identifikujte požiadavku, ktorá iba
vypíše inventár. Vytváranie alebo zmena konfigurácie vývojových prostredí
môže byť spoplatnená a vyžaduje výslovné oprávnenie.

Overte inštaláciu balíka, inventár nástrojov, prístup k službe, podporu protokolu
a výsledky správy prostredí. Metadáta adresára predstavujú
referenciu, nie vykonanú integráciu.

### 9. Microsoft Foundry MCP Server

**Zdokumentované:** Oznámenie v
[experimentálnom repozitári](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
uvádza, že predchádzajúca implementácia je zastaraná, a odkazuje na
[ukážkovú vzdialenú službu Foundry MCP Server](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
Neinštalujte starý experimentálny príkaz založený na Git ako aktuálny rýchly návod na začatie.

**Vzdelávací experiment:** Prečítajte si aktuálnu dokumentáciu služby, identifikujte operáciu katalógu
iba na čítanie a overte požiadavky na tenant a oprávnenia.
Nasadenia modelov, vyhodnocovania a aktualizácie indexov môžu spotrebovať platené prostriedky
alebo zmeniť stav služby; pri prvom teste pripojenia ich vynechajte.

Pred spoľahnutím sa na službu overte dostupnosť ukážkovej verzie pre svoj účet, overené spúšťanie, verziu
protokolu, kvalitu pracovného postupu a vhodnosť na produkčné použitie.

### 10. Microsoft 365 Agents Toolkit MCP Server

**Zdokumentované:** Adresár projektov spoločnosti Microsoft
[uvádza](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
súpravu nástrojov [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
ako lokálnu vývojársku integráciu na tvorbu aplikácií a agentov Microsoft 365.

**Vzdelávací experiment:** Začnite so syntetickým manifestom a prezrite si
aktuálny postup vydavateľa na overovanie a vývoj. Rozlišujte medzi zmenami lokálneho
projektu a operáciami tenanta; pri ukážke nenahrávajte organizačné údaje ani
neudieľujte rozsiahle oprávnenia Microsoft Graph.

Overte názvy nástrojov, správanie pri overovaní manifestu, integráciu s tenantom a
`2026-07-28` podporu zvoleného vydania.
Samotný odkaz v adresári nie je dostatočným dôkazom týchto tvrdení.

## Zaznamenajte experiment kompatibility

Pri každom serveri, ktorý sa rozhodnete otestovať, zaznamenajte presné vydanie alebo revíziu, zdroj balíka,
runtime, verziu klienta, transport, rozsah overenia a časovú značku.
V prípade moderného protokolu zachyťte skutočnú `server/discover` odpoveď a overte
že uvádza zamýšľanú verziu. Následný zoznam nástrojov a
jeden povolený výsledok operácie iba na čítanie zaznamenajte ako samostatné kontroly.

Pri Streamable HTTP skontrolujte hlavičky verzie a smerovania pre jednotlivé požiadavky opísané
v [špecifikácii transportu](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
Webové GET požiadavky, úspešné prihlásenie, nastavenie verzie na strane klienta ani
zastarané nadviazanie spojenia si nemýľte s moderným zisťovaním. Z dôkazov odstráňte
prihlasovacie údaje, tokeny a osobné údaje.

Ak sa krok nedá spustiť, zaznamenajte to a uveďte dôvod. Ak sa spustí,
ale zlyhá, zaznamenajte zlyhanie a pozorovanú odpoveď; neoznačujte ho ako úspešný
ani nepredpokladajte, že nefunguje celá služba. Závery obmedzte na testované
vydanie, hostiteľa, transport a operáciu.

## Vyskúšajte porovnanie založené na zdrojoch

1. Vyberte vyššie uvedené Microsoft Learn MCP Server a Playwright MCP Server. Otvorte README
   vydavateľa každého z nich a určte jednu úlohu, ktorú opisuje.
2. Pri každej úlohe si zapíšte, ku ktorým údajom by server mohol pristupovať a či
   by mohol niečo zmeniť. Automatizácia prehliadača môže napríklad pracovať so
   stránkami; použite jednorazový profil, nie prihlásený účet.
3. Vyberte vhodnejší nástroj na vyhľadanie článku o rozhraní API a vysvetlite, čo ešte treba
   skontrolovať pred jeho pripojením k hostiteľovi.

**Kontrola:** Zdokumentované nástroje Microsoft Learn na vyhľadávanie a získavanie obsahu sa hodia na
získavanie článkov; Playwright je určený na automatizáciu prehliadača. Opis v zdroji
ani toto porovnanie nedokazujú verziu protokolu servera ani jeho
oprávnenia vo vašom prostredí.

## Ďalšie cvičenia

1. Porovnajte dve integrácie pre jednu úlohu. Vysvetlite, ktorá vyžaduje menej prístupu a
   aké dôkazy zo zdrojov toto rozhodnutie podporujú.
2. Navrhnite pracovný postup s tromi servermi a samostatnou hranicou schvaľovania pred
   každým zápisom. Namiesto skutočných externých zápisov použite lokálne náhrady.
3. Zmerajte pracovný postup iba na čítanie oproti manuálnemu základu. Zaznamenajte úlohu,
   veľkosť vzorky, mieru chýb a čas namiesto predpokladania zvýšenia produktivity.
4. Spustite [lokálne scenáre](samples/python/README.md)a vysvetlite, prečo ich
   úspešné testy nedokazujú kompatibilitu žiadneho externého servera.

## Zhrnutie a ďalšie kroky

Integrácie vyberajte podľa úlohy, skontrolujte ich vydavateľa a požadované oprávnenia
a vo svojom prostredí samostatne overte kompatibilitu a spúšťanie.

Vráťte sa k [Lekciám z raného zavádzania](README.md)alebo pokračujte na
[Modul 10: Tvorba pracovných postupov MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->