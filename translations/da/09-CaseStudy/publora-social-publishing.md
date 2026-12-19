# Casestudie: Publicering på sociale netværk fra en agent med en fjern-MCP-server

> **Ansvarsfraskrivelse:** Flere tjenester og open source-projekter kan publicere på sociale netværk, og et team kan også integrere hvert netværks API direkte. Scenariet nedenfor er et gennemarbejdet eksempel på, hvordan en **fjern-MCP-server med skriveadgang** kan designes og bruges. Publora er en kommerciel tjeneste med et gratis niveau; mønstrene, der beskrives her, gælder for enhver MCP-server, der udfører irreversible handlinger på en brugers vegne.

## Oversigt

Denne lektion er baseret på [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mellemniveau. **Varighed:** 20–40 minutter, eksklusive kontooprettelse.
Gennemfør [dokumentationscasen](./docs-mcp/README.md) og gennemgå
[sikkerheden](../02-Security/README.md). Dette er en skrivebordsøvelse; den
kræver ikke en Publora-konto eller adgang til et socialt netværk.

Et *værktøj med skriveadgang* ændrer data eller udfører en ekstern handling. Et udkast er
ikke det samme som en håndhævet godkendelsesbarriere. *Idempotens* betyder, at gentagelse af
den samme anmodning kun har den tilsigtede effekt én gang i henhold til en dokumenteret aftale.
OAuth er en måde, hvorpå en bruger kan give en applikation begrænset adgang uden at
dele en adgangskode. PKCE (Proof Key for Code Exchange) hjælper med at beskytte en OAuth-
autorisationskode mod opsnapning.

## Læringsmål

- Skeln mellem et udkast og en godkendelsesgrænse, der håndhæves af serveren.
- Identificér sikker adfærd, når udfaldet af en publiceringsanmodning er usikkert.

Nedenstående produktfunktioner er baseret på leverandørens
[README ved revision baa17aa7](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
Kildesnapshot'et og den hostede tjeneste er forskellige. Den hostede protokols, publicerings-,
genforsøgs- og testadfærd er ikke blevet verificeret her; ingen af
versionerne er her bekræftet som en MCP 2026-07-28-implementering.

En agent kan udarbejde et opslag til flere netværk, som hver har deres eget API og
medieregler. Et publiceringsværktøj kan udføre næste trin, men et fejlagtigt kald
kan gøre indhold offentligt. Denne case fokuserer på sikkerhedsforanstaltninger for denne skrivehandling.

## Scenarie

Et lille team for udviklerrelationer udarbejder opslag i en agent (Claude, VS Code, Cursor — klienten er underordnet). De ønsker, at agenten skal kunne:

- se, hvilke sociale konti teamet har tilsluttet,
- udarbejde et opslag og gemme det som et udkast, som et menneske kan godkende,
- vedhæfte et billede,
- planlægge publicering på flere netværk på et valgt tidspunkt
- og senere rapportere om opslagets resultater.

Det afgørende er, at de ønsker, at agenten skal være *ude af stand* til at publicere ved et uheld, mens de stadig eksperimenterer.

## Anvendte værktøjer

- [Publora MCP Server](https://github.com/publora/mcp-server) — leverandøren
  dokumenterer en hostet Streamable HTTP-tjeneste med værktøjer til publicering, planlægning,
  medier og konti. Den aktuelle README angiver, at LinkedIn-analyse
  er tilgængelig via dens REST API, **ikke** via hostet MCP. Registerfortegnelser og
  værktøjsnavne er ikke dokumentation for protokoloverensstemmelse eller sikker autorisation.

## Konceptuelt workflow

Nedenstående rækkefølge beskriver et tilsigtet workflow, ikke en verificeret hostet
afvikling. Kontrollér de aktuelle værktøjsskemaer og tilladelser, før du stoler på
en handling. Til denne lektion skal du ikke tilslutte en konto eller publicere et opslag.

1. **Tilslut serveren.** Leverandøren dokumenterer browserbaseret login for understøttede
   OAuth-klienter og API-nøgler til andre miljøer. Headless-afvikling betyder ikke i sig selv, at
   OAuth ikke understøttes. Kontrollér klientens og
   serverens faktiske funktioner; hold legitimationsoplysninger ude af indstillinger, der indsendes til versionsstyring.
2. **Vis forbindelser.** Agenten kalder `list_connections` og modtager de tilsluttede konti med deres identifikatorer.
3. **Udarbejd udkast.** Agenten kalder `create_post` *uden* et planlagt tidspunkt. Opslaget gemmes som et udkast — intet publiceres.
4. **Vedhæft medier.** Offentlige billed-URL'er sendes i samme kald; serveren henter og validerer dem.
5. **Planlæg.** Efter et menneske har godkendt det, `update_post` angives status som planlagt med et ISO 8601-tidspunkt.
6. **Mål.** Find de tilgængelige værktøjer til statistik for dit netværk.
   Leverandøren dokumenterer `post_stats` til understøttede Mastodon- og Bluesky-konti;
   brug dokumentationen til dens REST API for LinkedIn-analyse i stedet for at antage,
   at det ældre `linkedin_post_stats` MCP-værktøj stadig findes på den hostede tjeneste.

## Eksempel på prompt

```text
Which social accounts do I have connected?
Draft a post announcing our new changelog page, attach the screenshot at
https://example.com/changelog.png, and keep it as a draft — do not publish it.
Once I approve, schedule it to LinkedIn and Bluesky for tomorrow at 09:00 UTC.
```

## Mermaid-flowdiagram

```mermaid
flowchart TD
    A[User prompt in an MCP client] --> B[Client authenticates with the server]
    B --> C[list_connections]
    C --> D{Target networks connected?}
    D -- No --> E[Agent reports which ones are missing]
    D -- Yes --> F[create_post without scheduledTime -> draft]
    F --> G[Human reviews the draft]
    G -- Approved --> H[update_post: status=scheduled]
    G -- Rejected --> I[Stop without scheduling]
    H --> J[Server publishes at the scheduled time]
    J --> K[Use supported statistics tool or documented REST API]
```

## Teknisk implementering

Lektionerne nedenfor er designkrav, som skal evalueres i en integration
med skriveadgang, ikke påstande om, at uafprøvet leverandøradfærd er blevet verificeret.

### Åben discovery, autentificeret afvikling

En implementering kan gøre værktøjsskemaer offentlige, men kræve autorisation
for afvikling, eller den kan beskytte begge dele. Antag ikke, at Publora tillader
anonym adgang `tools/list`: det offentliggjorte kildesnapshot kontrollerer en API-nøgle, før
MCP-anmodninger behandles
([kilde](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

For en implementering af den aktuelle protokol skal du bruge metadata for hver anmodning og
`server/discover`, ikke et `initialize` håndtryk. For OAuth-beskyttede handlinger skal du
følge den aktuelle specifikations krav til `401` udfordring, metadata for beskyttede ressourcer
og discovery af autorisationsserveren. Åben discovery er et valg ved implementering
— ikke en tilladelse til at kalde et værktøj.

### Registrering: dynamisk klientregistrering og hvad der erstatter den

Leverandøren dokumenterer browserbaseret OAuth-login, men hostede metadata, PKCE,
adfærd for opdateringstokens og registreringsmekanismer er ikke blevet verificeret her.
Undersøg de faktiske metadata for beskyttede ressourcer og den tilknyttede
autorisationsserver, før du vælger et registreringsflow.

Dynamisk klientregistrering (DCR) giver en klient mulighed for at registrere sig hos en autorisations-
server. I MCP 2026-07-28 skal det betragtes som forældet kompatibilitetsadfærd.
Det anbefalede alternativ er et Client ID Metadata Document (CIMD): klienten
hoster sine metadata på en HTTPS-URL, der bruges som dens `client_id`. Forhåndsregistrering
understøttes også. Klienter validerer autorisationssvarenes udsteder, bruger PKCE
og anmoder om tokens til den tilsigtede ressource. Kontrollér den faktiske server, før
du antager, at den understøtter CIMD.

### Værktøjsannoteringer er ikke pynt

Giv værktøjer nyttige titler og relevante tip i din implementering:
`readOnlyHint`, `destructiveHint`, `idempotentHint`, og `openWorldHint`.

Klienter kan bruge disse tip, når de præsenterer valgmuligheder for bekræftelse. De er
utroværdige tip, ikke håndhævelse af autorisation eller godkendelse; en server skal håndhæve
sine egne regler. Kontrollér de aktuelle krav til gennemgang i hver connector-mappe
i stedet for at antage, at der gælder en universel politik.

### Gør det umuligt at opdigte identifikatorer

Kopiér platformens identifikatorer fra `list_connections` i stedet for at gætte dem.
Validér disse identifikatorer og deres ejerskab på din server, før du ændrer
eller publicerer et opslag. Afvisningsadfærd på leverandørsiden er ikke blevet verificeret her.

Afvis ukendte eller uautoriserede identifikatorer i stedet for at handle på en gættet værdi.

### Fejl før publicering med en brugbar besked

Nogle netværk kræver medier. Validér platformspecifikke krav før
planlægning, og returnér en fejl, der angiver det manglende krav.

For eksempel er "Instagram kræver medier — vedhæft et billede eller en video" mere
handlingsanvisende end en generisk `400` fejl.

### Gør genforsøg sikre

Antag ikke, at `create_post` eller `update_post` accepterer eller håndhæver en
idempotensnøgle: deres adfærd på den hostede tjeneste er ikke blevet verificeret. Find de aktuelle
skemaer, og læs udbyderens aftale om genforsøg. Hvis et timeout gør udfaldet af en publicering
usikkert, skal du undersøge det eksisterende opslag, før du prøver igen, i stedet for at oprette
endnu et.

For en server, du selv kontrollerer, skal du acceptere en idempotensnøgle, knytte den til kalderen og
anmodningen, afvise modstridende genbrug og gengive det registrerede udfald ved identiske
genforsøg. Test dubletter og samtidige anmodninger med en indsprøjtet publicerings
udbyder, før du stoler på denne garanti.

### Giv mulighed for at teste, uden at noget publiceres

Brug en sandkasse, der er dokumenteret af udbyderen, eller en indsprøjtet publiceringsfunktion, når du tester skrive
stier. En opdigtet målstreng er ikke en sikkerhedsgrænse; antag ikke, at den
forhindrer publicering.

For en server, du selv kontrollerer, skal du holde testlegitimationsoplysninger og mål adskilt fra
produktion, teste godkendelse og håndtering af dublerede anmodninger og sikre, at
publiceringsfunktionen ikke modtog nogen anmodning til en rigtig konto. Kør ikke ændrende sonderinger blot
for at finde ud af, om der findes en udokumenteret handling uden effekt.

## Øv dig, og kontrollér

Brug scenariet ovenfor til at skrive et forslag i tre trin: vis udkastet og
destinationen til et menneske, registrér godkendelsen, og planlæg derefter det godkendte indhold.
Forestil dig nu, at kaldet til planlægning får timeout. Send ikke blindt endnu en skriveanmodning:
undersøg først det eksisterende opslag og udbyderens aftale om genforsøg. En prompt
håndhæver ikke i sig selv godkendelse; et politiklag eller separate legitimationsoplysninger skal
håndhæve den.

Hvis en skrivebeskyttet discovery-anmodning mislykkes, skal du kontrollere udbyderens dokumentation for autentificering og
protokol. Undersøg ikke tilladelser ved at publicere på en rigtig
konto. Uden en dokumenteret sandkasse skal du holde dig til denne skrivebordsøvelse.

## Opsummering

- Publiceringstrinnet blev flyttet fra en browser til den samme samtale, hvor indholdet skrives, og en vane med først at udarbejde et udkast holder et menneske inde over processen. Vær præcis om, hvad det betyder: Et udkast er en konvention, ikke en grænse. De samme legitimationsoplysninger kan planlægge eller publicere, så alle, der har brug for en reel godkendelsesbarriere, skal håndhæve den uden for værktøjsfladen — med separate legitimationsoplysninger eller et politiklag foran serveren.
- Forskellene mellem netværk — krav til medier, trådstruktur og styring af svar — håndteres én gang på serveren i stedet for i hver agent, der bruger den.
- Leverandøren dokumenterer integrationer med flere klienter. Om en bestemt
  integration understøtter discovery af den aktuelle protokol eller CIMD, skal kontrolleres
  uafhængigt; ingen af delene blev verificeret her.

## Referencer

- [Publora MCP Server (kilde)](https://github.com/publora/mcp-server)
- [Publoras API- og MCP-dokumentation](https://docs.publora.com)
- [MCP-registerpost: `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [MCP-specifikationen — autorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP-specifikationen — værktøjer og annoteringer](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## Hvad nu?

- Forrige valgfrie case: [API-administration](./apimsample.md)
- Tilbage til: [Oversigt over casestudier](./README.md)
- Efter casene: [Avancerede emner](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->