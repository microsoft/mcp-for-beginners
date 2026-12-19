# Beregner til indholdssikkerhed

Denne lektion retter sig mod [MCP-specifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Brug Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2 og
LangChain4j 1.24.1. MCP-klienten vælger eksplicit `2026-07-28`, uden
ældre reservefunktion.

Dette er en avanceret, valgfri del af
[lektionen om praktisk implementering](../../../README.md), som anslås at tage 60–120
minutter, eksklusive opsætning, downloads og klargøring af cloudressourcer. Du bør være
fortrolig med Java, med at køre en HTTP MCP-server og med miljøvariabler.
Offline-testene kræver ingen Azure-ressourcer; webøvelsen kræver en modelinstallation i Microsoft
Foundry, en Azure Content Safety-ressource og en kørende
beregnerserver. Cloudtjenester kan medføre omkostninger.

Du følger en prompt gennem screening, en model og et beregner-værktøj og
finder ud af, hvilke kontroller der ikke erstatter godkendelse eller autorisation.
LangChain4j er et Java-bibliotek, der forbinder modellen med MCP-klienten. Et
endepunkt er den adresse, programmet bruger til at nå en tjeneste. En model
installation er en model, der er gjort tilgængelig på et tjenesteendepunkt.

## Systemarkitektur

Dette projekt demonstrerer en webapplikation, der bruger indholdssikkerhedskontrol, før den sender brugerens prompts til en beregnertjeneste via Model Context Protocol (MCP).

![Sekvensdiagram, der viser screening af prompts, beregnerkald og screening af svar.](../../../../../../translated_images/da/plant.b079fed84e945b7c.webp)

Trinnet »Vis advarsel« i diagrammet er ufuldstændigt for et usikkert svar:
den viste sikkerhedsanalyse indeholder også teksten fra det markerede svar.

### Sådan fungerer det

1. **Brugerinput**: Brugeren indtaster en beregningsprompt i webgrænsefladen
2. **Screening af indholdssikkerhed (input)**: Prompten analyseres af Azure Content Safety API
3. **Sikkerhedsbeslutning (input)**:
   - Hvis indholdet er sikkert (alvorlighed < 2 i alle kategorier), sendes det videre til beregneren
   - Hvis indholdet markeres som potentielt skadeligt, stoppes processen, og der vises en advarsel
4. **Beregnerintegration**: Sikkert indhold behandles af LangChain4j, som kommunikerer med MCP-beregnerserveren
5. **Screening af indholdssikkerhed (output)**: Bottens svar analyseres af Azure Content Safety API
6. **Sikkerhedsbeslutning (output)**:
   - Hvis bottens svar er sikkert, vises det til brugeren
   - Hvis bottens svar markeres som potentielt skadeligt, viser svarfeltet
     en advarsel, men den viste sikkerhedsanalyse indeholder stadig teksten fra det
     markerede svar
7. **Svar**: Resultater (hvis det er sikkert) vises til brugeren sammen med begge sikkerhedsanalyser

## Brug Model Context Protocol med beregnertjenester

Dette projekt demonstrerer, hvordan man bruger Model Context Protocol (MCP) til at kalde MCP-beregnertjenester fra LangChain4j. Implementeringen bruger en lokal MCP-server, der kører på port 8080, til at levere beregnerfunktioner.

### Konfigurer Azure Content Safety

Før du bruger funktionerne til indholdssikkerhed, skal du oprette en Azure Content Safety-tjenesteressource:

1. Log på [Azure Portal](https://portal.azure.com)
2. Klik på »Opret en ressource«, og søg efter »Content Safety«
3. Vælg »Content Safety«, og klik på »Opret«
4. Angiv et entydigt navn til din ressource
5. Vælg dit abonnement og din ressourcegruppe (eller opret en ny)
6. Vælg et understøttet område (se [Tilgængelige områder](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) for detaljer)
7. Vælg et passende prisniveau
8. Klik på »Opret« for at udrulle ressourcen
9. Når udrulningen er fuldført, skal du klikke på »Gå til ressource«
10. Vælg »Nøgler og slutpunkt« under »Ressourceadministration« i venstre rude
11. Kopiér en af nøglerne og slutpunkts-URL'en til brug i næste trin

### Konfigurer miljøvariabler

Angiv Microsoft Foundry-modelslutpunktet, API-nøglen og dit eksisterende
installationsnavn i den terminal, hvor appen startes. Følgende
eksempel er til PowerShell; erstat pladsholderne lokalt, og læg aldrig nøgler ind i versionsstyring:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

I en POSIX-shell skal du bruge `export` i stedet:

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

Angiv følgende for funktionerne til indholdssikkerhed:
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

Programmet kræver gyldige legitimationsoplysninger. Hvis indstillingerne for Content Safety mangler,
bruges pladsholderværdier, som ikke godkendes; et manglende
modelslutpunkt forhindrer også opstart. Indsæt ikke hemmeligheder i prompts, og
del ikke terminaloutput, der indeholder dem.

### Start MCP-beregnerserveren

Følg vejledningen i en separat terminal for
[Java-beregnerserveren](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
for at bygge og køre serveren på localhost:8080. Lad den køre, mens du bruger
appen. Klienten opretter forbindelse via `http://127.0.0.1:8080/mcp` Streamable
HTTP.

## Projektbeskrivelse

Dette projekt demonstrerer integrationen af Model Context Protocol (MCP) med LangChain4j til at kalde beregnertjenester. Vigtige funktioner omfatter:

- Brug af MCP til at oprette forbindelse til en beregnertjeneste for grundlæggende matematiske operationer
- Indholdssikkerhedskontrol i to lag af både brugerprompts og botbesvarelser
- Integration med en udrullet Microsoft Foundry-model via LangChain4j
- Brug af Streamable HTTP-transporten til MCP (LangChain4j `StreamableHttpMcpTransport`)
- Bygget med Java 25 LTS, Spring Boot 4.1.2 og LangChain4j 1.24.1

## Byg og test

```powershell
mvn clean verify
```

Kør dette fra `04-PracticalImplementation/samples/java/containerapp` og
forvent Maven's `BUILD SUCCESS`. Hvis Maven eller Java ikke findes, skal du kontrollere de
installerede versioner og terminalen `PATH`; hvis download af afhængigheder mislykkes, skal du kontrollere
forbindelsen til pakkeregistret og prøve igen, når fejlen er diagnosticeret.

Offline-testene starter en lokal testserver og kontrollerer, at MCP-klienten kan
finde, vise og kalde værktøjer med den krævede version og HTTP-headere.
Andre test erstatter model- og Content Safety-tjenesterne med testdubletter,
så de kan kontrollere input- og outputscreening uden Azure. Beregnerens
værktøjsliste er fast; klienten abonnerer ikke på ændringer af værktøjslisten.

Microsoft Entra ID er Microsofts tjeneste til identitets- og adgangsstyring.
Kald til Content Safety, Microsoft Foundry-modeller, Entra ID og Azure
udrulning kræver separate legitimationsoplysninger og skal kontrolleres særskilt.
Webapplikationen lytter som standard på `127.0.0.1` ; gennemgå godkendelse og
HTTP-beskyttelse, før du gør den tilgængelig uden for din egen maskine.

## Integration med Content Safety

Projektet screener både brugerinput og systemsvar:

1. **Inputscreening**: Alle brugerprompts analyseres for skadelige indholdskategorier såsom hadefuld tale, vold, selvskade og seksuelt indhold, før de behandles.

2. **Outputscreening**: Systemet kontrollerer genererede svar gennem de
   samme indholdssikkerhedsfiltre. Analysen viser den kontrollerede tekst,
   herunder markerede svar.

Screening mindsker risikoen, men garanterer ikke, at alt skadeligt indhold
opdages. Gennemgå tjenestens kategorier og tærskelværdier i forhold til dit anvendelsesformål.

## Webklient

Programmet indeholder en brugervenlig webgrænseflade, der gør det muligt for brugerne at interagere med systemet Beregner til indholdssikkerhed:

### Webgrænsefladens funktioner

- Enkel og intuitiv formular til indtastning af beregningsprompts
- Validering af indholdssikkerhed i to lag (input og output)
- Feedback i realtid om promptens og svarets sikkerhed
- Farvekodede sikkerhedsindikatorer, der er nemme at fortolke
- Enkel, responsiv udformning, der fungerer på forskellige enheder
- Eksempler på sikre prompts, der hjælper brugerne

### Brug webklienten

1. Start programmet:
   ```sh
   mvn spring-boot:run
   ```

2. Åbn din browser, og gå til `http://localhost:8087`

3. Indtast en beregningsprompt i tekstfeltet (f.eks. »Beregn summen af 24,5 og 17,3«)

4. Klik på »Send« for at behandle din anmodning

5. Se resultaterne, som omfatter:
   - Indholdssikkerhedsanalyse af din prompt
   - Det beregnede resultat (hvis prompten var sikker)
   - Indholdssikkerhedsanalyse af bottens svar
   - Eventuelle sikkerhedsadvarsler, hvis input eller output blev markeret

Eksemplet ovenfor bør give et resultat på `41.8`
og begge sikkerhedsanalyser. Modellens formulering kan variere. Hvis opstarten mislykkes,
skal du kontrollere miljøvariablerne og bekræfte, at beregneren lytter på
port 8080. Hvis screening eller modelkald mislykkes, skal du kontrollere det relevante slutpunkt,
installationen, legitimationsoplysningerne og tjenesteadgangen; offentliggør ikke legitimationsoplysninger, når du
deler fejl. Tryk på Ctrl+C i hver terminal for at stoppe begge lokale processer.
Slet eventuelle cloudressourcer, der kun blev oprettet til denne øvelse, når du er færdig.

## Kontrollér og fortsæt

**Kontrollér:** Betyder det, at det genererede svar er sikkert, når inputscreeningen godkender det,
eller at brugeren har tilladelse til at kalde et værktøj? Nej. Appen screener
svaret særskilt, og screening giver ikke tilladelse eller garanterer
sikkerhed.

Appen screener prompten, kalder modellen og beregneren for godkendt input
og screener svaret. Eksemplet er en lokal demonstration, ikke en
sikkerhedsgrænse til produktionsbrug.
Vend tilbage til [lektionsøvelsen](../../../README.md#exercise) eller fortsæt til
[bedste praksis](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->