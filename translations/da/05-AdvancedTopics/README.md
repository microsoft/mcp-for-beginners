# Avancerede emner i MCP

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python-eksemplerne bruger **3.13.17** og det officielle `mcp` SDK **2.3.0**.
OAuth-eksemplet bruger Java **25.0.5.1+2**, Spring AI **2.1.0**, og MCP Java
SDK **2.2.0**. Se [kørbare eksempler](./samples/README.md) for alle udbyderversioner
og [OAuth-konfiguration](./mcp-oauth2-demo/README.md) for Maven- og Spring Boot-versioner.

[![Avanceret MCP: sikre, skalerbare og multimodale AI-agenter](../../../translated_images/da/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

Vælg billedet for at se lektionsvideoen.

Udforsk multimodal integration, skalerbarhed, sikkerhed og enterprise-
integration i Model Context Protocol (MCP) -applikationer.

## Hvor dette modul passer ind

Modulnumrene angiver ikke rækkefølgen for læsning af alle lektioner. Vend tilbage til dette
indeks to gange på den guidede læringsrejse:

1. **Trin 3: autorisation.** Gennemfør [modul 02 om sikkerhed](../02-Security/README.md)
   og [enkel godkendelse](../03-GettingStarted/11-simple-auth/README.md).
   Gå derefter videre med [OAuth](./mcp-oauth2-demo/README.md) og
   [Microsoft Entra ID](./mcp-security-entra/README.md), i den rækkefølge. Vend tilbage
   til [test](../03-GettingStarted/08-testing/README.md) og udrulning.
2. **Trin 5: avancerede emner.** Når du har gennemført [modul 09](../09-CaseStudy/README.md),
   vender du tilbage hertil og vælger de øvrige lektioner efter dine mål. Begynd med
   [integration](./mcp-integration/README.md), eller vælg et emne fra tabellen.

Lektionerne om OAuth og Entra er på mellemniveau; de øvrige lektioner er avancerede.
Afsæt anslået **60–120 minutter pr. lektion**, eksklusive konfiguration, downloads
og klargøring af cloudressourcer. Indekset er til navigation, ikke en tidsbegrænset lektion.

## Oversigt

Brug de lokale eksempler til at lære protokollens funktioner, og evaluer derefter identitet,
tjenestetilgængelighed og kapacitet hver for sig inden udrulning.

De kørbare lektioner bruger moderne opdagelse og metadata for hver anmodning uden et
indledende håndtryk eller en protokolsession. Forældede eksempler med Roots og Sampling
er erstattet med eksplicit kontekst og direkte kald til udbyderen.
Tasks er en valgfri udvidelse, ikke en eksperimentel kernefunktion.
En anmodning med flere rundrejser (MRTR) giver en server mulighed for at anmode om yderligere input, hvorefter
klienten prøver handlingen igen med svaret.

## Læringsmål

Når du har gennemført denne lektion, kan du:

- Implementere multimodale funktioner i MCP-frameworks
- Designe skalerbare MCP-arkitekturer til scenarier med høj belastning
- Anvende bedste praksis for sikkerhed i overensstemmelse med MCP's sikkerhedsprincipper
- Integrere MCP med enterprise-AI-systemer og -frameworks
- Optimere ydeevne og pålidelighed i produktionsmiljøer

## Lektioner og eksempelprojekter

| Link | Titel | Beskrivelse |
| ------ | ------- | ------------- |
| [5.1 Integration med Azure](./mcp-integration/README.md) | Integrer med Azure | Lær, hvordan du integrerer din MCP-server på Azure |
| [5.2 Multimodalt eksempel](./mcp-multi-modality/README.md) | MCP-eksempler på multimodalitet | Eksempler på lyd, billeder og multimodale svar |
| [5.3 MCP OAuth2-eksempel](./mcp-oauth2-demo/README.md) | OAuth2-demo | Lokal, ressourceafgrænset autorisation og rigtige MCP-værktøjer; Azure-udrulning kræver separat konfiguration og validering. |
| [5.4 Eksplicit kontekst](./mcp-root-contexts/README.md) | Eksplicit kontekst | Videregiv kontekst via argumenter, ressource-URI'er og autoriserede handles oprettet af serveren |
| [5.5 Routing](./mcp-routing/README.md) | Routing | Lær om forskellige typer routing |
| [5.6 Kald en model direkte](./mcp-sampling/README.md) | Kald en model direkte | Erstat forældet Sampling med begrænsede, eksplicit konfigurerede kald til udbyderen |
| [5.7 Skalering](./mcp-scaling/README.md) | Skalering | Lær om skalering |
| [5.8 Sikkerhed](./mcp-security/README.md) | Sikkerhed | Beskyt din MCP-server |
| [5.9 Eksempel på websøgning](./web-search-mcp/README.md) | MCP til websøgning | Python-MCP-server og -klient, der integrerer med SerpAPI til websøgning, nyhedssøgning, produktsøgning og spørgsmål og svar i realtid. Demonstrerer orkestrering af flere værktøjer, integration med eksterne API'er og robust fejlhåndtering. |
| [5.10 Realtidsstreaming](./mcp-realtimestreaming/README.md) | Streaming | Streaming af data i realtid er blevet afgørende i dagens datadrevne verden, hvor virksomheder og applikationer har brug for øjeblikkelig adgang til information for at kunne træffe rettidige beslutninger. |
| [5.11 Websøgning i realtid](./mcp-realtimesearch/README.md) | Websøgning | Websøgning i realtid: Sådan transformerer MCP websøgning i realtid ved at tilbyde en standardiseret tilgang til konteksthåndtering på tværs af AI-modeller, søgemaskiner og applikationer. |
| [5.12 Godkendelse med Entra ID for Model Context Protocol-servere](./mcp-security-entra/README.md) | Godkendelse med Entra ID | Microsoft Entra ID leverer en robust, cloudbaseret løsning til identitets- og adgangsstyring, som hjælper med at sikre, at kun autoriserede brugere og applikationer kan interagere med din MCP-server. |
| [5.13 Integration med Microsoft Foundry-agenter](./mcp-foundry-agent-integration/README.md) | Integration med Microsoft Foundry | Lær, hvordan du integrerer Model Context Protocol-servere med Microsoft Foundry-agenter, så du får effektiv værktøjsorkestrering og enterprise-AI-funktioner med standardiserede forbindelser til eksterne datakilder. |
| [5.14 Kontekstteknik](./mcp-contextengineering/README.md) | Kontekstteknik | De fremtidige muligheder for kontekstteknikker til MCP-servere, herunder kontekstoptimering, dynamisk konteksthåndtering og strategier til effektiv promptudvikling i MCP-frameworks. |
| [5.15 Brugerdefineret MCP-transport](./mcp-transport/README.md) | Brugerdefineret transport | Lær, hvordan du implementerer brugerdefinerede transportmekanismer til særlige MCP-kommunikationsscenarier. |
| [5.16 Dybdegående gennemgang af protokolfunktioner](./mcp-protocol-features/README.md) | Protokolfunktioner | Bliv fortrolig med avancerede protokolfunktioner, herunder statusmeddelelser, annullering af anmodninger, ressourceskabeloner og mønstre for fejlhåndtering. |
| [5.17 Modstridende ræsonnement mellem flere agenter](./mcp-adversarial-agents/README.md) | Modstridende agenter | Brug to agenter med modsatrettede synspunkter, der deler ét MCP-værktøjssæt, til at opdage hallucinationer, afdække randtilfælde og skabe bedre kalibrerede resultater gennem struktureret debat. |
| [5.18 Hostet agent med Foundry Toolbox](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **Valgfrit – cloud påkrævet.** Byg en hostet Python- eller .NET-agent, der henter sine værktøjer fra en Microsoft Foundry Toolbox, spørg brugeren før værktøjer, der kræver godkendelse, fastlås Toolbox-versioner, og brug værktøjssøgning. Kræver betalte (Azure-ressourcer). |
| [5.19 Betafunktioner](./mcp-beta-extensions/README.md) | Udvidelser | **Valgfrit.** Sammenlign Skills, Server Cards og Events efter livscyklusfase og dato, og kør derefter en lokal Events-fixture i pollingtilstand. Ingen af dem er obligatoriske kernefunktioner. |
| [5.20 Tasks-udvidelse: returnér en opgave, ikke et løfte](./mcp-tasks/README.md) | Udvidelser | Forhandl om Beta Tasks-udvidelsen, returnér et vedvarende opgavehandle ved et langt værktøjskald, og afvent derefter, angiv input med `tasks/update`, annullér, og genoptag efter en genstart. Tasks forbliver ubrugte, medmindre de tilvælges. |
| [5.21 Gateway-politik: autorisér den anmodning, som gatewayen faktisk videresender](./mcp-gateway-policy/README.md) | Gateways | Kontrollér routing og `Mcp-Param-*` headere i forhold til brødteksten, autorisér ud fra tokenet, kræv stærkere scopes, videregiv W3C-sporingskontekst, og forsøg sikkert igen efter mistede skrivninger. Python og TypeScript med en valgfri APIM-politik. |
| [5.22 Enterprise-godkendelse: hvem udstedte dette token, og til hvem?](./mcp-enterprise-auth/README.md) | Enterprise-autorisation (valgfrit) | Sammenlign brugerdelegering, klientlegitimationsoplysninger og udveksling af Enterprise-Managed Authorization ID-JAG efter udsteder og målgruppe, kun med lokale udstedere. Python, TypeScript. |
## Kør og validér

Åbn PowerShell i forbindelse med de lokale Python-eksempler `05-AdvancedTopics` og
opret og aktivér et virtuelt miljø:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

Klienten udskriver den valgte protokol, værktøjer, en ressource og et begrænset
observationsresultat. Testkommandoen viser en oversigt over beståede/og mislykkede tests. Hvis en
PowerShell-politik forhindrer aktivering, skal du bruge `.\.venv\Scripts\python.exe`
i stedet for `python` i hver kommando. Hvis en afhængighed ikke kan installeres,
skal du kontrollere din Python-version og pakkefejlen, før du prøver igen.

På Windows med Python 3.13.14 fik stdio-klienten og den offline notesbog timeout
under opdagelsen uden `PYTHONUNBUFFERED=1`; da dette blev angivet som vist, kunne
begge køre. Den underliggende årsag er ukendt, og løsningen kan fungere
anderledes med Python 3.13.17. Hvis opdagelsen stadig får timeout, skal du bruge
øvelsen med køen i processen og rapportere fejlen i stedet for at betragte den som en
vellykket kørsel.

Det [stikprøveindeks](./samples/README.md) knytter hver lektion til eksekverbar kildekode.
Testene bruger faktiske officielle MCP-klienter med mockede cloud-/udbydergrænser.
Den [offline notesbog](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
kræver ingen cloudlegitimationsoplysninger. Brug Python-broen
og den offline protokoløvelse til agentintegration.

**IKKE VERIFICERET:** Azure i realtid/Foundry, eksterne identitetsudbydere, SerpAPI
og broker-udrulning er ikke blevet testet her, fordi de nødvendige ressourcer
og legitimationsoplysninger ikke var tilgængelige. Belastningsforhold er ikke blevet målt;
mål dem i forhold til din udrulning.
Syntetiske lokale data er tydeligt mærket og bruges
aldrig som en produktionsløsning. Lokale HTTP-eksempler med aritmetik er ikke sikrede udrulninger;
brug OAuth-eksemplet til en beskyttet transport, og gennemgå de aktuelle
[autorisation](./mcp-security/README.md) krav.

## Yderligere referencer

Se følgende kilder for de mest opdaterede oplysninger om avancerede MCP-emner:

- [MCP-dokumentation](https://modelcontextprotocol.io/)
- [MCP-specifikation (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [GitHub-repository](https://github.com/modelcontextprotocol)
- [Open Worldwide Application Security Project (OWASP) risici][owasp] -
  Sikkerhedsrisici og afbødning
- [Sherpa-sikkerhedsworkshop](https://azure-samples.github.io/sherpa/) -
  Praktisk sikkerhedsundervisning

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## Vigtigste pointer

- Multimodale MCP-implementeringer udvider AI-funktionerne ud over tekstbehandling
- Skalér enterprise-udrulninger med målt horisontal og vertikal skalering
- Omfattende sikkerhedsforanstaltninger beskytter data og sikrer korrekt adgangskontrol
- Integrer Azure OpenAI og Microsoft Foundry gennem eksplicitte grænser
- Optimér arkitekturen, og administrer ressourcerne bevidst

## Øvelse

Design en MCP-implementering i enterprise-kvalitet til et konkret anvendelsestilfælde:

1. Identificér de multimodale krav til dit anvendelsestilfælde
2. Beskriv de sikkerhedskontroller, der er nødvendige for at beskytte følsomme data
3. Design en skalerbar arkitektur, der kan håndtere varierende belastning
4. Planlæg integrationspunkter med enterprise-AI-systemer
5. Dokumentér potentielle flaskehalse for ydeevnen og strategier til at afbøde dem

## Yderligere ressourcer

- [Azure OpenAI-dokumentation](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Dokumentation til Microsoft Foundry](https://learn.microsoft.com/azure/foundry/)

---

## Hvad er det næste?

Begynd i trin 3 med [OAuth](./mcp-oauth2-demo/README.md). Begynd i trin 5 med
at starte med [integration](./mcp-integration/README.md) eller brug lektionstabellen
til at vælge et avanceret emne. Når du er færdig med de valgte emner, kan du fortsætte til
[bidrag fra fællesskabet](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->