# MCP-verktyg

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Ditt sista steg: Gå vidare

**Föregående:** [MCP-laborationer om databaser och RAG](../11-MCPServerHandsOnLabs/README.md)

**Nivå:** Medel. **Tid:** 20–40 minuter för att utforska den här översikten och
dess resurser, exklusive installation, nedladdningar och molnprovisionering.

Använd det här valfria sista steget efter laborationerna om databaser och RAG för att ansluta MCP
servrar till ett värdprogram: det
program som gör serververktyg tillgängliga för en AI-agent. Du behöver inte någon
Azure-distribution eller en körande databas för övningarna här.

Du bör redan förstå klienter, servrar, verktyg och säker användning av verktyg från
[grundläggande begrepp](../01-CoreConcepts/README.md) och
[säkerhet](../02-Security/README.md). Om någon av dessa termer är obekant,
bör du gå igenom de modulerna först.

## Välj nästa steg

1. Följ [Använda MCP-servrar i GitHub Copilot-appen](./01-copilot-app/README.md)
   för att ansluta en offentlig dokumentationsserver och en lokal kalkylator och sedan granska
   ett faktiskt verktygsresultat. Genomgången tar 45–90 minuter, exklusive förberedelser.
2. Jämför värdprogrammets och serverns beteende med den aktuella specifikationen. Ett
   lyckat verktygsanrop bevisar inte i sig vilken protokollversion som användes.
3. Använd resurserna nedan för att utforska en server som är relevant för ditt arbete. Granska
   utgivaren, behörigheterna och säkerhetsanvisningarna innan du ansluter den.

## Kontrollera vad du har lärt dig

Förklara skillnaden mellan ett AI-svar och ett verktygsresultat innan du fortsätter.
Ett svar kan genereras utan att en server anropas; ett verktygsresultat
visar ett serveranrop och de data som returnerades.

## Officiella MCP-resurser

- 📘 [MCP-dokumentation](https://modelcontextprotocol.io/) –
  Detaljerade handledningar och användarguider
- 📜 [MCP-specifikation (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
  Protokollarkitektur och tekniska referenser
- 🧑‍💻 [MCP:s GitHub-organisation](https://github.com/modelcontextprotocol) –
  SDK:er med öppen källkod, verktyg och kodexempel
- 🌐 [MCP-communityn](https://modelcontextprotocol.io/community/communication) –
  Delta i diskussioner och bidra till communityn
- 🔒 [Azure-guide för MCP-säkerhet](https://microsoft.github.io/mcp-azure-security-guide/mcp/)
  Säkerhetsrutiner och riskreducerande åtgärder

## Community och support

### Få hjälp

- **Azure AI Discord**: [Gå med för att få experthjälp](https://discord.com/invite/ByRwuEEgH4)
- **MCP-communityn**: [Delta i bredare MCP-diskussioner](https://modelcontextprotocol.io/community/communication)

## Slutför resan

När du har gått igenom handledningen väljer du en uppgift som du vill förbättra med MCP och identifierar de
verktyg och data som behövs som minimum. Granska deras behörigheter innan du ansluter
en server. Gå tillbaka till [kursöversikten](../README.md) för att gå igenom ett ämne igen eller
dela med dig av det du har lärt dig med communityn ovan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->