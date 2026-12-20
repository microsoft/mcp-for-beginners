# Pokročilá MCP bezpečnosť s Azure Content Safety

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28][mcp-spec].
Uplatňujte aktuálne [požiadavky na autorizáciu](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
a [najlepšie bezpečnostné postupy](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
pred pridaním kontroly obsahu. Filtrovanie obsahu je jednou vrstvou obrany,
nie je dôkazom toho, že operácia je autorizovaná alebo že výstup nástroja je bezpečný.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Úroveň:** Koncept pre začiatočníkov až mierne pokročilých. **Odhadovaný čas:** 20 minút,
bez započítania prípravy.

**Predpoklady:** Dokončite [lekciu o zabezpečení](./README.md) najprv. Pokus o
**jailbreak** sa snaží prinútiť systém umelej inteligencie ignorovať jeho ochranné opatrenia.
Kontrola obsahu preveruje text z hľadiska rizík; nerozhoduje o tom, či volajúci
má oprávnenie. Tento koncept nevyžaduje konto Azure ani nasadenie.

## Ciele vzdelávania

Po prečítaní tohto konceptu budete vedieť:

- Opíšte, ako môže kontrola obsahu pomôcť identifikovať rizikový text.
- Vysvetlite, prečo úspešný výsledok kontroly nenahrádza autorizáciu.

Informácie o JWT a MRTR nájdete v časti [pokročilé pojmy](./README.md#terms-for-the-advanced-references).

> **Riziko OWASP MCP riešené**: [MCP06 - Zneužitie toku zámeru](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure Content Safety poskytuje niekoľko silných nástrojov, ktoré môžu zvýšiť bezpečnosť vašich implementácií MCP. Pre praktické skúsenosti s implementáciou pozrite si [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: I/O Security.

## Ochranné štíty pre výzvy (Prompt Shields)

Ochranné mechanizmy AI od Microsoftu pomáhajú odhaľovať priame a nepriame pokusy o vloženie škodlivých pokynov
prostredníctvom:

1. **Pokročilá detekcia**: Používa strojové učenie na identifikáciu škodlivých pokynov vložených v obsahu.
2. **Zvýraznenie (Spotlighting)**: Transformuje vstupný text, aby AI systémy dokázali rozlíšiť platné pokyny od vonkajších vstupov.
3. **Ohraničenie a označovanie dát (Delimiters and Datamarking)**: Označuje hranice medzi dôveryhodnými a nedôveryhodnými dátami.
4. **Integrácia Content Safety**: Spolupracuje s Azure AI Content Safety na detekciu pokusov o jailbreak a škodlivého obsahu.
5. **Neustále aktualizácie**: Microsoft pravidelne aktualizuje ochranné mechanizmy proti objavujúcim sa hrozbám.

## Implementácia Azure Content Safety s MCP

Aplikácia môže kombinovať viacero ovládacích prvkov:
- Skenovanie vstupov pred spracovaním
- Overovanie výstupov pred ich vrátením
- Používanie blokovacích zoznamov pre známe škodlivé vzory
- Využitie priebežne aktualizovaných modelov content safety od Azure

## Zachovajte hranice požiadaviek a dôvery

Autorizujte každú požiadavku samostatne. Overte povinné `_meta` polia
a HTTP `MCP-Protocol-Version`, `Mcp-Method`, ako aj príslušné `Mcp-Name`
hlavičky pred odoslaním. Neexistuje nadviazanie spojenia MCP ani relácia protokolu.
Použite `server/discover`, explicitné argumenty nástrojov a referencie na stav viazané na bezpečnostný subjekt
opísané v [kontrolnom zozname modulu](./README.md#secure-the-current-request-model).

S načítanými dokumentmi a výstupom nástrojov zaobchádzajte ako s nedôveryhodnými údajmi aj po tom, čo
ich klasifikátor prijme. Obmedzte oprávnenia nástrojov, izolujte prístup k súborovému systému,
a vyžadujte schválenie citlivých akcií. Detektor môže prehliadnuť injekciu;
nikdy nesmie udeľovať nové oprávnenia ani nahrádzať JWT/validáciu rozsahu.
Opakovania MRTR vyžadujú obnovenú autorizáciu a kontroly obsahu.

## Overte si svoje porozumenie

Autorizovaný volajúci žiada o zhrnutie získaného dokumentu. Obsahová
kontrolná služba dokument neoznačí, ale obsahuje pokyn
na odoslanie iných súborov niekam inam. Mal by ich asistent odoslať?

**Odpoveď:** Nie. Detektor môže útok prehliadnuť a výsledok bez detekcie neudeľuje
oprávnenie odosielať súbory. Považujte dokument za nedôveryhodný a samostatne
autorizujte a v prípade potreby požiadajte o schválenie navrhovanej akcie.

## Zdroje pre Azure Content Safety

Ak chcete získať viac informácií o implementácii Azure Content Safety s vašimi MCP servermi, konzultujte tieto oficiálne zdroje:

1. [Dokumentácia služby Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Oficiálna dokumentácia k službe Azure Content Safety.
2. [Dokumentácia funkcie Prompt Shield](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Zistite, ako predchádzať útokom typu prompt injection.
3. [Referenčná príručka rozhrania API služby Content Safety](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - Podrobná referencia rozhrania API na implementáciu služby Content Safety.
4. [Rýchly úvod: Azure Content Safety s jazykom C#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - Stručný sprievodca implementáciou v jazyku C#.
5. [Klientske knižnice služby Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - Klientske knižnice pre rôzne programovacie jazyky.
6. [Zisťovanie pokusov o jailbreak](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Konkrétne pokyny na zisťovanie pokusov o jailbreak a na predchádzanie im.
7. [Osvedčené postupy zabezpečenia Azure AI](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - Pokyny k viacvrstvovej ochrane vrátane filtrovania obsahu a funkcie Prompt Shields.

Pre podrobnejšiu implementáciu si pozrite náš [sprievodca implementáciou Azure Content Safety](./azure-content-safety-implementation.md).

## Zhrnutie

Kontrola obsahu pomáha identifikovať rizikový text, ale nemení nedôveryhodný obsah
na autorizovaný pokyn.

## Čo ďalej

- Predchádzajúce: [Lekcia o zabezpečení](./README.md)
- Voliteľné pokračovanie: [Vzor implementácie Azure Content Safety](./azure-content-safety-implementation.md)
- Späť na: [Prehľad modulu zabezpečenia](./README.md)
- Pokračujte v hlavnej ceste: [Jednoduché overenie totožnosti](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->