# Uppgift: app för sten, sax och påse

Den här lektionen följer [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Det här är en stdio-startmall, inte en uppsättning filer att kopiera över till ett annat projekt.

## Vad du lär dig

Utöka presentationen av ett verktygsresultat i en MCP-app.

## Förkunskaper

Gå igenom [lektionen om MCP Apps](../../README.md) och använd Node.js 26.14.0 LTS
med en fullständig klon av kodförrådet.

## Bygg och kör

Från den här katalogen:

```sh
cd my-app
npm ci
npm run build
```

Från `my-app`, konfigurera en modern värd med stöd för MCP Apps så att den startar servern
med `node --import tsx main.ts`, eller använd Inspector för att starta och anropa den:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

Resultatet anger vinst, förlust eller oavgjort; serverns val är slumpmässigt.
Värden eller Inspector startar servern via standardindata och standardutdata
(stdio), så kör inte en separat `npm start` för den anslutningen.

## Utöka appen

Verktyget `play-rps` länkar till den medföljande `ui://get-time/mcp-app.html` resursen.
Utöka resultatpresentationen i `src/mcp-app.ts`, och bygg sedan om. Använd
[det fullständiga HTTP-exemplet](../../code/typescript/README.md) för att ansluta den
medföljande webbläsarvärden i stället för att konfigurera en skrivbordsvärd med stdio.

## Felsökning

Om UI-resursen inte kan läsas in ska du bygga om från `my-app` för att generera dess HTML.
Om Inspector inte kan installeras från ditt register kan du läsa om
[alternativet att bygga från källkod](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## Kontrollera att du förstått

Innehåller den här stdio-startmallen en webbläsarvärd? Nej. Använd det länkade HTTP-
exemplet och dess värd för webbläsartestning.

## Sammanfattning

Värden återger en appresurs som är länkad till `play-rps` verktyget.

## Nästa steg

Jämför dina ändringar med det [fullständiga HTTP-exemplet](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->