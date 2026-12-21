# Brug af MCP-servere i GitHub Copilot-appen

Denne lektion retter sig mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Forrige:** [Oversigt over modul 12](../README.md)

**Niveau:** Mellemniveau. **Tid:** 45–90 minutter, eksklusive installation,
download af afhængigheder og klargøring af cloudressourcer.

Opret forbindelse mellem en dokumentationsserver og en lokal lommeregner i
[GitHub Copilot-appen](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Appen er **værten**: dens MCP-klient opretter forbindelse til hver server og gør udvalgte
værktøjer tilgængelige for agenten. Et **værktøj** er en handling, som en server tilbyder, f.eks.
at lægge to tal sammen. En prompt alene beviser ikke, at et værktøj blev kørt; undersøg
værktøjskaldet og resultatet.

Øvelserne bruger to kommunikationsmetoder, kaldet **transporter**. HTTP opretter forbindelse
til et netværksslutpunkt eller en URL. Med **stdio**, starter appen en lokal serverproces
og udveksler beskeder via dens standardinput og -output.

## Læringsmål

- Find og administrer MCP-servere i appen.
- Opret forbindelse til en hostet dokumentationsserver, og kontrollér dens værktøjsresultater.
- Registrer en lokal stdio-server med en eksekverbar fil og argumenter.
- Skeln mellem transportindstillinger, godkendelse og protokolkompatibilitet.

## Før du går i gang

Du skal bruge [GitHub Copilot-appen](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
en konto, du er logget ind på, og som har tilladelse til at bruge appen, samt tilladelse til at tilføje MCP-servere.
Microsoft Learn-øvelsen kræver internetadgang. Lommeregnerøvelsen
kræver en lokal session, en klon af dette lager og CPython 3.13.17.
Cloudressourcer og API-nøgler er ikke nødvendige.

Til den lokale øvelse skal du oprette et virtuelt miljø og installere
[afhængighederne til lommeregnerens eksempel](../../03-GettingStarted/samples/python/README.md).
Appen arver muligvis ikke dit terminalmiljøs aktiverede miljø eller arbejdsmappe,
så noter de absolutte stier til dens Python-eksekverbare fil og til
`mcp_calculator_server.py`.

Trinnene følger [vejledningen til tilpasning af appen](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Skærmbillederne viser et ældre layout. Den aktuelle appgrænseflade og dens forbindelse
til disse servere er ikke blevet testet her, så betegnelser og prompter kan være anderledes.
Hvis din organisations politik spærrer for dig, skal du kontakte administratoren.

## Trin 1: Find MCP-indstillingerne

1. Vælg **Tilpas**, og derefter **MCP**.
2. Gennemse de tilgængelige servere, eller vælg muligheden for at tilføje en brugerdefineret server.
3. Hvis du vil administrere en server, der allerede er installeret, skal du åbne **Installeret**.

MCP-servere, der er konfigureret via lageret eller CLI, er også tilgængelige for appen
ifølge de officielle instruktioner. Kontrollér konfigurationens omfang, før du
ændrer den: en personlig installation og en server defineret i et lager er ikke den
samme indstilling. Kopiér ikke VS Code-indstillinger til appen, og antag ikke, at alle klienter
bruger det samme konfigurationsskema.

Gennemgå serverens udgiver, kilde, anmodede adgang og startkommando
før installationen. En lokal server kører kode på den maskine, der starter den.
Aktivér kun de værktøjer, der er nødvendige til øvelsen, og gennemgå værktøjstilladelserne, før
du tillader kørsel. Antag ikke, at tilføjelse af en server giver ubegrænset adgang,
eller at alle appversioner kræver en genstart; undersøg dens status og eventuelle instruktioner
om genindlæsning.

## Trin 2: Opret forbindelse til Microsoft Learn

Serveren [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
søger i officiel dokumentation og henter artikler og kodeeksempler. Dens
offentliggjorte slutpunkt bruger Streamable HTTP og kræver ingen godkendelse.
Streamable HTTP kan returnere et svar som en strøm af hændelser. Server-Sent Events
(SSE) er det format, der bruges til sådan en strøm; den ældre SSE-transport er en
separat mulighed.

1. Under **Tilpas** > **MCP**, skal du søge efter Microsoft Learn. Hvis den vises, skal du vælge
   den og gennemgå installationspromptene. Hvis den ikke vises, skal du tilføje en brugerdefineret
   server med disse værdier:

   | Indstilling | Værdi |
   | --- | --- |
   | Navn | `Microsoft Learn` |
   | Transport | HTTP (Streamable HTTP), ikke den ældre SSE-transport |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | Godkendelse | Ingen; tilføj ikke legitimationsoplysninger |

2. Bekræft slutpunktet, og fuldfør installationen. Under **Installeret**, skal du undersøge
   forbindelsesstatussen og eventuelle rapporterede fejl.
3. Send følgende i en chat, hvor serveren er tilgængelig:

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. Undersøg værktøjskaldet, dets argumenter og de returnerede dokumentationslinks.
   Et svar fra modellen uden et værktøjsresultat er ikke et bevis på, at
   forbindelsen fungerede. Hvis værktøjet ikke er tilgængeligt, skal du undersøge serverstatus,
   politikbegrænsninger og fejl i stedet for at betragte svaret som en succes.

Slutpunktet har returneret resultater med den ældre `2025-03-26` revision.
Dens understøttelse af `2026-07-28` er ikke fastslået; en vellykket søgning
fastslår ikke, hvilken revision din app brugte.

At åbne slutpunktet i en browser er ikke en MCP-test. Learn-dokumentationen
bemærker, at browseradgang kan returnere HTTP 405. En mislykket forbindelse er heller ikke
en grund til at deaktivere TLS-verifikation eller tilføje legitimationsoplysninger til dette offentlige slutpunkt.

## Trin 3: Opret forbindelse til din egen stdio-server

Brug [Python-lommeregneren](../../03-GettingStarted/samples/python/README.md).
Den stiller `add`, `subtract`, `multiply`og `divide`til rådighed og kræver ingen API-nøgle
eller database.

1. Gå i en terminal til `03-GettingStarted/samples/python` i din klon,
   aktivér det virtuelle miljø, der er beskrevet i eksemplets README, og kør:

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   De samme kommandoer virker på macOS og Linux efter aktivering af miljøet.
   Forvent `1 passed`. Testen starter lommeregneren med Pythons `-u` indstilling
   til ubufret output. Den tester lommeregneren via stdio, ikke dens forbindelse
   til appen. Løs eventuelle afhængigheds- eller testfejl, før du fortsætter.
2. Under **Tilpas** > **MCP**, skal du tilføje en brugerdefineret server med følgende indstillinger.
   De præcise feltnavne afhænger af appversionen; det ældre skærmbillede nedenfor
   betegner stdio-transporten som **Lokal**.

   | Indstilling | Værdi |
   | --- | --- |
   | Navn | `Calculator` |
   | Transport | stdio (Lokal), ikke HTTP eller ældre SSE |
   | Kommando | Absolut sti til Python-eksekverbaren i dit virtuelle miljø |
   | Argumenter | `-u`, derefter den absolutte sti til `mcp_calculator_server.py`, som to argumenter |
   | Miljøvariabler | Dette eksempel kræver ingen |

   På Windows kan kommandoen f.eks. være
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   og scriptargumentet kan være
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   Erstat begge med dine faktiske stier. Hvis en sti indeholder mellemrum, skal den eksekverbare fil holdes adskilt fra dens
   argumenter. Angiv `-u` før scriptstien,
   og behold scriptstien som ét argument ved at følge formularens regler for indtastning af
   argumenter. Dette konfigurerer appens serverproces separat fra testen.

   ![Skærmbillede af en ældre formular til brugerdefinerede servere, der viser transporten Lokal, kommando, argumenter og miljøvariabler.](../../../../translated_images/da/config-stdio.7f605ca4d41a23a1.webp)

   Pladsholderne for filsystemserveren i skærmbilledet er ikke værdier, der skal bruges til
   denne lommeregnerøvelse. Værten starter stdio-processen; start ikke en
   separat HTTP-lytter, og angiv ikke en URL. Uden for Windows skal du vælge dit virtuelle
   miljøs Python-eksekverbare fil til det pågældende operativsystem.

3. Gem konfigurationen, og undersøg serverstatussen og de tilgængelige værktøjer.
4. Send følgende i en chat, hvor serveren er tilgængelig:

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. Bekræft, at `add` kaldet faktisk blev udført med disse argumenter, og at det
   returnerede `8`. Gentag eventuelt med `divide`, ved at bruge `a=10` og `b=0`, for at
   undersøge værktøjsfejlen i stedet for at fortolke den som et gyldigt resultat.

Ved stdio transporterer stdout MCP-beskeder. Serverdiagnostik hører i stedet til på stderr.
En proces, der venter på MCP-input i en terminal, beviser hverken fejl eller
succes; brug en MCP-klient til at kontrollere registrering, oplistning og kald.

Appens forbindelse til lommeregneren og visningen af dens fejl er ikke blevet
testet her. Den selvstændige test fastslår ikke, hvilken revision din
installerede app vil bruge.

## Trin 4: Konfigurer godkendelse og miljøvariabler

Følg udbyderens instruktioner for en HTTP-server, der kræver godkendelse.
Foretræk værtens understøttede OAuth-loginflow, når udbyderen
kræver OAuth, en protokol til at give begrænset adgang til en tjeneste. Et OAuth-
klient-id identificerer en klient; det er ikke et adgangs-
token, og indtastning af det alene fuldfører ikke godkendelsen.

Hvis en udbyder udtrykkeligt kræver en API-nøgleheader, skal du kun angive den i den
tilsigtede serverkonfiguration og kontrollere, hvordan værten gemmer den. Indsæt ikke
tokens i prompter, skærmbilleder, kildekode eller delte konfigurationer. Brug
HTTPS til eksterne slutpunkter; bind enhver HTTP-lytter til udviklingsbrug til
loopback på den maskine, der kører klienten.

![Skærmbillede af en ældre formular til HTTP-servere, der viser URL, headere og et valgfrit felt til OAuth-klient-id.](../../../../translated_images/da/config-http.b30537274d2c549a.webp)

Denne ældre formular viser transportafhængige felter, ikke verificeret understøttelse
af alle udbyderes OAuth-flow. Lagring af legitimationsoplysninger, OAuth-registrering,
tokenfornyelse og godkendte forbindelser er ikke blevet testet her.

Ved stdio skal du give underprocessen de påkrævede miljøvariabler
i stedet for at placere hemmeligheder i dens kommandoargumenter. Antag ikke, at vilkårlige variabler
fra en interaktiv shell nedarves. Lommeregneren kræver ingen hemmeligheder.
Gennemgå serverens tilladelser, også når der ikke kræves legitimationsoplysninger.

## Kontrollér protokolkompatibilitet separat

Specifikationen [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
er grundlaget, ikke en generel påstand om alle værter og eksterne tjenester.

- [Versionsstyring](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  Hver moderne anmodning indeholder protokolmetadata; der er intet `initialize`
  håndtryk. Servere implementerer `server/discover`, som klienter kan bruge til at
  finde understøttede versioner og funktioner.
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  anmodninger bruger POST, versions- og metodeheadere samt tilsvarende anmodningsmetadata.
  `tools/call` kræver også `Mcp-Name`. Protokolsessioner og den gamle GET SSE-
  strøm er fjernet. Et svar på en anmodning kan stadig være en SSE-strøm.
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  En lokal underproces kommunikerer via stdin og stdout. Valg af stdio
  vælger ikke i sig selv den moderne protokol.

Den ældre **SSE-** transportmulighed er ikke det samme som et SSE-svar på en
Streamable HTTP-anmodning. Brug den kun, når du bevidst opretter forbindelse til en ældre
tjeneste med en kompatibel klient. Registrer enhver ældre forbindelse som ældre,
ikke som bevis på moderne kompatibilitet.

Lommeregnerens selvstændige test kontrollerer moderne registrering og kald; den
beviser ikke, hvilken revision appen valgte. For din egen forbindelse skal du notere værtens
build, serverversion, transport, observeret protokolrevision, værktøjsargumenter
og resultat eller fejl. SDK-versioner og en grøn forbindelsesindikator er ikke
bevis for, hvad der skete på ledningen.

## Fejlfinding

| Symptom | Hvad du skal kontrollere |
| --- | --- |
| Microsoft Learn vises ikke | Tilføj den som en brugerdefineret HTTP-server med URL'en ovenfor; kontrollér organisationens politik og netværksadgang. |
| Lommeregneren starter ikke | Kontrollér de absolutte stier til Python og scriptet, den valgte stdio-transport, og om afhængighederne er installeret i det pågældende Python-miljø. Kør pytest-kommandoen igen. |
| Lommeregnerens test får timeout på `server/discover` | Kontrollér dine Python- og SDK-versioner, og gentag testen. Testen starter serveren med `-u`; hvis det stadig mislykkes, skal du notere fejlen i stedet for at antage, at forbindelsen virker. |
| Appens forbindelse til lommeregneren får timeout | Kontrollér, at `-u` står før scriptstien i appens serverargumenter. Hvis forbindelsen stadig mislykkes, skal du undersøge serverstatussen og fejlen. |
| Værktøjet er ikke tilgængeligt i chatten | Kontrollér serverstatussen og de aktiverede værktøjer under **Installeret**, og gennemgå derefter eventuelle tilladelsesprompter eller fejl. Bekræft, at chatten bruger det miljø, hvor serveren er tilgængelig. |
| Et svar indeholder intet værktøjskald | Bed udtrykkeligt om det navngivne værktøj, og undersøg kaldet. Betragt ikke et svar uden værktøjskald som en vellykket forbindelse. |
| Division med nul returnerer en fejl | Det er forventet: eksemplet afviser en divisor på nul. Prøv en divisor, der ikke er nul, for at få et vellykket resultat. |

Deaktivér ikke TLS-verifikation, og del ikke legitimationsoplysninger for at omgå en fejl.

## Oversigt

Du har lært at konfigurere en hostet HTTP-server og en lokal stdio-server
og derefter skelne mellem et faktisk værktøjskald og et ubekræftet svar. Hold
godkendelse, værktøjstilladelser og protokolkompatibilitet adskilt, når du
opretter forbindelse til dine egne tjenester.

Som en sidste kontrol skal du forklare, hvorfor et vellykket `add` resultat ikke beviser, at appen
brugte `2026-07-28`: en kompatibel ældre forbindelse kunne give det samme resultat.
Når du er færdig, skal du deaktivere eller fjerne lommeregnerserveren under **Tilpas** >
**Installeret** hvis du ikke længere har brug for den.

Gå tilbage til [moduloversigten](../README.md#finish-the-journey) for at vælge et
næste projekt eller dele det, du har lært.

## Flere ressourcer

- [Tilpas GitHub Copilot-appen](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [Reference til appens lagerkonfiguration](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  Bruger `.github/github-app.yml` til appens lagerindstillinger; antag ikke, at det er et
  konfigurationsskema for en MCP-server.
- [Microsoft Learn MCP-server](https://learn.microsoft.com/en-us/training/support/mcp)
- [MCP-fællesskabets kommunikationskanaler](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->