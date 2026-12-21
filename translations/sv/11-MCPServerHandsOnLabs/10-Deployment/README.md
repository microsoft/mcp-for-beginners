# Strategier för distribution

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Använd CPython **3.13.17**, **mcp 2.3.0**, och valfria Inspector **2.18.0**.
I det här steget paketeras [den delade lokala appen](../solution/README.md), och därefter
definieras en separat övning i godkännande av fjärrdistribution.
Avsätt 45–90 minuter, exklusive installation och provisionering. Läs
[testning](../08-Testing/README.md) först. För att bygga den valfria avbildningen behövs
Docker; åtkomst till en riktig databas kräver labb 04. Fjärrdistribution är en design-
övning som kräver ytterligare implementering och godkända Azure-resurser.

## Lärandemål

- Paketera servern med en containerbaserad byggprocess i flera steg.
- Planera distribution till Azure Container Apps med säker nätverkskonfiguration.
- Konfigurera PostgreSQL-tillgänglighet och återställning.
- Utforma distributionspipelines och befordringsgrindar.
- Skala utifrån uppmätta resursgränser.
- Övervaka distributioner och öva på återställning.

## Paketera stdio-appen

Läs [Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) och
[.dockerignore](../../../../11-MCPServerHandsOnLabs/solution/.dockerignore). Bygget använder CPython 3.13.17,
installerar låsta direkta beroenden i en virtuell miljö i byggsteget
och kopierar endast källkod för körning till en slutavbildning som körs utan root-behörighet. Den utesluter `.env`,
testfiler, cachefiler och den lokala virtuella miljön.

Från `solution`, på en dator där du har valt att installera Docker:

```powershell
docker build --tag zava-mcp:lab .
docker run --rm --interactive --env DATABASE_URL --env ALLOWED_STORES zava-mcp:lab
```

Det andra kommandot startar en stdio-process som väntar på en MCP-klient. Den
publicerar ingen port och skapar ingen HTTP-tjänst. Låt en kompatibel värd starta den
`docker run --rm --interactive` med vidarebefordring av miljövariabler, eller skicka förfrågningar till den
via en testklient. Använd inte en pseudo-terminal, eftersom den kan förstöra stdio-inramningen.

Databasvägen måste vara åtkomlig **från containern**; containern
`localhost` är inte värdens PostgreSQL-lyssnare. Använd en godkänd privat
anslutning och korrekt TLS-konfiguration. Exponera inte en delad databas på
alla gränssnitt bara för att få exemplet att ansluta.

Verktygen för försäljnings-/schemats/hälsokontroller behöver inte autentiseringsuppgifter från leverantören. Containersökning
kräver dessutom godkända autentiseringsuppgifter för Entra utan interaktiv inloggning, eller en
hanterad identitet på en lämplig värd. En utvecklares Azure CLI-inloggning på värden
finns inte automatiskt i avbildningen. Baka aldrig in autentiseringsuppgifter i avbildningslager.

Bygg, kör och skanna containern i din miljö. En syntaktiskt giltig
Dockerfile bevisar inte att basavbildningen, binärhjulen eller containernätverket
fungerar på alla plattformar.

## Utforma en fjärrdistribution till Container Apps

Azure Container Apps förväntar sig en arbetsbelastning med en ingress-/lyssnare; en stdio-process
är ingen nätverksserver. Distribuera inte den här avbildningen bakom offentlig ingress och
kalla den en fungerande MCP-slutpunkt. **Ingress** är den väg som nätverks-
förfrågningar använder för att nå en tjänst; en **lyssnare** tar emot dessa förfrågningar på en port.

I övningen med fjärrtillägget ska du först implementera och testa
[HTTP-auktoriseringsgränsen](../02-Security/README.md#design-a-remote-http-authorization-boundary).
Använd SDK:ns aktuella tillståndslösa Streamable HTTP-app med identitet som är begränsad till varje förfrågan. Håll auktoriseringsmetadata offentliga enligt kraven, skydda verktygsrutter,
och verifiera Host
Origin på lämpligt lager. Använd inte anslutnings-/affinitet, en sessionscookie eller en instansglobal klientorganisation för att förmedla behörighet.
med en sessioncookie eller en instansglobal klientorganisation för att förmedla behörighet.

Med godkända Azure-verktyg och en granskad infrastrukturmall:

1. Välj avsedd prenumeration/resursgrupp, region, privat nätverk,
   register och budget. Granska de föreslagna ändringarna innan du skapar resurser.
1. Bygg/och skanna en avbildning för HTTP-tillägget med autentisering; dokumentera dess oföränderliga
   digest, beroendelösning, källrevision och protokollunderlag.
1. Etablera PostgreSQL Flexible Server med privat anslutning och TLS,
   aktivera en godkänd version av pgvector-tillägget och separera identiteter för provisionering,
   inläsning och körning med enbart läsbehörighet.
1. Konfigurera hanterad identitet för åtkomst till Azure OpenAI och hemlighetsreferenser för
   eventuella återstående autentiseringsuppgifter. Lagra inte anslutningssträngar i källhanteringen.
1. Konfigurera Container Apps-lyssnarens/målport och uttryckliga ingresspolicy,
   tidsgränser för förfrågningar, resursgränser och metadata för auktoriseringsservern.
1. Distribuera till en begränsad stagingmiljö och kör tester av protokoll, token,
   Origin,/Host, klientorganisationsisolering, avbrytning och beroendefel.
1. Befordra endast när dessa kontroller har godkänts; behåll den föregående avbildningens/konfiguration
   för återställning. Ta bort oanvända övningsresurser enligt den godkända processen.

Det här är uppgifter som vägleds av en operatör, inte kommandon för provisionering som körs eller en
produktionsklar infrastrukturmall. Inga Azure-resurser eller kostnadsbelagda
distributioner skapas av labbtesterna som standard.

## Begränsa skalning och säkerställ tillgänglighet

Beräkna det totala möjliga antalet anslutningar som **antal repliker gånger maximalt antal anslutningar i poolen**,
och lämna utrymme för administration, migreringar och inläsning. Skala utifrån
uppmätt samtidig arbetsbelastning, väntetid i poolen, svarstid och leverantörskvot, inte
enbart CPU-antal. Undvik återförsöksstormar efter begränsning från leverantören eller databasväxling.

Aktivera den PostgreSQL-hög tillgänglighet som organisationen kräver (HA,),
återställning till en tidpunkt,
underhållsfönster och kvarhållning av säkerhetskopior. Testa återställning och redundansväxling mot
den faktiska tjänstnivån; HA-tillgänglighet garanterar inte att applikationen
fungerar korrekt. Applikationstransaktioner med enbart läsbehörighet behöver fortfarande säkra policyer för återförsök och
avbrytning.

## Definiera en distributionspipeline

Använd CI för att installera/och testa appen, tolka SQL-/konfigurationen, bygga och skanna
avbildningen samt publicera en oföränderlig artefakt. Låt distributionen ske i ett skyddat steg
med uttryckligt miljögodkännande, begränsad identitet och kriterier för återställning.
Skicka inte skyddade hemligheter till jobb som kör kod från ej betrodda källor.

Övervaka efter distributionen verktygens felfrekvens, p95-svarstid, väntetid i databaspoolen,
begränsning från leverantören och nekade begäranden på grund av isolering av datalager. Verifiera protokollrevisionen
igen vid den faktiska ingressen; ett lokalt SDK-test bevisar inte hur gatewayen fungerar.

## Övning

Skriv en godkännanderapport för en stagingdistribution: källrevision, avbildningens
digest, tjänstinställningar, autentiseringsutfärdare/målgrupp/omfång, databasroll, replik-
och anslutningsgränser, utförda negativa tester, återställningsunderlag och ansvarig
för återställning. Beskriv inte distributionen som produktionsklar förrän de nödvändiga
kontrollerna har slutförts.

Kontrollera din förståelse: den tillhandahållna avbildningen använder stdio och har ingen HTTP-
lyssnare. Enbart offentlig ingress kan inte göra den till en autentiserad MCP-server.

## Valfri fördjupning: kör samma anrop på två riktiga repliker

[Kör samma anrop på två riktiga repliker](two-replicas/README.md) (45–60 min)
startar två separata serverprocesser bakom en round-robin-proxy med ett
delat datalager. Du återstartar en replik mitt i sekvensen, gör ett säkert återförsök med en
operationsnyckel, följer en W3C-spårning över båda replikerna och omvandlar uppmätta
antal till kostnadsunderlag. Mallen för Azure Container Apps är valfri och
har en budgetgräns; de bedömda kontrollerna körs lokalt.

## Vad du har lärt dig

Paketering, nätverksservering, autentisering och molndrift är olika
uppgifter. [Föregående: VS Code-integrering](../09-VS-Code/README.md) |
[Nästa: övervakning](../11-Monitoring/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->