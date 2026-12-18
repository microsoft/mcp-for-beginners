# Mga tool para sa MCP

Nakatuon ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Ang huling yugto mo: Humakbang pa nang higit

**Nakaraan:** [Mga lab para sa MCP database at RAG](../11-MCPServerHandsOnLabs/README.md)

**Antas:** Panggitna. **Oras:** 20–40 minuto para tuklasin ang pangkalahatang-ideyang ito at
ang mga mapagkukunan nito, hindi kasama ang pag-install, pag-download, at paglalaan ng mga resource sa cloud.

Gamitin ang opsyonal na huling yugtong ito pagkatapos ng mga lab sa database at RAG upang ikonekta ang mga MCP
server sa isang host application: ang
programang nagbibigay-daan sa isang AI agent na magamit ang mga tool ng server. Hindi mo kailangan ng
Azure deployment o tumatakbong database para sa mga pagsasanay dito.

Dapat ay nauunawaan mo na ang mga kliyente, server, tool, at ligtas na paggamit ng tool mula sa
[mga pangunahing konsepto](../01-CoreConcepts/README.md) at
[seguridad](../02-Security/README.md). Kung hindi pamilyar sa iyo ang alinman sa mga terminong iyon,
repasuhin muna ang mga module na iyon.

## Piliin ang susunod mong hakbang

1. Sundin [Paggamit ng mga MCP server sa GitHub Copilot app](./01-copilot-app/README.md)
   para ikonekta ang isang pampublikong documentation server at isang lokal na calculator, at pagkatapos ay suriin
   ang aktuwal na resulta ng tool. Tumatagal ng 45–90 minuto ang walkthrough, hindi kasama ang pag-setup.
2. Ihambing ang gawi ng host at server sa kasalukuyang espesipikasyon. Ang
   matagumpay na pagtawag sa tool lamang ay hindi nagpapatunay kung aling rebisyon ng protocol ang ginamit.
3. Gamitin ang mga mapagkukunan sa ibaba upang mag-explore ng server na may kaugnayan sa iyong trabaho. Suriin
   ang publisher nito, mga pahintulot, at gabay sa seguridad bago ito ikonekta.

## Suriin ang iyong pagkaunawa

Bago magpatuloy, ipaliwanag ang pagkakaiba ng sagot ng AI at ng isang tool na
resulta. Maaaring mabuo ang isang sagot nang hindi tumatawag sa server; ipinapakita ng resulta ng isang tool
ang pagtawag sa server at ang datos na ibinalik nito.

## Mga Opisyal na Mapagkukunan ng MCP

- 📘 [Dokumentasyon ng MCP](https://modelcontextprotocol.io/) –
  Mga detalyadong tutorial at gabay para sa mga user
- 📜 [Espesipikasyon ng MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
  Arkitektura ng protocol at mga teknikal na sanggunian
- 🧑‍💻 [Organisasyon ng MCP sa GitHub](https://github.com/modelcontextprotocol) –
  Mga open-source SDK, tool, at halimbawang code
- 🌐 [Komunidad ng MCP](https://modelcontextprotocol.io/community/communication) –
  Sumali sa mga talakayan at mag-ambag sa komunidad
- 🔒 [Gabay sa seguridad ng MCP Azure](https://microsoft.github.io/mcp-azure-security-guide/mcp/)
  Mga pinakamahuhusay na kasanayan sa seguridad at mga hakbang sa pagpapagaan ng panganib

## Komunidad at suporta

### Humingi ng tulong

- **Azure AI Discord**: [Sumali para sa suporta mula sa mga eksperto](https://discord.com/invite/ByRwuEEgH4)
- **Komunidad ng MCP**: [Sumali sa mas malawak na mga talakayan tungkol sa MCP](https://modelcontextprotocol.io/community/communication)

## Tapusin ang paglalakbay

Pagkatapos ng walkthrough, pumili ng gawaing gusto mong paghusayin sa tulong ng MCP, tukuyin ang
pinakamakaunting tool at data na kailangan nito, at suriin ang mga pahintulot ng mga ito bago kumonekta sa
isang server. Bumalik sa [pangunahing pahina ng kurikulum](../README.md) upang balikan ang isang paksa o
ibahagi sa komunidad sa itaas ang iyong mga natutuhan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->