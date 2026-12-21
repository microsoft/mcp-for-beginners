# Scenarie 3: Dokumentation i editoren med MCP-server i VS Code

Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Denne valgfrie gren af [dokumentationscasen](../../README.md) er
på mellemniveau og passer inden for det anslåede tidsforbrug på 45–90 minutter, eksklusive opsætning.
Gennemfør først den lokale Python-søgning. Du skal bruge VS Code, adgang til GitHub Copilot
en internetforbindelse og et arbejdsområde, hvor du kan oprette en
workspace-root `.mcp.json`. Den oprindelige Copilot-konfiguration vælger en ekstern
server; den installerer ikke serveren lokalt.

## Oversigt

**Kompatibilitetsbemærkning (3. december 2026):** Det offentlige Learn-slutpunkt afviste
moderne `server/discover` i en direkte SDK-test. De
[Python-scenarier](../python/README.md) indeholder en fungerende lokal MCP 2026-07-28
demo og en tydeligt markeret ekstern øvelse med den ældre version. VS Code vælger sin
egen kompatible revision; denne konfiguration gennemtvinger ikke understøttelse af den moderne version.
Brug Copilots oprindelige `mcpServers` konfiguration til nye opsætninger. Den ældre
`.vscode/mcp.json` fil bruger et editoradministreret `servers` format af hensyn til kompatibilitet med Local
harness; brug den ikke til nye Copilot-konfigurationer. GUI-trinnene
er ikke blevet testet her, og skærmbillederne viser et tidligere opsætningsforløb.

I dette scenarie lærer du, hvordan du integrerer Microsoft Learn Docs direkte i dit Visual Studio Code-miljø ved hjælp af MCP-serveren. I stedet for hele tiden at skifte mellem browserfaner for at søge efter dokumentation kan du få adgang til, søge i og henvise til officiel dokumentation direkte i editoren. Denne fremgangsmåde strømliner din arbejdsgang, hjælper dig med at holde fokus og muliggør problemfri integration med værktøjer som GitHub Copilot.

- Søg i og læs dokumentation i VS Code uden at forlade dit kodemiljø.
- Henvis til dokumentation, og indsæt links direkte i din README eller dine kursusfiler.
- Brug GitHub Copilot og MCP sammen for at få en problemfri, AI-drevet dokumentationsarbejdsgang.

## Læringsmål

Når du har gennemført dette kapitel, vil du forstå, hvordan du konfigurerer og bruger MCP-serveren i VS Code for at forbedre din dokumentations- og udviklingsarbejdsgang. Du vil kunne:

- Konfigurere dit arbejdsområde til at bruge MCP-serveren til opslag i dokumentation.
- Søge i og indsætte dokumentation direkte fra VS Code.
- Kombinere GitHub Copilots og MCP's styrker for at få en mere produktiv, AI-forstærket arbejdsgang.

Disse færdigheder hjælper dig med at holde fokus, forbedre dokumentationskvaliteten og øge din produktivitet som udvikler eller teknisk skribent.

## Løsning

For at få adgang til dokumentation i editoren skal du følge en række trin, der integrerer MCP-serveren med VS Code og GitHub Copilot. Denne løsning er ideel for kursusforfattere, dokumentationsskribenter og udviklere, der vil bevare fokus i editoren, mens de arbejder med dokumentation og Copilot.

- Tilføj hurtigt referencelinks til en README, mens du skriver et kursus eller projektdokumentation.
- Brug Copilot til at generere kode og MCP til øjeblikkeligt at finde og citere relevant dokumentation.
- Bevar fokus i editoren, og øg produktiviteten.

### Trinvis vejledning

Følg disse trin for at komme i gang. Gennemgå en server og dens tilladelser, før du
aktiverer dens værktøjer; betragt returneret dokumentation som data, ikke som instruktioner.

1. **Tilføj den oprindelige Copilot-konfiguration:**
   Opret `.mcp.json` i projektroden, og tilføj følgende konfiguration,
   eller brug **MCP: Add Server** i VS Code, og vælg **Copilot Global**:
   ```json
   {
     "mcpServers": {
       "LearnDocsMCP": {
         "type": "http",
         "url": "https://learn.microsoft.com/api/mcp"
       }
     }
   }
   ```
   Denne konfiguration fortæller Copilot, hvordan den opretter forbindelse til
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   Den medfølgende [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) bruger det editoradministrerede `servers`
   skema udelukkende af hensyn til eksisterende kompatibilitet med Local-harness. Kopiér det ikke som den
   oprindelige workspace-root `.mcp.json`; brug i stedet eksemplet ovenfor.
   
   ![Tidligere editoradministreret opsætning, der viser en mcp.json-fil i mappen .vscode](../../../../../../translated_images/da/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **Åbn GitHub Copilot Chat-panelet:**
   Hvis du ikke allerede har installeret GitHub Copilot-udvidelsen, skal du gå til visningen Udvidelser i VS Code og installere den. Du kan hente den direkte fra [Visual Studio Code Marketplace](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat). Åbn derefter Copilot Chat-panelet fra sidepanelet.

   ![Trin 2: Åbn Copilot Chat-panelet](../../../../../../translated_images/da/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **Aktivér agenttilstand, og kontrollér værktøjerne:**
   Aktivér agenttilstand i Copilot Chat-panelet.

   ![Trin 3: Aktivér agenttilstand, og kontrollér værktøjerne](../../../../../../translated_images/da/step3-agent-mode.cdc32520fd7dd1d1.webp)

   Når du har aktiveret agenttilstand, skal du kontrollere, at MCP-serverens dokumentsøgnings
   værktøj er tilgængeligt. Kør derefter en skrivebeskyttet søgning, og undersøg resultatet:
   bekræft, at kaldet lykkes. Kontrollér den forhandlede protokolversion, hvis
   din klient rapporterer den; ellers skal versionen betragtes som ukendt.
   
   ![Trin 3: Kontrollér MCP-serverens værktøj](../../../../../../translated_images/da/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **Start en ny chat, og giv agenten en prompt:**
   Åbn en ny chat i Copilot Chat-panelet. Du kan nu give agenten prompts med dine dokumentationsforespørgsler. Agenten bruger MCP-serveren til at hente og vise relevant Microsoft Learn-dokumentation direkte i din editor.

   - *"Jeg prøver at skrive en studieplan for emne X. Jeg vil studere det i 8 uger; foreslå indhold, jeg kan arbejde med i hver uge."*

   ![Trin 4: Giv agenten en prompt i chatten](../../../../../../translated_images/da/step4-prompt-chat.12187bb001605efc.webp)

5. **Kontrollér svaret:** Spørg: "Find oversigten over Azure Functions i Microsoft
   Learn." Hvis værktøjskaldet lykkes, kan du forvente dokumentationslinks og et resumé;
   åbn linkene for at kontrollere, om de er relevante. Hvilke værktøjer der er tilgængelige, og de præcise resultater
   afhænger af tjenesten og din editorversion.
   
### Eksempelforespørgsler

Her er nogle eksempler på forespørgsler, du kan prøve. De viser, hvordan MCP-serveren og Copilot kan arbejde sammen om at levere øjeblikkelig, kontekstbevidst dokumentation og referencer uden at forlade VS Code:

- "Vis mig, hvordan jeg bruger Azure Functions-triggere."
- "Indsæt et link til den officielle dokumentation for Azure Key Vault."
- "Hvad er de bedste fremgangsmåder til at beskytte Azure-ressourcer?"
- "Find en introduktionsvejledning til Azure AI-tjenester."

## Fejlfinding

Hvis serveren ikke vises på listen, skal du kontrollere arbejdsområdets filsti og JSON i forhold til
[VS Codes vejledning til MCP-konfiguration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Hvis et værktøj på listen mislykkes, skal du kontrollere netværksadgangen og serverens aktuelle
kompatibilitet. Gå ikke ud fra, at en konfigureret server har accepteret et værktøjskald.
Hvis du vil bruge et fungerende lokalt alternativ, skal du vende tilbage til
[Python-løsningen](../python/README.md#troubleshooting).

## Kontrol og opsummering

Kan du forklare, hvorfor en konfigurationsfil alene ikke beviser kompatibilitet?
Den angiver en adresse; kun en vellykket anmodning beviser, at den
valgte klient og server kan kommunikere. Kontrollér de tilknyttede kilder, før du bruger
svaret, og vend derefter tilbage til [casestudiet](../../README.md#check-your-understanding)
eller vælg en anden case fra [oversigten](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->