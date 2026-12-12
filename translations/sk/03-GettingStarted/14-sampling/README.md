# Kam sa presunula lekcia 3.14: opýtajte sa používateľa alebo modelu

Táto lekcia sa zameriava na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Samostatné príklady abstraktu blogového príspevku a opisu produktu boli
odstránené. Sampling je zastarané podľa SEP-2577, aj keď sa jeho payload prenáša
prostredníctvom požiadavky s viacerými spiatočnými cestami (MRTR). Nové implementácie by mali používať
priame API poskytovateľov modelov. Pozrite si [register zastaraných funkcií](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
a [changelog revízií](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Čo to nahradilo

Vyberte riadok, ktorý zodpovedá tomu, čo chcete dosiahnuť:

| Chcete… | Prejsť na | Prečo |
| --- | --- | --- |
| **Opýtať sa používateľa** na chýbajúcu, necitlivú hodnotu | [3.18 požiadavky s viacerými spiatočnými cestami](../18-multi-round-trip/README.md) | Server vráti `input_required` výsledok s požiadavkou na elicitation a klient zopakuje požiadavku s odpoveďou používateľa. Príklady v jazykoch Python, TypeScript a C# príklady sú spustiteľné. |
| **Opýtať sa modelu** aby váš server vygeneroval text | [5.6 Priame volanie modelu](../../05-AdvancedTopics/mcp-sampling/README.md) | Server spravuje konfiguráciu poskytovateľa, limity nákladov a poverenia. Tým sa nahrádza aj odstránené priame porovnanie LLM. |
| **Opýtať sa modelu** z vášho klienta alebo hostiteľa | [3.3 Klienti LLM](../03-llm-client/README.md) | Klient spravuje poverenia poskytovateľa, výber modelu a schvaľovanie nástrojov. Príklady zahŕňajú Python, TypeScript a C#, Java a Rust. |
| **Poskytnúť serveru kontext**, napríklad ktorý dokument použiť | [3.17 bezstavové jadro](../17-stateless-core/README.md) a [5.4 explicitný kontext](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Namiesto funkcie Roots použite argumenty zo zoznamu povolených, identifikátory URI zdrojov a deskriptory viazané na volajúceho. |

Stav pokračovania ponechajte nepriehľadný a vráťte ho bez zmien. Integrita stavu a
uplynutie jeho platnosti nenahrádzajú autorizáciu volajúceho ani nezabraňujú duplicitným zápisom:
autorizujte každý opakovaný pokus a pri mutáciách používajte trvalú idempotenciu viazanú na volajúceho.
Tieto [spoločné kontroly v jazyku Python](../tests/python/README.md#protocol-and-security-checks)
zahŕňajú ochranu pred manipuláciou, uplynutím platnosti a väzbou požiadavky/na volajúceho, ako aj pokrytie opakovaného prehratia, a to pomocou
testovacej zostavy určenej iba na elicitation.

Táto cesta zostáva ako poznámka o náhrade pre existujúce záložky. Žiadne priradenie Sampling
ani spustiteľný príklad Sampling tu nezostáva.

## Čo ďalej

Pokračujte na [MCP Apps](../15-mcp-apps/README.md) alebo sa vráťte na
[vzdelávaciu cestu.](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->