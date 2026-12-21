# Kam sa presunula lekcia 3.14: opýtajte sa používateľa alebo modelu

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Samostatné príklady abstraktu blogového príspevku a opisu produktu boli
odstránené. Sampling je zastaraný podľa SEP-2577, a to aj vtedy, keď jeho obsah putuje
cez požiadavku s viacerými spiatočnými cestami (MRTR). Nové implementácie by mali používať
priame rozhrania API poskytovateľov modelov. Pozrite si register [zastaraných funkcií](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
a [záznam zmien revízií](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Čo to nahradilo

Vyberte riadok, ktorý zodpovedá tomu, čo chcete dosiahnuť:

| Chcete… | Prejdite na | Prečo |
| --- | --- | --- |
| **Opýtať sa používateľa** na chýbajúcu, necitlivú hodnotu | [3.18 Požiadavky s viacerými spiatočnými cestami](../18-multi-round-trip/README.md) | Server vráti `input_required` výsledok s požiadavkou na elicitation a klient zopakuje požiadavku s odpoveďou používateľa. Príklady v jazykoch Python, TypeScript a C# sú spustiteľné. |
| **Požiadať model** o vygenerovanie textu zo servera | [5.6 Priame volanie modelu](../../05-AdvancedTopics/mcp-sampling/README.md) | Server spravuje konfiguráciu poskytovateľa, limity nákladov a prihlasovacie údaje. Tým sa nahrádza aj odstránené priame porovnanie LLM. |
| **Požiadať model** z klienta alebo hostiteľa | [3.3 Klienti LLM](../03-llm-client/README.md) | Klient spravuje prihlasovacie údaje poskytovateľa, výber modelu a schvaľovanie nástrojov. Príklady zahŕňajú Python, TypeScript, C#, Java a Rust. |
| **Poskytnúť serveru kontext**, napríklad ktorý dokument použiť | [3.17 Bezstavové jadro](../17-stateless-core/README.md) a [5.4 Explicitný kontext](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Namiesto schopnosti Roots používajte argumenty zo zoznamu povolených hodnôt, URI zdrojov a identifikátory naviazané na volajúceho. |

Stav pokračovania ponechajte nepriehľadný a odošlite ho späť bez zmien. Integrita stavu a
uplynutie platnosti nenahrádzajú autorizáciu volajúceho ani nezabraňujú duplicitným zápisom:
autorizujte každé opakovanie požiadavky a pri mutáciách používajte trvalú idempotenciu naviazanú na volajúceho.
Spoločné [kontroly v Pythone](../tests/python/README.md#protocol-and-security-checks)
zachovávajú pokrytie manipulácie, uplynutia platnosti, naviazania požiadavky na/volajúceho a opakovaného prehratia, pričom používajú testovaciu zostavu zameranú výhradne na
elicitation.

Táto cesta zostáva zachovaná ako poznámka o náhrade pre existujúce záložky. Žiadne zadanie Sampling ani
spustiteľný príklad Sampling tu už nezostáva.

## Čo ďalej

Pokračujte na [MCP Apps](../15-mcp-apps/README.md) alebo sa vráťte na
[vzdelávaciu cestu](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->