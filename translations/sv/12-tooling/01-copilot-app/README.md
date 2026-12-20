# Använda MCP-servrar i GitHub Copilot-appen

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Föregående:** [Översikt över modul 12](../README.md)

**Nivå:** Medel. **Tid:** 45–90 minuter, exklusive installation,
hämtning av beroenden och etablering av molnresurser.

Anslut en dokumentationsserver och en lokal kalkylator till
[GitHub Copilot-appen](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Appen är **värden**: dess MCP-klient ansluter till varje server och gör utvalda
verktyg tillgängliga för agenten. Ett **verktyg** är en åtgärd som en server erbjuder, till exempel
att addera två tal. En prompt bevisar inte i sig att ett verktyg kördes; granska
verktygsanropet och resultatet.

Övningarna använder två kommunikationssätt, som kallas **transporter**. HTTP ansluter
till en nätverksslutpunkt, eller URL. Med **stdio**, startar appen en lokal server
process och utbyter meddelanden via standardinmatning och standardutmatning.

## Lärandemål

- Hitta och hantera MCP-servrar i appen.
- Anslut en värdbaserad dokumentationsserver och kontrollera dess verktygsresultat.
- Registrera en lokal stdio-server med ett körbart program och argument.
- Skilj mellan transportinställningar, autentisering och protokollkompatibilitet.

## Innan du börjar

Du behöver [GitHub Copilot-appen](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
ett inloggat konto som har behörighet att använda den och tillstånd att lägga till MCP-servrar.
Microsoft Learn-övningen kräver internetåtkomst. Kalkylatorövningen
kräver en lokal session, en klon av det här kodförrådet och CPython 3.13.17.
Du behöver inga molnresurser eller API-nycklar.

För den lokala övningen skapar du en virtuell miljö och installerar
[beroendena för kalkylatorexemplet](../../03-GettingStarted/samples/python/README.md).
Appen kanske inte ärver terminalens aktiverade miljö eller arbetskatalog,
så anteckna de absoluta sökvägarna till Python-körfilen och till
`mcp_calculator_server.py`.

Stegen följer [anpassningsinstruktionerna för appen](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Skärmbilderna visar en äldre layout. Appens aktuella gränssnitt och anslutning
till dessa servrar har inte testats här, så etiketter och anvisningar kan skilja sig.
Om du hindras av organisationens policy kan du be administratören om hjälp.

## Steg 1: Hitta MCP-kontrollerna

1. Välj **Anpassa**, och sedan **MCP**.
2. Bläddra bland tillgängliga servrar eller välj alternativet för att lägga till en anpassad server.
3. Öppna **Installerade**.

MCP-servrar som konfigurerats för kodförrådet och via CLI är också tillgängliga i appen,
enligt de officiella instruktionerna. Kontrollera konfigurationens omfattning innan
du ändrar den: en personlig installation och en server som definieras i ett kodförråd är inte samma
inställning. Kopiera inte VS Code-inställningar till appen och utgå inte från att alla klienter
använder samma konfigurationsschema.

Granska serverns utgivare, källa, begärda åtkomst och startkommando
innan du installerar den. En lokal server kör kod på den dator där den startas.
Aktivera endast de verktyg som behövs för övningen och granska verktygsbehörigheterna innan
du tillåter körning. Utgå inte från att en server får obegränsad åtkomst när den läggs till
eller att varje appversion kräver en omstart; kontrollera dess status och eventuella instruktioner
om att läsa in på nytt.

## Steg 2: Anslut Microsoft Learn

Den [Microsoft Learn MCP-servern](https://learn.microsoft.com/en-us/training/support/mcp)
söker i officiell dokumentation och hämtar artiklar och kodexempel. Dess
publicerade slutpunkt använder Streamable HTTP och kräver ingen autentisering.
Streamable HTTP kan returnera ett svar som en ström av händelser. Server-Sent Events
(SSE) är formatet som används för en sådan ström; den äldre SSE-transporten är ett
separat alternativ.

1. I **Anpassa** > **MCP**, söker du efter Microsoft Learn. Om den visas väljer du
   den och granskar installationsanvisningarna. Om den inte visas lägger du till en anpassad
   server med följande värden:

   | Inställning | Värde |
   | --- | --- |
   | Namn | `Microsoft Learn` |
   | Transport | HTTP (Streamable HTTP), inte den äldre SSE-transporten |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | Autentisering | Ingen; lägg inte till autentiseringsuppgifter |

2. Bekräfta slutpunkten och slutför installationen. I **Installerade**, kontrollerar du
   anslutningsstatusen och eventuella rapporterade fel.
3. Skicka följande i en chatt där servern är tillgänglig:

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. Granska verktygsanropet, dess argument och de returnerade dokumentationslänkarna. Ett
   svar från modellen utan ett verktygsresultat är inget bevis för att
   anslutningen fungerade. Om verktyget inte är tillgängligt granskar du serverstatus,
   policybegränsningar och fel i stället för att betrakta svaret som ett lyckat resultat.

Slutpunkten har returnerat resultat med den äldre `2025-03-26` versionen.
Stöd för `2026-07-28` har inte fastställts; en lyckad sökning
fastställer inte vilken version appen använde.

Att öppna slutpunkten i en webbläsare är inget MCP-test. Learn-dokumentationen
noterar att åtkomst via webbläsare kan ge HTTP 405. En misslyckad anslutning är inte heller ett
skäl att inaktivera TLS-verifiering eller lägga till autentiseringsuppgifter på den här offentliga slutpunkten.

## Steg 3: Anslut din egen stdio-server

Använd [Python-kalkylatorn](../../03-GettingStarted/samples/python/README.md).
Den exponerar `add`, `subtract`, `multiply`och `divide`, och kräver ingen API-nyckel
eller databas.

1. Gå till `03-GettingStarted/samples/python` i din klon från en terminal,
   aktivera den virtuella miljö som beskrivs i exempelprojektets README och kör:

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   Samma kommandon fungerar på macOS och Linux när miljön har aktiverats.
   Räkna med `1 passed`. Testet startar kalkylatorn med Pythons `-u` alternativ
   för obuffrad utmatning. Det testar kalkylatorn via stdio, inte dess anslutning
   till appen. Åtgärda eventuella beroende- eller testfel innan du fortsätter.
2. I **Anpassa** > **MCP**, lägger du till en anpassad server med följande inställningar.
   Exakta fältnamn beror på appversionen; i den äldre skärmbilden nedan
   kallas stdio-transporten **Lokal**.

   | Inställning | Värde |
   | --- | --- |
   | Namn | `Calculator` |
   | Transport | stdio (Lokal), inte HTTP eller äldre SSE |
   | Kommando | Absolut sökväg till Python-körfilen i din virtuella miljö |
   | Argument | `-u`, följt av den absoluta sökvägen till `mcp_calculator_server.py`, som två argument |
   | Miljövariabler | Inga krävs för det här exemplet |

   På Windows kan kommandot till exempel vara
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   och skriptargumentet kan vara
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   Ersätt båda med dina faktiska sökvägar. Om en sökväg innehåller blanksteg ska
   körfilen hållas åtskild från dess argument. Ange `-u` före skriptsökvägen,
   och behåll skriptsökvägen som ett argument enligt formulärets regler för
   argumentinmatning. Detta konfigurerar appens serverprocess separat från testet.

   ![Skärmbild av ett äldre formulär för anpassad server som visar Lokal transport, kommando, argument och miljövariabler.](../../../../translated_images/sv/config-stdio.7f605ca4d41a23a1.webp)

   Platshållarna för filsystemservern i skärmbilden är inte värden för det här
   kalkylatorexemplet. Värden startar stdio-processen; starta inte en
   separat HTTP-lyssnare och ange ingen URL. Om du inte använder Windows väljer du
   Python-körfilen för ditt operativsystems virtuella miljö.

3. Spara konfigurationen och kontrollera serverstatusen och de exponerade verktygen.
4. Skicka följande i en chatt där servern är tillgänglig:

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. Bekräfta att `add` anropet faktiskt kördes med dessa argument och
   returnerade `8`. Upprepa gärna med `divide`, med `a=10` och `b=0`, för att
   granska verktygsfelet i stället för att tolka det som ett giltigt resultat.

För stdio transporterar stdout MCP-meddelanden. Serverdiagnostik hör i stället hemma på stderr.
En process som väntar på MCP-indata i en terminal bevisar varken att något misslyckats eller lyckats;
använd en MCP-klient för att kontrollera identifiering, listning och anrop.

Anslutningen mellan appen och kalkylatorn samt hur fel presenteras har inte
testats här. Det fristående testet fastställer inte vilken version din
installerade app kommer att använda.

## Steg 4: Konfigurera autentisering och miljövariabler

För en HTTP-server som kräver autentisering följer du leverantörens
instruktioner. Föredra värdens OAuth-inloggningsflöde som stöds när leverantören
kräver OAuth, ett protokoll för att bevilja begränsad åtkomst till en tjänst. Ett OAuth-
klient-ID identifierar en klient; det är inte en åtkomst
token, och att bara ange det slutför inte auktoriseringen.

Om en leverantör uttryckligen kräver en API-nyckel i en header anger du den endast i
den avsedda serverkonfigurationen och kontrollerar hur värden lagrar den. Klistra inte in
token i promptar, skärmbilder, källkod eller delade konfigurationer. Använd
HTTPS för fjärrslutpunkter; bind en eventuell HTTP-lyssnare för utveckling till
loopback på den dator där klienten körs.

![Skärmbild av ett äldre formulär för HTTP-server som visar URL, headers och ett valfritt fält för OAuth-klient-ID.](../../../../translated_images/sv/config-http.b30537274d2c549a.webp)

Det här äldre formuläret visar transportberoende fält, inte verifierat stöd
för varje leverantörs OAuth-flöde. Lagring av autentiseringsuppgifter, OAuth-registrering,
tokenförnyelse och autentiserade anslutningar har inte testats här.

För stdio anger du nödvändiga miljövariabler för den underordnade processen
i stället för att lägga hemligheter i dess kommandoargument. Utgå inte från att godtyckliga variabler
från ett interaktivt skal ärvs. Kalkylatorn kräver inga hemligheter.
Granska serverns behörigheter även när autentiseringsuppgifter inte krävs.

## Kontrollera protokollkompatibiliteten separat

Den [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
är utgångspunkten, inte ett generellt påstående om varje värd och extern tjänst.

- [Versionshantering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  varje modern begäran innehåller protokollmetadata; det finns ingen `initialize`
  handskakning. Servrar implementerar `server/discover`, som klienter kan använda för att
  ta reda på vilka versioner och funktioner som stöds.
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  begäranden använder POST, versions- och metodheaders samt matchande metadata i begäran.
  `tools/call` kräver också `Mcp-Name`. Protokollsessioner och den gamla GET SSE-
  strömmen har tagits bort. Svaret på en begäran kan fortfarande vara en SSE-ström.
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  en lokal underordnad process kommunicerar via stdin och stdout. Att välja stdio
  innebär inte i sig att det moderna protokollet väljs.

Det äldre **SSE** transportalternativet är inte samma sak som ett SSE-svar på en
Streamable HTTP-begäran. Använd det bara när du avsiktligt ansluter till en äldre
tjänst med en kompatibel klient. Anteckna en äldre anslutning som äldre,
inte som bevis på modern kompatibilitet.

Kalkylatorns fristående test kontrollerar modern identifiering och anrop; det
bevisar inte vilken version appen valde. Anteckna för din egen anslutning värdens
version, serverversion, transport, observerad protokollversion, verktygsargument
och resultat eller fel. SDK-versioner och en grön anslutningsindikator är inte bevis
på vad som skickades över nätet.

## Felsökning

| Symptom | Vad du bör kontrollera |
| --- | --- |
| Microsoft Learn visas inte i listan | Lägg till den som en anpassad HTTP-server med URL:en ovan; kontrollera organisationens policy och nätverksåtkomst. |
| Kalkylatorn startar inte | Kontrollera de absoluta sökvägarna till Python och skriptet, att stdio-transporten har valts och att beroendena är installerade i den Python-miljön. Kör pytest-kommandot igen. |
| Kalkylatortestet får timeout på `server/discover` | Kontrollera Python- och SDK-versionerna och upprepa testet. Testet startar servern med `-u`; om det fortfarande misslyckas antecknar du felet i stället för att anta att anslutningen fungerar. |
| Anslutningen mellan appen och kalkylatorn får timeout | Kontrollera att `-u` står före skriptsökvägen bland appens serverargument. Om anslutningen fortfarande misslyckas granskar du serverstatusen och felet. |
| Verktyget är inte tillgängligt i chatten | Kontrollera serverstatusen och aktiverade verktyg under **Installerade**, och granska sedan eventuella behörighetsfrågor eller fel. Bekräfta att chatten använder den miljö där servern är tillgänglig. |
| Ett svar innehåller inget verktygsanrop | Be uttryckligen om det namngivna verktyget och granska anropet. Betrakta inte ett svar utan verktygsanrop som en lyckad anslutning. |
| Division med noll ger ett fel | Detta är förväntat: exemplet avvisar en divisor på noll. Prova en divisor som inte är noll för att få ett lyckat resultat. |

Inaktivera inte TLS-verifiering och dela inte autentiseringsuppgifter för att komma runt ett fel.

## Sammanfattning

Du har lärt dig att konfigurera en värdbaserad HTTP-server och en lokal stdio-server
och att skilja ett verkligt verktygsanrop från ett obekräftat svar. Håll
autentisering, verktygsbehörigheter och protokollkompatibilitet åtskilda när du kontrollerar
dina egna tjänster.

Som en sista kontroll kan du förklara varför ett lyckat `add` resultat inte bevisar att appen
använde `2026-07-28`: en kompatibel äldre anslutning kan ge samma resultat.
När du är klar inaktiverar eller tar du bort kalkylatorservern under **Anpassa** >
**Installerade** om du inte längre behöver den.

Gå tillbaka till [modulöversikten](../README.md#finish-the-journey) för att välja ett
nästa projekt eller dela med dig av vad du har lärt dig.

## Ytterligare resurser

- [Anpassa GitHub Copilot-appen](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [Referens för appens kodförrådskonfiguration](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  Använder `.github/github-app.yml` för appens inställningar för kodförråd; utgå inte från att det är
  ett konfigurationsschema för MCP-servrar.
- [Microsoft Learn MCP-server](https://learn.microsoft.com/en-us/training/support/mcp)
- [Kommunikationskanaler för MCP-communityn](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->