# Nástroje MCP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Vaša posledná fáza: Zájdite ešte ďalej

**Predchádzajúce:** [Laboratóriá databáz MCP a RAG](../11-MCPServerHandsOnLabs/README.md)

**Úroveň:** Stredne pokročilá. **Čas:** 20–40 minút na preskúmanie tohto prehľadu a
jeho zdrojov, bez inštalácie, sťahovania a zriaďovania cloudových služieb.

Túto voliteľnú záverečnú fázu použite po laboratórnych cvičeniach s databázou a RAG na prepojenie serverov MCP
s hostiteľskou aplikáciou:
programom, ktorý sprístupňuje nástroje serverov agentovi AI. Na tieto cvičenia nepotrebujete žiadne
nasadenie v Azure ani spustenú databázu.

Klientov, serverov, nástrojov a bezpečného používania nástrojov by ste už mali poznať z
[základných konceptov](../01-CoreConcepts/README.md) a
[bezpečnosti](../02-Security/README.md). Ak vám niektorý z týchto pojmov nie je známy,
najprv si preštudujte tieto moduly.

## Vyberte si ďalší krok

1. Postupujte podľa [Používanie serverov MCP v aplikácii GitHub Copilot](./01-copilot-app/README.md)
   a pripojte verejný server dokumentácie a lokálnu kalkulačku. Potom si prezrite
   skutočný výsledok nástroja. Návod trvá 45 až 90 minút, bez započítania prípravy.
2. Porovnajte správanie hostiteľa a servera s aktuálnou špecifikáciou. Samotné
   úspešné volanie nástroja nedokazuje, ktorú revíziu protokolu ste použili.
3. Pomocou nižšie uvedených zdrojov preskúmajte server relevantný pre vašu prácu. Skontrolujte
   jeho vydavateľa, povolenia a bezpečnostné pokyny ešte pred pripojením.

## Overte si svoje porozumenie

Pred pokračovaním vysvetlite rozdiel medzi odpoveďou AI a nástrojovým
výsledkom. Odpoveď môže byť vygenerovaná bez zavolania servera; výsledok nástroja
zobrazuje vyvolanie servera a vrátené údaje.

## Oficiálne zdroje MCP

- 📘 [Dokumentácia MCP](https://modelcontextprotocol.io/) –
  Podrobné návody a používateľské príručky
- 📜 [Špecifikácia MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
  Architektúra protokolu a technické referencie
- 🧑‍💻 [Organizácia MCP na GitHube](https://github.com/modelcontextprotocol) –
  Open-source SDK, nástroje a ukážky kódu
- 🌐 [Komunita MCP](https://modelcontextprotocol.io/community/communication) –
  Zapojte sa do diskusií a prispievajte do komunity
- 🔒 [Bezpečnostná príručka MCP pre Azure](https://microsoft.github.io/mcp-azure-security-guide/mcp/)
  Osvedčené bezpečnostné postupy a opatrenia na zmiernenie rizík

## Komunita a podpora

### Získajte pomoc

- **Azure AI Discord**: [Pridajte sa a získajte odbornú podporu](https://discord.com/invite/ByRwuEEgH4)
- **Komunita MCP**: [Zapojte sa do širších diskusií o MCP](https://modelcontextprotocol.io/community/communication)

## Dokončite cestu

Po prehliadke si vyberte úlohu, ktorú chcete vylepšiť pomocou MCP, a určte
minimálne nástroje a údaje, ktoré potrebuje, a pred pripojením
servera. Vráťte sa na [domovskú stránku kurikula](../README.md) aby ste si znova prešli tému alebo
sa podelili o to, čo ste sa naučili, s komunitou uvedenou vyššie.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->