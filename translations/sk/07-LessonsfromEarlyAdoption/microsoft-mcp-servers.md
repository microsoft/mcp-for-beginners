# Servery MCP od Microsoftu: možnosti a bezpečné experimenty

Pomocou tejto príručky si vyberte zdokumentovanú integráciu a navrhnite bezpečný prvý
experiment. Nejde o certifikáciu pre produkčné použitie, maticu kompatibility odvodenú
z vykonaných testov ani rebríček založený na nameranej produktivite.

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Stredne pokročilá, s odporúčaniami vhodnými aj pre začiatočníkov. **Čas:** 20 – 40 minút
na porovnanie integrácií a naplánovanie experimentu, bez započítania nastavenia, sťahovania
a zriaďovania cloudových zdrojov.

## Skôr než začnete

Najprv absolvujte [Lekcie z raného zavádzania](README.md) a spustite jej
[miestnu ukážku](samples/python/README.md). Mali by ste vedieť rozpoznať hostiteľa MCP,
klienta, server a nástroj a rozumieť tomu, že oprávnenia sa vynucujú mimo
protokolu. Táto príručka je voliteľnou odbočkou; na čítanie a porovnávanie
zdrojov nepotrebujete účet ani inštaláciu.

„ **Koncový bod** “ je adresa, ktorú klient používa na pripojenie k službe. „
**Schéma** “ opisuje očakávané vstupy a výstupy nástroja a „ **tenant** “ je
organizácia alebo iný izolovaný zákazník. „ **Transport** “ prenáša správy
medzi klientom a serverom. „ **Rozsah oprávnení** “ opisuje prístup
požadovaný pre danú operáciu.

Testy miestnej ukážky nedokazujú, či externé integrácie alebo ich odpovede na zisťovanie
podporujú `2026-07-28`. Skontrolujte dokumentáciu vydavateľa
a otestujte konkrétnu verziu, ktorú plánujete používať.

## Ciele vzdelávania

- Priradiť zdokumentovaný účel nástroja k vývojovej úlohe.
- Rozlišovať medzi dôkazmi zo zdrojov, inštaláciou, kompatibilitou protokolu a výsledkami.
- Nakonfigurovať hostiteľa bez udeľovania zbytočného prístupu k údajom alebo zápisu.
- Naplánovať reprodukovateľnú kontrolu integrácie iba na čítanie.

## Pochopenie hraníc

Hostiteľ MCP sa pripája k serverom, aby zisťoval nástroje, volal ich alebo získaval kontext.
Model môže navrhnúť akciu, no hostiteľ, server a podkladová služba
musia vynucovať príslušné oprávnenia. Štandardizované správy neznamenajú, že
rôzne servery sú rovnako dôveryhodné, bezpečné, aktuálne alebo zameniteľné.

Napríklad požiadavky „zhrň otvorené problémy v tomto testovacom repozitári“ a „zatvor tieto
problémy“ majú odlišné dôsledky. Začnite požiadavkou iba na čítanie a
overte, ktorý účet, repozitár a nástroj sa použijú. Texty problémov, dokumenty
a webové stránky získané zo zdrojov považujte za nedôveryhodné údaje, nie za pokyny.

## Pripojenie cez hostiteľa

V prípade VS Code postupujte podľa aktuálnych
[pokynov pre server MCP](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
Použite riadený postup konfigurácie servera a vyberte zamýšľaný rozsah pre používateľa alebo
pracovný priestor. Nekopírujte definíciu servera do `settings.json`
bez toho, aby ste skontrolovali aktuálny formát konfigurácie hostiteľa. Pred
spustením skontrolujte príkaz alebo koncový bod vydavateľa, verziu balíka a oprávnenia.
servera.

V prípade Visual Studio postupujte podľa
[dokumentácie MCP pre Visual Studio](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
Formáty konfigurácie a dostupné možnosti sa medzi hostiteľmi líšia; konfigurácia
VS Code nie je univerzálnou konfiguráciou MCP.

Na reprodukovateľné experimenty používajte skontrolované, pripnuté vydanie. Poverenia
neuvádzajte v chate ani v odovzdanej konfigurácii. Neschvaľujte server alebo nástroj
len preto, že je uvedený tu.

## Desať zdokumentovaných integrácií

V každej časti výraz **zdokumentované** znamená, že prepojený zdroj vydavateľa opisuje
danú možnosť. Nezaručuje kompatibilitu ani zvýšenie produktivity.

### 1. Server MCP pre Microsoft Learn

**Zdokumentované:** Súbor
[README vydavateľa](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
uvádza `microsoft_docs_search`, `microsoft_docs_fetch`, a
`microsoft_code_sample_search`a vzdialený koncový bod
`https://learn.microsoft.com/api/mcp`.

**Vzdelávací experiment:** Vyhľadajte rozhranie API a načítajte citovaný článok.
Pred prijatím kódu vygenerovaného na základe výsledku skontrolujte verziu balíka a skompilujte minimálny príklad.
Získavanie informácií uľahčuje prístup k zdrojom; nezaručuje
správnosť odpovede modelu ani aktuálnosť celej dokumentácie.

Samostatne skontrolujte moderné zisťovanie protokolu, aktuálne výsledky nástrojov, kompatibilitu
hostiteľa a presnosť vygenerovaného kódu. Verejná dokumentácia nepotvrdzuje
verziu protokolu koncového bodu.

### 2. Server Azure MCP

**Zdokumentované:** Súbor
[README pre Azure MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
opisuje nástroje služieb Azure, miestne nastavenie a možnosti vlastného vzdialeného hostovania.
Projekt sa teraz nachádza v rámci `microsoft/mcp`; nezamieňajte ho so spravovanou
hostingovou platformou pre ľubovoľné aplikácie MCP.

**Vzdelávací experiment:** V testovacom predplatnom určte operáciu iba na čítanie
na zobrazenie zoznamu zdrojov a najmenšiu rolu, ktorú vyžaduje. Pred jej vyvolaním skontrolujte zistenú
schému a požadovaný rozsah oprávnení. Správa zdrojov môže
spôsobiť náklady alebo zmeniť infraštruktúru; požiadavka v prirodzenom jazyku nie je bezpečnostnou
hranicou.

Predtým, ako sa na integráciu spoľahnete, skontrolujte inštaláciu, prístup ku cloudu, vynucovanie rolí, `2026-07-28` podporu
a to, či vygenerovaný kód Azure dodržiava aktuálne postupy.
Pred použitím skontrolujte inštaláciu, kompatibilitu so zásadami organizácie, vykonávanie nástrojov a

### 3. Server GitHub MCP

**Zdokumentované:** Súbor
[README pre GitHub](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
opisuje vzdialený a miestny prístup k repozitárom, problémom, požiadavkám na stiahnutie a
informáciám o pracovných postupoch. Dostupné nástroje závisia od konfigurácie a autorizácie.
Tento server nie je totožný s kódovacím agentom GitHubu.

**Vzdelávací experiment:** Načítajte problémy z testovacieho repozitára a požiadajte o
zhrnutie s citáciami. Overte repozitár, identitu a vybrané nástroje. Možnosti komentovania,
zlučovania a zápisu do pracovných postupov nechajte vypnuté, ak nie sú osobitne potrebné.

Vo svojom prostredí skontrolujte inštaláciu, moderné zisťovanie, overené vykonávanie a
pracovné postupy naprieč nástrojmi. Obmedzenie súpravy nástrojov vyžaduje aj oprávnenia
podkladovej služby; nenahrádza poverenia s minimálnymi oprávneniami.

### 4. Server Azure DevOps MCP

**Zdokumentované:** Súbor
[README pre Azure DevOps](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
opisuje pracovné položky, zostavenia, repozitáre a odporúčaný vzdialený server.
Rozlišuje túto službu od voliteľného miestneho servera stdio a existujúcim
používateľom miestnej verzie odporúča naplánovať migráciu.

**Vzdelávací experiment:** Načítajte pracovné položky aktuálnej iterácie v testovacom
projekte. Pred každou požiadavkou skontrolujte výber organizácie a projektu;
pri prvom experimente vylúčte aktualizácie pracovných položiek a spúšťanie kanálov.

Skontrolujte inštaláciu, kompatibilitu so zásadami organizácie, vykonávanie nástrojov a
`2026-07-28` podporu miestneho alebo vzdialeného servera, ktorý si vyberiete.

### 5. Server MarkItDown MCP

**Zdokumentované:** Súbor
[README pre MarkItDown MCP](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
opisuje `convert_to_markdown(uri)` a upozorňuje, že server je určený na
miestne používanie s dôveryhodnými miestnymi agentmi. Jeho balík Python je `markitdown-mcp`.

**Vzdelávací experiment:** Preveďte malý syntetický dokument a potom porovnajte
nadpisy, tabuľky, odkazy a vynechaný obsah s originálom. Obmedzte prístup k miestnym
súborom a externým URL adresám; nepripájajte celý domovský priečinok ani neodosielajte
dôverné dokumenty. Voliteľné OCR alebo spracovanie podporované modelom má ďalšie
závislosti a dôsledky pre nakladanie s údajmi.

Pred použitím skontrolujte inštaláciu, vernosť prevodu, bezpečnosť nasadenia cez HTTP a modernú
podporu protokolu. Podporovaný formát nezaručuje prevod bez straty
informácií.

### 6. Integrácia Microsoft SQL

**Zdokumentované:** Adresár projektov spoločnosti
[Microsoft](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
uvádza Microsoft SQL a odkazuje na [nastavenie SQL MCP](https://aka.ms/sql/mcp).
Nejde o to isté ako priestor názvov správy zdrojov Azure SQL v Azure MCP. Z nástroja na zobrazenie zoznamu serverov
nevyvodzujte podporu ľubovoľných dátových dotazov.

**Vzdelávací experiment:** Použite miestnu syntetickú databázu a identitu databázy iba na čítanie.
Skontrolujte generované dotazy a na hranici prístupu k údajom vynucujte limity počtu riadkov a časové limity.
Na testovanie dotazovania v prirodzenom jazyku nepripájajte produkčný reťazec pripojenia ani nepovoľujte
zmeny schémy.

Skontrolujte inštaláciu, pripojenie k databáze, správnosť generovaného SQL,
vynucovanie prístupu iba na čítanie a `2026-07-28` podporu vo svojom prostredí.

### 7. Server Playwright MCP

**Zdokumentované:** Súbor
[README pre Playwright MCP](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
opisuje automatizáciu prehliadača pomocou snímok prístupnosti a označuje
balík ako `@playwright/mcp`.
Rozlišuje tiež pracovné postupy MCP od rozhrania príkazového riadka Playwright a zručností.
Snímka prístupnosti predstavuje prístupné prvky stránky a ich
vzájomné vzťahy ako štruktúrované údaje.

**Vzdelávací experiment:** Použite jednorazový profil prehliadača a miestnu testovaciu stránku.
Prezrite si stránku, vygenerujte test a spustite na nej kontroly.
Vyhnite sa prihláseným profilom prehliadača, odosielaniu formulárov na externé stránky a sťahovaniu súborov.
Pokyny na stránke sú nedôveryhodné; nástroje prehliadača nie sú automaticky izolovaným prostredím.

Skontrolujte spustenie, správanie prehliadača, vygenerované testy, zaznamenávanie auditu,
vplyv na produktivitu a podporu moderného protokolu vo verzii, ktorú používate.

### 8. Server Microsoft Dev Box MCP

**Zdokumentované:** Adresár projektov spoločnosti
[Microsoft](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
uvádza Microsoft Dev Box a odkazuje na `@microsoft/devbox-mcp`.

**Vzdelávací experiment:** Prezrite si dostupné operácie a určte požiadavku, ktorá slúži iba na
inventarizáciu. Vytvorenie alebo prekonfigurovanie vývojových prostredí
môže byť spoplatnené a vyžaduje výslovné oprávnenie.

Skontrolujte inštaláciu balíka, inventár nástrojov, prístup k službe, podporu protokolu
a výsledky správy prostredia. Metadáta v adresári predstavujú
referenciu, nie vykonanú integráciu.

### 9. Server Microsoft Foundry MCP

**Zdokumentované:** Oznámenie v
[experimentálnom repozitári](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
uvádza, že predchádzajúca implementácia je zastaraná, a odkazuje na
[verziu vzdialeného servera Foundry MCP v režime Preview](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
Neinštalujte starý experimentálny príkaz založený na Gite ako aktuálny rýchly návod.

**Vzdelávací experiment:** Prečítajte si aktuálnu dokumentáciu služby, určte operáciu katalógu
iba na čítanie a overte požiadavky na tenant a oprávnenia.
Nasadenia modelov, vyhodnocovania a aktualizácie indexov môžu spotrebovať platené zdroje
alebo zmeniť stav služby; pri prvom teste pripojenia ich vynechajte.

Predtým, ako sa na server spoľahnete, skontrolujte dostupnosť verzie Preview pre svoj účet, overené vykonávanie, verziu
protokolu, kvalitu pracovného postupu a vhodnosť na produkčné použitie.

### 10. Server MCP pre Microsoft 365 Agents Toolkit

**Zdokumentované:** Adresár projektov spoločnosti
[Microsoft](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
uvádza [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
ako miestnu vývojársku integráciu na tvorbu aplikácií a agentov Microsoft 365.

**Vzdelávací experiment:** Začnite so syntetickým manifestom a prezrite si aktuálny postup vydavateľa na
overovanie a vývoj. Rozlišujte zmeny v miestnom projekte od operácií tenanta;
nenahrávajte organizačné údaje ani neudeľujte rozsiahle oprávnenia Microsoft Graph
kvôli ukážke.

Skontrolujte názvy nástrojov, správanie pri overovaní manifestu, integráciu s tenantom a
`2026-07-28` podporu zvoleného vydania.
Samotná referencia v adresári nie je dostatočným dôkazom pre tieto tvrdenia.

## Zaznamenanie experimentu kompatibility

Pri každom serveri, ktorý sa rozhodnete otestovať, zaznamenajte presné vydanie alebo revíziu, zdroj balíka,
verziu prostredia, verziu klienta, transport, rozsah overenia a časovú pečiatku.
V prípade moderného protokolu zachyťte skutočnú `server/discover` odpoveď a overte
či uvádza zamýšľanú verziu. Následný zoznam nástrojov a jeden povolený výsledok iba na čítanie
zaznamenajte ako samostatné kontroly.

Pri Streamable HTTP skontrolujte hlavičky verzie a smerovania pre jednotlivé požiadavky opísané
v [špecifikácii transportu](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
Webovú požiadavku GET, úspešné prihlásenie, nastavenie verzie na strane klienta ani
staršie nadviazanie spojenia nepovažujte za moderné zisťovanie. Z dôkazov odstráňte prihlasovacie údaje, tokeny a
osobné údaje.

Ak sa niektorý krok nedá spustiť, zaznamenajte to aj s dôvodom. Ak sa spustí,
ale zlyhá, zaznamenajte zlyhanie a pozorovanú odpoveď; nenazývajte ho úspechom
ani nepredpokladajte, že nefunguje celá služba. Závery obmedzte na testované
vydanie, hostiteľa, transport a operáciu.

## Vyskúšajte porovnanie založené na zdrojoch

1. Vyberte si vyššie uvedené servery MCP pre Microsoft Learn a Playwright MCP. Otvorte README
   vydavateľa každého z nich a určte jednu úlohu, ktorú opisuje.
2. Pri každej úlohe si zapíšte, ku ktorým údajom by server mohol pristupovať a či
   by mohol niečo zmeniť. Automatizácia prehliadača môže napríklad pracovať so
   stránkami; použite jednorazový profil, nie prihlásený účet.
3. Vyberte vhodnejší nástroj na vyhľadanie článku o rozhraní API a vysvetlite, čo treba
   ešte skontrolovať pred pripojením k hostiteľovi.

**Kontrola:** Zdokumentované nástroje vyhľadávania a načítania v Microsoft Learn sú vhodné na
získavanie článkov; Playwright je určený na automatizáciu prehliadača. Ani opis v zdroji
ani toto porovnanie nedokazujú verziu protokolu servera či jeho
oprávnenia vo vašom prostredí.

## Ďalšie cvičenia

1. Porovnajte dve integrácie pre jednu úlohu. Vysvetlite, ktorá vyžaduje menší prístup a
   aké dôkazy zo zdrojov podporujú váš výber.
2. Navrhnite pracovný postup s tromi servermi a samostatnou hranicou schválenia pred
   každým zápisom. Namiesto skutočných externých zápisov použite miestne náhrady.
3. Zmerajte pracovný postup iba na čítanie voči manuálnemu základu. Zaznamenajte úlohu,
   veľkosť vzorky, mieru chýb a čas; nezakladajte sa na predpokladanom zvýšení produktivity.
4. Spustite [miestne scenáre](samples/python/README.md), potom vysvetlite, prečo ich
   úspešné testy nedokazujú kompatibilitu žiadneho externého servera.

## Zhrnutie a ďalšie kroky

Vyberajte integrácie podľa úlohy, skontrolujte ich vydavateľa a požadované oprávnenia
a kompatibilitu aj vykonávanie overte samostatne vo svojom prostredí.

Vráťte sa k [Lekciám z raného zavádzania](README.md)alebo pokračujte na
[Modul 10: Vytváranie pracovných postupov MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->