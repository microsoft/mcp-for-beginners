# Casestudie: Publisering på sosiale nettverk fra en agent med en ekstern MCP-server

> **Ansvarsfraskrivelse:** Flere tjenester og åpen kildekode-prosjekter kan publisere på sosiale nettverk, og et team kan også integrere hvert nettverks API direkte. Scenarioet nedenfor er gitt som et gjennomarbeidet eksempel på hvordan en **ekstern MCP-server med skrivetilgang** kan utformes og brukes. Publora er en kommersiell tjeneste med et gratisnivå; mønstrene som beskrives her, gjelder for enhver MCP-server som utfører irreversible handlinger på vegne av en bruker.

## Oversikt

Denne leksjonen tar sikte på [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Middels. **Tid:** 20–40 minutter, uten kontooppsett.
Fullfør [dokumentasjonscaset](./docs-mcp/README.md) og gjennomgå
[sikkerheten](../02-Security/README.md). Dette er en papirbasert øvelse; den
krever ikke en Publora-konto eller tilgang til et sosialt nettverk.

Et *skrivekapabelt* verktøy endrer data eller utfører en ekstern handling. Et utkast er
ikke det samme som en godkjenningsgrense håndhevet av serveren. *Idempotens* betyr at gjentakelse av
samme forespørsel bare får den tilsiktede virkningen én gang, i henhold til en dokumentert kontrakt.
OAuth er en måte for en bruker å gi et program begrenset tilgang uten å
dele et passord. PKCE (Proof Key for Code Exchange (bevisnøkkel for kodeutveksling)) bidrar til å beskytte en OAuth-
autorisasjonskode mot avskjæring.

## Læringsmål

- Skille mellom et utkast og en godkjenningsgrense håndhevet av serveren.
- Identifisere trygg atferd når utfallet av en publiseringsforespørsel er usikkert.

Produktfunksjonene nedenfor er hentet fra leverandørens
[README ved revisjon baa17aa7](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
Kildeøyeblikksbildet og den driftede tjenesten er forskjellige. Protokoll-, publiserings-,
retry- og testatferd i den driftede tjenesten er ikke verifisert her; det er heller ikke bekreftet at noen av
versjonene er en MCP 2026-07-28-implementering.

En agent kan lage et utkast til et innlegg for flere nettverk, som alle har sine egne API-er og
medieregler. Et publiseringsverktøy kan utføre neste trinn, men et feilaktig kall
kan gjøre innhold offentlig. Dette caset fokuserer på sikkerhetstiltak for denne skrivehandlingen.

## Scenario

Et lite team for utviklerrelasjoner lager utkast til innlegg i en agent (Claude, VS Code, Cursor – klienten spiller ingen rolle). De vil at agenten skal:

- se hvilke sosiale kontoer teamet har koblet til,
- lage et innlegg og beholde det som utkast slik at et menneske kan godkjenne det,
- legge ved et bilde,
- planlegge publisering til flere nettverk på et valgt tidspunkt,
- og senere rapportere om resultatene.

Avgjørende nok vil de at agenten skal være *ute av stand* til å publisere ved et uhell mens de fortsatt eksperimenterer.

## Verktøy som brukes

- [Publora MCP Server](https://github.com/publora/mcp-server) — leverandøren
  dokumenterer en driftet Streamable HTTP-tjeneste med verktøy for publisering, planlegging,
  medier og kontoer. Den gjeldende README-filen sier at LinkedIn-analyse
  er tilgjengelig via REST API-et, **ikke** via driftet MCP. Registeroppføringer og
  verktøynavn er ikke bevis på protokollsamsvar eller sikker autorisering.

## Konseptuell arbeidsflyt

Sekvensen nedenfor beskriver en tiltenkt arbeidsflyt, ikke en verifisert driftet
kjøring. Sjekk gjeldende verktøyskjemaer og tillatelser før du stoler på
noen operasjon. For denne leksjonen skal du ikke koble til en konto eller publisere et innlegg.

1. **Koble til serveren.** Leverandøren dokumenterer nettleserpålogging for støttede
   OAuth-klienter og API-nøkler for andre miljøer. Hodeløs kjøring betyr
   ikke i seg selv at OAuth ikke støttes. Kontroller klientens og
   serverens faktiske funksjoner; hold legitimasjon utenfor innsendt konfigurasjon.
2. **List opp tilkoblinger.** Agenten kaller `list_connections` og mottar de tilkoblede kontoene med identifikatorene deres.
3. **Lag utkast.** Agenten kaller `create_post` *uten* et planlagt tidspunkt. Innlegget lagres som et utkast – ingenting publiseres.
4. **Legg ved medier.** Offentlige bilde-URL-er sendes i samme kall; serveren laster dem ned og validerer dem.
5. **Planlegg.** Etter at et menneske har godkjent, `update_post` setter statusen til planlagt med et ISO 8601-tidspunkt.
6. **Mål.** Finn de tilgjengelige verktøyene for statistikk på nettverket ditt.
   Leverandøren dokumenterer `post_stats` for støttede Mastodon- og Bluesky-kontoer;
   bruk REST API-dokumentasjonen for LinkedIn-analyse i stedet for å anta
   at det eldre `linkedin_post_stats` MCP-verktøyet fortsatt finnes i den driftede tjenesten.

## Eksempelledetekst

```text
Which social accounts do I have connected?
Draft a post announcing our new changelog page, attach the screenshot at
https://example.com/changelog.png, and keep it as a draft — do not publish it.
Once I approve, schedule it to LinkedIn and Bluesky for tomorrow at 09:00 UTC.
```

## Mermaid-flytskjema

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

Leksjonene nedenfor er designkrav som bør vurderes i en integrasjon med skrivetilgang,
ikke påstander om at uutført leverandøratferd er verifisert.

### Åpen verktøyoppdagelse, autentisert kjøring

En implementering kan gjøre verktøyskjemaer offentlige, samtidig som det kreves autorisering
for kjøring, eller den kan beskytte begge deler. Ikke anta at Publora tillater
anonym tilgang `tools/list`: det publiserte kildeøyeblikksbildet kontrollerer en API-nøkkel før forespørsler til
MCP håndteres
([kilde](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

For en implementering av gjeldende protokoll brukes metadata per forespørsel og
`server/discover`, ikke et `initialize` håndtrykk. For OAuth-beskyttede operasjoner skal du
følge kravene i gjeldende spesifikasjon til `401` utfordring, metadata for beskyttede ressurser
og oppdagelse av autorisasjonsserver. Åpen oppdagelse er et utrullingsvalg,
ikke en tillatelse til å kalle et verktøy.

### Registrering: dynamisk klientregistrering, og hva som erstatter den

Leverandøren dokumenterer OAuth-pålogging i nettleser, men metadata for den driftede tjenesten, PKCE,
oppførsel for oppdateringstokener og registreringsmekanismer er ikke verifisert her.
Undersøk de faktiske metadataene for den beskyttede ressursen og den tilhørende autorisasjons-
serveren før du velger en registreringsflyt.

Dynamisk klientregistrering (DCR) lar en klient registrere seg hos en autorisasjons-
server. I MCP 2026-07-28 skal det behandles som foreldet kompatibilitetsatferd.
Det anbefalte alternativet er et klient-ID-metadatadokument (CIMD): klienten
legger metadataene sine på en HTTPS-URL som brukes som dens `client_id`. Forhåndsregistrering støttes
også. Klienter validerer utstederen av autorisasjonssvaret, bruker PKCE
og ber om tokener for den tiltenkte ressursen. Kontroller den faktiske serveren før
du antar at den støtter CIMD.

### Verktøyannotasjoner er ikke pynt

Gi verktøyene i implementeringen din nyttige titler og relevante hint:
`readOnlyHint`, `destructiveHint`, `idempotentHint`, og `openWorldHint`.

Klienter kan bruke disse hintene når de presenterer valgmuligheter for bekreftelse. De er
upålitelige hint, ikke autorisering eller håndheving av godkjenning; en server må håndheve
sine egne regler. Sjekk gjeldende gjennomgangskrav i hver connector-katalog
i stedet for å anta at det finnes en universell policy.

### Gjør identifikatorer umulige å finne på

Kopier plattformidentifikatorer fra `list_connections` i stedet for å gjette dem.
På serveren din må du validere disse identifikatorene og eierskapet til dem før du endrer
eller publiserer et innlegg. Avvisningsatferd på leverandørsiden er ikke verifisert her.

Avvis ukjente eller uautoriserte identifikatorer i stedet for å handle ut fra en gjettet verdi.

### Feil før publisering, med en handlingsrettet melding

Noen nettverk krever medier. Valider plattformspesifikke krav før
planlegging, og returner en feil som angir det manglende kravet.

For eksempel er «Instagram krever medier – legg ved et bilde eller en video» mer
handlingsrettet enn en generisk `400` feil.

### Gjør gjentakelser trygge

Ikke anta at `create_post` eller `update_post` godtar eller håndhever en
idempotensnøkkel: atferden i drift er ikke verifisert. Finn de gjeldende
skjemaene og les leverandørens kontrakt for gjentatte forsøk. Hvis et tidsavbrudd gjør publiserings-
utfallet usikkert, undersøk det eksisterende innlegget før du prøver igjen, i stedet for å opprette
et nytt.

For en server du kontrollerer, godta en idempotensnøkkel, knytt den til den som kaller og
forespørselen, avvis motstridende gjenbruk, og gjenta det registrerte utfallet ved identiske
forsøk. Test dupliserte og samtidige forespørsler med en injisert publiserings-
leverandør før du stoler på denne garantien.

### Sørg for en måte å teste på som ikke publiserer noe

Bruk en leverandørdokumentert sandkasse eller en injisert publisist når du tester skrive-
baner. En oppdiktet målstreng er ingen sikkerhetsgrense; ikke anta at den
hindrer publisering.

For en server du kontrollerer, isoler testlegitimasjon og mål fra
produksjon, test godkjenning og håndtering av dupliserte forespørsler, og bekreft at
publisisten ikke mottok noen forespørsel til en reell konto. Ikke utfør mutasjonstester bare
for å finne ut om en udokumentert no-op finnes.

## Øv og kontroller

Bruk scenarioet ovenfor til å skrive et forslag i tre trinn: vis utkastet og
målet til et menneske, registrer godkjenningen, og planlegg deretter det godkjente innholdet.
Anta nå at planleggingskallet får tidsavbrudd. Ikke send en ny skriveforespørsel i blinde:
undersøk først det eksisterende innlegget og leverandørens kontrakt for gjentatte forsøk. En ledetekst
håndhever ikke godkjenning alene; et policy-lag eller separate legitimasjoner må
håndheve den.

Hvis en skrivebeskyttet oppdagelsesforespørsel mislykkes, sjekk leverandørens autentiserings- og
protokolldokumentasjon. Ikke undersøk tillatelser ved å publisere på en ekte
konto. Uten en dokumentert sandkasse må du holde denne øvelsen på papiret.

## Oppsummering

- Publiseringstrinnet ble flyttet fra en nettleser til den samme samtalen som innholdet skrives i, og vanen med å starte med et utkast holder et menneske med i prosessen. Vær presis om hva dette innebærer: et utkast er en konvensjon, ikke en grense. Den samme legitimasjonen kan planlegge eller publisere, så alle som trenger en reell godkjenningsgrense, må håndheve den utenfor verktøyflaten – med separate legitimasjoner eller et policy-lag foran serveren.
- Forskjeller mellom nettverk – krav til medier, tråder, svarinnstillinger – håndteres én gang på serveren i stedet for i hver agent som kommuniserer med den.
- Leverandøren dokumenterer integrasjoner med flere klienter. Om en bestemt
  integrasjon støtter oppdagelse med gjeldende protokoll eller CIMD, må kontrolleres
  uavhengig; ingen av delene ble verifisert her.

## Referanser

- [Publora MCP Server (kilde)](https://github.com/publora/mcp-server)
- [Publora API- og MCP-dokumentasjon](https://docs.publora.com)
- [MCP-registeroppføring: `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [MCP-spesifikasjon – autorisering](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP-spesifikasjon – verktøy og annotasjoner](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## Hva nå?

- Forrige valgfrie case: [API Management](./apimsample.md)
- Tilbake til: [Oversikt over casestudier](./README.md)
- Etter casene: [Avanserte emner](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->