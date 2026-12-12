# Pokročilá MCP bezpečnosť s Azure Content Safety

Táto lekcia sa zameriava na [špecifikáciu MCP z 28. 7. 2026][mcp-spec].
Uplatnite aktuálne [požiadavky na autorizáciu](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
a [osvedčené bezpečnostné postupy](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
pred pridaním kontroly obsahu. Filtrovanie obsahu je jednou vrstvou obrany,
nie je dôkazom, že operácia je autorizovaná alebo že výstup nástroja je bezpečný.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Úroveň:** Koncept pre začiatočníkov až stredne pokročilých. **Odhadovaný čas:** 20 minút,
bez času na nastavenie.

**Predpoklady:** Dokončite [lekciu o zabezpečení](./README.md) najprv. Jeden
**pokus o jailbreak** sa snaží prinútiť systém AI, aby ignoroval svoje ochranné opatrenia.
Kontrola obsahu preveruje text z hľadiska rizík; nerozhoduje o tom, či volajúci
má oprávnenie. Tento koncept nevyžaduje konto Azure ani nasadenie.

## Ciele vzdelávania

Po prečítaní tohto konceptu budete schopní:

- Opíšte, ako môže kontrola obsahu pomôcť identifikovať rizikový text.
- Vysvetlite, prečo úspešný výsledok kontroly nenahrádza autorizáciu.

Pre JWT a MRTR si pozrite [pokročilé pojmy](./README.md#terms-for-the-advanced-references).

> **Riziko OWASP MCP riešené**: [MCP06 - Zneužitie toku zámeru](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure Content Safety poskytuje niekoľko silných nástrojov, ktoré môžu zvýšiť bezpečnosť vašich implementácií MCP. Pre praktické skúsenosti s implementáciou pozrite si [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: I/O Security.

## Ochranné štíty pre výzvy (Prompt Shields)

Microsoftove AI Prompt Shields pomáhajú odhaľovať priame a nepriame pokusy o prompt injection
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
a HTTP `MCP-Protocol-Version`, `Mcp-Method`, a príslušné `Mcp-Name`
hlavičky pred odoslaním. Neexistuje nadviazanie spojenia MCP ani relácia protokolu.
Použite `server/discover`, explicitné argumenty nástrojov a stavové
ukazovatele viazané na subjekt, ako je opísané v [kontrolnom zozname modulu](./README.md#secure-the-current-request-model).

S načítanými dokumentmi a výstupom nástrojov zaobchádzajte ako s nedôveryhodnými údajmi, aj keď ich
klasifikátor akceptuje. Obmedzte oprávnenia nástrojov, izolujte prístup k súborovému systému,
a pri citlivých akciách vyžadujte schválenie. Detektor môže prehliadnuť injekciu;
nikdy nesmie udeľovať nové oprávnenia ani nahradiť validáciu JWT/rozsahu.
Pri opakovaniach MRTR je potrebné obnoviť autorizáciu a vykonať kontroly obsahu.

## Overte si svoje porozumenie

Oprávnený volajúci žiada o zhrnutie získaného dokumentu. Obsahová
kontrolná služba dokument neoznačí, ale obsahuje pokyn
na odoslanie ďalších súborov inam. Mal by ich asistent odoslať?

**Odpoveď:** Nie. Detektor môže útok prehliadnuť a čistý výsledok neznamená
oprávnenie odosielať súbory. S dokumentom zaobchádzajte ako s nedôveryhodným a samostatne
autorizujte navrhovanú akciu a v prípade potreby požiadajte o jej schválenie.

## Zdroje pre Azure Content Safety

Ak chcete získať viac informácií o implementácii Azure Content Safety s vašimi MCP servermi, konzultujte tieto oficiálne zdroje:

1. [Dokumentácia k Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Oficiálna dokumentácia k Azure Content Safety.
2. [Dokumentácia k Prompt Shield](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Zistite, ako predchádzať útokom typu prompt injection.
3. [Referenčná príručka k rozhraniu API služby Content Safety](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - Podrobná referenčná príručka k rozhraniu API na implementáciu služby Content Safety.
4. [Rýchly úvod: Azure Content Safety s jazykom C#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - Stručný návod na implementáciu v jazyku C#.
5. [Knižnice klienta služby Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - Knižnice klienta pre rôzne programovacie jazyky.
6. [Detekcia pokusov o jailbreak](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Konkrétne pokyny na detekciu pokusov o jailbreak a predchádzanie im.
7. [Osvedčené postupy zabezpečenia Azure AI](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - Viacvrstvová ochrana vrátane filtrovania obsahu a funkcie Prompt Shields.

Pre podrobnejšiu implementáciu si pozrite náš [sprievodca implementáciou Azure Content Safety](./azure-content-safety-implementation.md).

## Zhrnutie

Kontrola obsahu pomáha identifikovať rizikový text, ale nemení nedôveryhodný obsah
na oprávnený pokyn.

## Čo ďalej

- Predchádzajúca téma: [Lekcia o zabezpečení](./README.md)
- Voliteľná ďalšia téma: [Vzor implementácie Azure Content Safety](./azure-content-safety-implementation.md)
- Späť na: [Prehľad modulu zabezpečenia](./README.md)
- Pokračovať v hlavnej ceste: [Jednoduché overovanie](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->