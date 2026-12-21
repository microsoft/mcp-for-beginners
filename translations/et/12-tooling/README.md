# MCP tööriistad

See õppetund keskendub [MCP spetsifikatsioonile 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Viimane etapp: jätka avastamist

**Eelmine:** [MCP andmebaasi- ja RAG-laborid](../11-MCPServerHandsOnLabs/README.md)

**Tase:** Kesktase. **Aeg:** 20–40 minutit selle ülevaate ja
selle ressursside uurimiseks, välja arvatud paigaldamine, allalaadimised ja pilvetaristu seadistamine.

Kasuta seda valikulist viimast etappi pärast andmebaasi- ja RAG-laboreid, et ühendada MCP
serverid hostrakendusega: see on
programm, mis teeb serveri tööriistad AI-agendile kättesaadavaks. Siinsete harjutuste jaoks pole vaja
Azure'i juurutust ega töötavat andmebaasi.

Sa peaksid juba tundma kliente, servereid, tööriistu ja tööriistade turvalist kasutamist
[põhimõistetest](../01-CoreConcepts/README.md) ja
[turvalisusest](../02-Security/README.md). Kui mõni neist mõistetest on sulle võõras,
vaata need moodulid enne üle.

## Vali järgmine samm

1. Järgi juhendit [MCP-serverite kasutamine GitHub Copiloti rakenduses](./01-copilot-app/README.md)
   avaliku dokumentatsiooniserveri ja kohaliku kalkulaatori ühendamiseks ning seejärel uuri
   tegelikku tööriista tulemust. Läbikäik võtab 45–90 minutit, seadistamist arvestamata.
2. Võrdle hosti ja serveri käitumist kehtiva spetsifikatsiooniga. Üks
   edukas tööriistakutse ei tõesta üksi, millist protokolliversiooni kasutati.
3. Kasuta allolevaid ressursse, et uurida sinu tööga seotud serverit. Vaata üle
   selle väljaandja, õigused ja turvajuhised enne ühenduse loomist.

## Kontrolli oma arusaamist

Enne jätkamist selgita tehisintellekti vastuse ja tööriista
tulemuse erinevust. Vastus võib olla loodud serverit kutsumata; tööriista tulemus
näitab serveri poole pöördumist ja selle tagastatud andmeid.

## Ametlikud MCP ressursid

- 📘 [MCP dokumentatsioon](https://modelcontextprotocol.io/) –
  Üksikasjalikud õpetused ja kasutusjuhendid
- 📜 [MCP spetsifikatsioon (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
  Protokolli arhitektuur ja tehnilised viited
- 🧑‍💻 [MCP GitHubi organisatsioon](https://github.com/modelcontextprotocol) –
  Avatud lähtekoodiga SDK-d, tööriistad ja koodinäited
- 🌐 [MCP kogukond](https://modelcontextprotocol.io/community/communication) –
  Osale aruteludes ja panusta kogukonna tegevusse
- 🔒 [MCP Azure'i turvajuhend](https://microsoft.github.io/mcp-azure-security-guide/mcp/)
  Turvalisuse head tavad ja riskide maandamine

## Kogukond ja tugi

### Küsi abi

- **Azure AI Discord**: [Liitu ekspertide toe saamiseks](https://discord.com/invite/ByRwuEEgH4)
- **MCP kogukond**: [Liitu laiemate MCP-aruteludega](https://modelcontextprotocol.io/community/communication)

## Lõpeta teekond

Pärast läbikäiku vali ülesanne, mida soovid MCP abil paremaks muuta, ja tee kindlaks, milliseid
minimaalseid tööriistu ja andmeid see vajab. Vaata nende õigused üle enne ühenduse loomist
serveriga. Naase [õppekava avalehele](../README.md) teema uuesti üle vaatamiseks või
õpitu jagamiseks ülaltoodud kogukonnaga.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->