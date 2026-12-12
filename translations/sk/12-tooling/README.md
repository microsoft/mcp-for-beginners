# Nástroje MCP

Táto lekcia sa zameriava na [Špecifikácia MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Tvoja záverečná fáza: Choď ešte ďalej

**Predchádzajúce:** [Laboratóriá databázy MCP a RAG](../11-MCPServerHandsOnLabs/README.md)

**Úroveň:** Stredne pokročilá. **Čas:** 20–40 minút na preskúmanie tohto prehľadu a
jeho zdrojov, bez započítania inštalácie, sťahovania a zriaďovania cloudových služieb.

Túto voliteľnú záverečnú fázu použite po cvičeniach s databázou a RAG na prepojenie MCP
serverov s hostiteľskou aplikáciou, teda
programom, ktorý sprístupňuje nástroje servera agentovi AI. Nepotrebujete
nasadenie v Azure ani spustenú databázu na tieto cvičenia.

Pojmy klienti, servery, nástroje a bezpečné používanie nástrojov by ste už mali poznať z
[základných konceptov](../01-CoreConcepts/README.md) a
[bezpečnosti](../02-Security/README.md). Ak vám niektorý z týchto pojmov nie je známy,
najprv si preštudujte tieto moduly.

## Vyberte si ďalší krok

1. Riaďte sa návodom [Používanie serverov MCP v aplikácii GitHub Copilot](./01-copilot-app/README.md)
   a pripojte verejný server dokumentácie a lokálnu kalkulačku a potom preskúmajte
   skutočný výsledok nástroja. Návod trvá 45 až 90 minút bez započítania prípravy.
2. Jedno
   úspešné volanie nástroja samo osebe nedokazuje, ktorá verzia protokolu bola použitá.
3. Na preskúmanie servera relevantného pre vašu prácu použite zdroje uvedené nižšie. Pred pripojením si preštudujte
   jeho vydavateľa, povolenia a bezpečnostné pokyny.

## Overte si, či ste porozumeli

Pred pokračovaním vysvetlite rozdiel medzi odpoveďou AI a nástrojovým
výsledkom. Odpoveď môže byť vygenerovaná bez volania servera; výsledok nástroja
zobrazuje volanie servera a údaje, ktoré vrátil.

## Oficiálne zdroje MCP

- 📘 [Dokumentácia MCP](https://modelcontextprotocol.io/) –
  Podrobné návody a používateľské príručky
- 📜 [Špecifikácia MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
  Architektúra protokolu a technické referencie
- 🧑‍💻 [Organizácia MCP na GitHube](https://github.com/modelcontextprotocol) –
  Open source SDK, nástroje a ukážky kódu
- 🌐 [Komunita MCP](https://modelcontextprotocol.io/community/communication) –
  Zapojte sa do diskusií a prispejte do komunity
- 🔒 [Bezpečnostná príručka MCP pre Azure](https://microsoft.github.io/mcp-azure-security-guide/mcp/)
  Osvedčené bezpečnostné postupy a opatrenia na zmiernenie rizík

## Komunita a podpora

### Získajte pomoc

- **Azure AI Discord**: [Pridajte sa a získajte odbornú podporu](https://discord.com/invite/ByRwuEEgH4)
- **Komunita MCP**: [Pridajte sa k širším diskusiám o MCP](https://modelcontextprotocol.io/community/communication)

## Dokončite cestu

Po prehliadke si vyberte úlohu, ktorú chcete vylepšiť pomocou MCP, a identifikujte
minimálne nástroje a údaje, ktoré potrebuje, a pred pripojením
servera. Vráťte sa na [domovskú stránku kurikula](../README.md) a znova si prejdite tému alebo
sa podeľte o to, čo ste sa naučili, s komunitou uvedenou vyššie.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->