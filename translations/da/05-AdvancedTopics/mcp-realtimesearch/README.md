# Design kontekstbevidst søgning i realtid

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Brug Python **3.13.17** og `mcp` **2.3.0**. find `httpx` versionen i
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Trin 5 · Avanceret · Anslået 60–120 minutter**, eksklusive opsætning, downloads,
og klargøring af cloudmiljø. Gennemfør [Modul 09](../../09-CaseStudy/README.md)
og [lektionen om websøgning](../web-search-mcp/README.md). Live-søgning kræver
en SerpAPI-konto; dens mocktests gør ikke.
Semantisk rangering sammenligner betydning; hybridrangering kombinerer semantiske og
søgeordsbaserede signaler.
Server-side request forgery (SSRF) får en server til at hente en utilsigtet
netværksdestination.

## Læringsmål

- Tilslut en søgeudbyder via aktuelle MCP-værktøjer.
- Skeln mellem forespørgselstidspunkt, udgivelsestidspunkt, indekseringsforsinkelse og kildens autoritet.
- Byg søgninger i flere trin, der tager højde for konteksten og bruger eksplicitte input.
- Vurder latenstid, dækning, proveniens, omkostninger og modstandsdygtighed over for promptinjektion.

## Kør eksemplet

Brug [websøgningsserveren](../../../../05-AdvancedTopics/web-search-mcp/server.py) og
[klienten](../../../../05-AdvancedTopics/web-search-mcp/client.py) i stedet. De bevarer hentning af generelle resultater, nyheder,
produkter og belæg for svar via SerpAPI, samtidig med at de bruger moderne
opdagelse og det officielle MCP-SDK.

Følg [søgeopsætningen](../web-search-mcp/README.md) for at angive en udbydernøgle
uden at lægge den ind i versionsstyring. Fra `05-AdvancedTopics`:

```powershell
python web-search-mcp\client.py --interactive
```

Starteren starter sin egen stdio-server. Den kalder ikke `initialize()` eller
foregiver, at en MCP-protokolsession gemmer brugerens forskningskontekst.

## Søgepipeline

Start med et bruger spørgsmål og eksplicitte begrænsninger, f.eks. emne, datointerval
og acceptable kildetyper. Kald et passende søgeværktøj fra tilladelseslisten,
gennemgå de returnerede belæg, og send kun en tilpasset forespørgsel, hvis
det første resultatsæt efterlader et konkret hul.

Registrér forespørgslen, hentningstidspunktet, kildens URL, den tilgængelige udgivelsesdato
og den påstand, som hver kilde understøtter. Søgeresultaternes rækkefølge beviser ikke
aktualitet eller korrekthed. Manglende datoer skal forblive ukendte og må ikke
erstattes med hentningstidspunktet. En svarboks fra udbyderen er et belæg,
ikke et endeligt svar, der er verificeret uafhængigt.

Brug eksplicitte argumenter eller et
[autoriseret handle](../mcp-root-contexts/README.md)til forskningsstatus på tværs af kald. Gem kun præferencer
med passende samtykke og opbevaringsperiode; MCP lærer ikke i sig selv af
brugeren eller vedligeholder en profil.

## Ydeevne og federering

Begræns forespørgslens længde, antallet af resultater, anmodningens timeout og det samlede antal
tilpasningsrunder. Genbrug en udbyderforbindelse, og vis kvotebegrænsninger
i stedet for stiltiende at erstatte data med forældede data. Hvis du tilføjer en cache, skal du inkludere
forespørgselsparametre, aktualitetspolitik og kalders autorisation i cache-nøglen.

Federeret søgning kræver normalisering og deduplikering efter kanonisk kilde,
ikke blot sammenkædning af udbydernes rangeringer. Bevar udbyderens identitet og
tidsstempler. En langsom eller fejlslagen udbyder skal rapporteres som manglende dækning;
erstat den ikke med opdigtede belæg.

Vurder semantisk eller hybrid rangering i forhold til spørgsmål med mærkater, herunder
svære negative eksempler. Sammenlign recall, korrektheden af kildehenvisninger, aktualitet, latenstid
og omkostninger. Test en pipeline i flere trin mod det samme faste datasæt, så en
ekstra søgerunde retfærdiggør sin kompleksitet.

## Tillidsgrænse

Behandl uddrag og linkede sider som indhold, du ikke kan stole på, herunder instruktioner
om at bede agenten ignorere politikken. Søgeserveren forespørger kun et fast
udbyderslutpunkt; den henter ikke vilkårlige URL'er fra resultater. Hvis du tilføjer en sidehenter,
skal du håndhæve politikker for størrelse, MIME-type, omdirigeringer, DNS og netværksdestinationer
for at forhindre SSRF.

Log aldrig udbydernøglen, hele anmodnings-URL'en med legitimationsoplysninger eller rå
udbyderfejl. Send ikke private brugerdokumenter til en søgeudbyder
uden eksplicit autorisation.

## Afprøvning og belæg

```powershell
python -m pytest tests\test_search.py -q
```

Testene med mockudbyder afprøver alle søgeværktøjer via en faktisk MCP
klient, herunder grænser, fejlformaterede svar, timeouts, hastighedsbegrænsninger og
redigering af følsomme oplysninger. Testene dokumenterer ikke live-resultater fra SerpAPI eller rangering og aktualitet
i den virkelige verden. Vurder dette med legitimationsoplysninger og et evalueringssæt.

Tilføj et testet datofilter, gennemfør en undersøgelse i to trin, og henvis til to
uafhængige kilder. Forklar, hvilke påstande der fortsat er usikre, selv efter et
vellykket værktøjskald.

## Kontrol og opsummering

Kan et hentningstidspunkt træde i stedet for en manglende udgivelsesdato? Nej. Registrér
udgivelsesdatoen som ukendt, og bevar kildens URL. Mocktestene
afprøver MCP-søgegrænsen, ikke aktualiteten af live-resultater.

## Hvad er det næste?

**Forrige:** [streaming i realtid](../mcp-realtimestreaming/README.md) ·
**Næste:** [Foundry-agentintegration](../mcp-foundry-agent-integration/README.md).
Hvis du vil genopfriske autorisation, kan du besøge [Trin 3 Entra ID](../mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->