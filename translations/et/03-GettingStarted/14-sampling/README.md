# Kuhu õppetund 3.14 kolis: küsi kasutajalt või mudelilt

See õppetund keskendub [MCP spetsifikatsioonile 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Eraldiseisvad blogikokkuvõtte ja tootekirjelduse näited on
eemaldatud. Sampling on SEP-2577 alusel aegunud isegi siis, kui selle sisu liigub
läbi mitme edasi-tagasi vooruga päringu (MRTR). Uued teostused peaksid kasutama
otse mudelipakkuja API-sid. Vaata [aegunud funktsioonide registrit](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
ja [versioonimuudatuste logi](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Mis selle asemele tuli

Vali rida, mis vastab sellele, mida soovid teha:

| Soovid… | Mine jaotisse | Miks |
| --- | --- | --- |
| **Küsi kasutajalt** puuduva mittetundliku väärtuse kohta | [3.18 mitme vooruvahetusega päringud](../18-multi-round-trip/README.md) | Server tagastab `input_required` tulemuse koos elicitation-päringuga ning klient proovib uuesti kasutaja vastusega. Pythoni, TypeScripti ja C# näited on käivitatavad. |
| **Palu mudelil** sinu serveris teksti genereerida | [5.6 Kutsu mudel otse](../../05-AdvancedTopics/mcp-sampling/README.md) | Server haldab teenusepakkuja konfiguratsiooni, kulupiiranguid ja mandaate. See asendab ka eemaldatud otsese LLM-i võrdluse. |
| **Küsi mudelilt** oma kliendi või hosti kaudu | [3.3 LLM-kliendid](../03-llm-client/README.md) | Klient haldab teenusepakkuja mandaate, mudeli valikut ja tööriistade heakskiitu. Näited hõlmavad Pythoni, TypeScripti ja C#, Java ja Rusti. |
| **Anna serverile kontekst**, näiteks selle kohta, millist dokumenti kasutada | [3.17 olekuvaba tuum](../17-stateless-core/README.md) ja [5.4 selgesõnaline kontekst](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Kasuta lubatud loendisse kantud argumente, ressursi-URI-sid ja kutsujaga seotud käepidemeid Roots-võimekuse asemel. |

Hoia jätkuolek läbipaistmatuna ja kajasta see muutmata kujul. Olekuterviklus ja
aegumine ei asenda kutsuja autoriseerimist ega takista topeltkirjutusi:
autoriseeri iga korduskatse ning kasuta muudatuste jaoks püsivat, kutsujaga seotud idempotentsust.
Ühised [Pythoni kontrollid](../tests/python/README.md#protocol-and-security-checks)
kontrollivad võltsimist, aegumist ja päringu/kutsujaga sidumist ning taasesitust, kasutades
ainult elicitation'i jaoks mõeldud testseadistust.

See tee jääb alles asendusmärkusena olemasolevate järjehoidjate jaoks. Siin ei ole enam Samplingu
ülesannet ega käivitatavat Samplingu näidet.

## Mis järgmiseks

Jätka [MCP Apps](../15-mcp-apps/README.md) või naase
[õpperajale](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->