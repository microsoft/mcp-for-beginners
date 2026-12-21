# Täiustatud MCP-turvalisus Azure Content Safety abil

See õppetund käsitleb [MCP specification 2026-07-28][mcp-spec].
Rakenda kehtivaid [autoriseerimisnõudeid](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ja [turvalisuse parimaid tavasid](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
enne sisu kontrollimise lisamist. Sisu filtreerimine on üks kaitsekiht,
mitte tõend, et toiming on autoriseeritud või tööriista väljund ohutu.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Tase:** Algajast kesktasemeni suunatud mõiste. **Eeldatav aeg:** 20 minutit,
seadistamisele kuluvat aega arvestamata.

**Eeldused:** Läbi [turvalisuse õppetund](./README.md) esmalt. Üks
**jailbreak-katse** püüab panna tehisintellektisüsteemi oma kaitsemeetmeid eirama.
Sisu kontrollimine tuvastab tekstis riske; see ei otsusta, kas helistajal
on õigused. Selle mõiste õppimiseks pole vaja Azure'i kontot ega juurutust.

## Õpieesmärgid

Pärast selle mõiste lugemist oskad:

- Kirjeldada, kuidas sisu kontrollimine aitab riskantset teksti tuvastada.
- Selgitada, miks edukas kontrollitulemus ei asenda autoriseerimist.

JWT ja MRTR kohta vaata [täpsemaid termineid](./README.md#terms-for-the-advanced-references).

> **OWASP-i MCP-risk, mida käsitletakse**: [MCP06 – Intent Flow Subversion](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure Content Safety pakub mitut võimsat tööriista, mis võivad MCP-rakenduste turvalisust parandada. Praktilise rakenduskogemuse saamiseks vaata [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: I/O Security.

## Prompt Shields

Microsofti AI Prompt Shields aitavad tuvastada otseseid ja kaudseid prompt-injection'i
katseid järgmiste meetodite abil:

1. **Täiustatud tuvastus**: Kasutab masinõpet sisusse põimitud pahatahtlike juhiste tuvastamiseks.
2. **Esiletõstmine**: Teisendab sisendteksti, et aidata tehisintellektisüsteemidel eristada kehtivaid juhiseid välistest sisenditest.
3. **Piiritlejad ja andmemärgistus**: Märgib usaldusväärsete ja ebausaldusväärsete andmete vahelised piirid.
4. **Content Safety integreerimine**: Töötab koos Azure AI Content Safetyga, et tuvastada jailbreak-katseid ja kahjulikku sisu.
5. **Pidevad uuendused**: Microsoft uuendab regulaarselt kaitsemehhanisme uute ohtudega võitlemiseks.

## Azure Content Safety rakendamine MCP-ga

Rakendus saab kombineerida mitut kontrolli:
- Sisendite skannimine enne töötlemist
- Väljundite valideerimine enne tagastamist
- Tuntud kahjulike mustrite blokeerimisloendite kasutamine
- Azure'i pidevalt uuendatavate sisuturvalisuse mudelite rakendamine

## Säilita päringu- ja usalduspiirid

Autoriseeri iga päring eraldi. Valideeri nõutavad `_meta` väljad
ja HTTP `MCP-Protocol-Version`, `Mcp-Method`, samuti asjakohased `Mcp-Name`
päised enne suunamist. MCP käepigistust ega protokolliseanssi pole.
Kasuta `server/discover`, selgesõnalisi tööriistaargumente ja põhisubjektiga seotud oleku
käepidemeid, nagu kirjeldatud [mooduli kontrollnimekirjas](./README.md#secure-the-current-request-model).

Käsitle hangitud dokumente ja tööriista väljundit ebausaldusväärsete andmetena ka siis, kui
klassifikaator need heaks kiidab. Piira tööriistade õigusi, piira failisüsteemi juurdepääsu
ning nõua tundlike toimingute jaoks kinnitust. Tuvasti võib süsti mitte märgata;
see ei tohi kunagi anda uusi õigusi ega asendada JWT/ulatuse valideerimist.
MRTR-i korduskatsed vajavad uut autoriseerimist ja sisukontrolle.

## Kontrolli arusaamist

Volitatud helistaja palub hangitud dokumendist kokkuvõtet. Sisu
kontrollimise teenus ei tuvasta dokumendis probleeme, kuid see sisaldab juhist
saata muud failid mujale. Kas assistent peaks need saatma?

**Vastus:** Ei. Tuvasti võib rünnaku maha magada ning edukas kontrollitulemus ei
anna luba faile saata. Käsitle dokumenti ebausaldusväärsena ning autoriseeri
kavandatud toiming eraldi ja vajaduse korral küsi selleks kinnitust.

## Azure Content Safety ressursid

MCP-serveritega Azure Content Safety rakendamise kohta lisateabe saamiseks vaata järgmisi ametlikke ressursse:

1. [Azure AI Content Safety dokumentatsioon](https://learn.microsoft.com/azure/ai-services/content-safety/) - Azure Content Safety ametlik dokumentatsioon.
2. [Prompt Shieldsi dokumentatsioon](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Vaata, kuidas prompt-injection'i rünnakuid ennetada.
3. [Content Safety API viitedokumentatsioon](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - Üksikasjalik API viitedokumentatsioon Content Safety rakendamiseks.
4. [Kiirjuhend: Azure Content Safety koos C#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - Kiire rakendusjuhend, mis kasutab C#.
5. [Content Safety klienditeegid](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - Klienditeegid eri programmeerimiskeeltele.
6. [Jailbreak-katsete tuvastamine](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Konkreetsed juhised jailbreak-katsete tuvastamiseks ja ennetamiseks.
7. [Azure AI turvalisuse parimad tavad](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - Süvitsi kaitsmise juhised, sh sisu filtreerimine ja Prompt Shields.

Põhjalikuma rakenduse kohta vaata meie [Azure Content Safety rakendamisjuhendit](./azure-content-safety-implementation.md).

## Kokkuvõte

Sisu kontrollimine aitab tuvastada riskantset teksti, kuid ei muuda ebausaldusväärset sisu
autoriseeritud juhiseks.

## Mis järgmiseks

- Eelmine: [Turvalisuse õppetund](./README.md)
- Valikuline järgmine: [Azure Content Safety rakendusmuster](./azure-content-safety-implementation.md)
- Tagasi: [Turvalisuse mooduli ülevaade](./README.md)
- Jätka põhiteekonda: [Lihtne autentimine](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->