# Adversarial ræsonnering med flere agenter og MCP

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Brug Python **3.13.17**, `mcp` **2.3.0**, og `openai` **3.44.0**, fastlåst i
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Trin 5 · Avanceret · Anslået 60–120 minutter**, eksklusive opsætning, downloads
og klargøring af cloud. Gennemfør [Modul 09](../../09-CaseStudy/README.md)
og klargør [det lokale testmiljø](../README.md#run-and-validate).
Her betyder adversarial, at agenterne bevidst overvejer modstridende argumenter;
det giver dem ikke tilladelse til at omgå sikkerhedsforanstaltninger for værktøjer.
En baseline er en sammenligningstilgang, f.eks. at besvare de samme spørgsmål
med én agent, som debatten evalueres op imod.

## Læringsmål

- Giv uafhængige agenter modstridende ræsonneringsroller baseret på fælles MCP-belæg.
- Bevar proveniens, mens hver agents samtale holdes adskilt.
- Tilføj et afgrænset dommertrin, der rapporterer usikkerhed.
- Skeln mellem enighed i debatten og korrekthed, og håndhæv værktøjspolitikken centralt.

## Udforsk eksemplet

Funktionen [debate](../../../../05-AdvancedTopics/samples/debate.py) bruger den aktuelle provider-SDK og en
officiel MCP `Client`. Den henter det samme skrivebeskyttede belæg via
`route_query`, og sender det derefter til to uafhængige Responses-kald:

| Rolle | Instruktion |
| --- | --- |
| For | Argumentér for påstanden, og henvis til kilden og usikkerheden |
| Imod | Argumentér imod påstanden ved hjælp af det samme belæg |
| Dommer | Sammenlign begge argumenter med belægget; enighed er ikke et bevis |

`asyncio.TaskGroup` afgrænser de to parallelle argumentationsopgaver og annullerer
den anden opgave, hvis én fejler. Et tredje, separat provider-kald bedømmer resultaterne.
Hvert argument har en outputgrænse på 400 tokens; dommeren har en grænse på 500 tokens.
Der oprettes ikke agenter rekursivt, og debatten kører ikke i en ubegrænset løkke.

Belægget stammer fra den eksplicitte syntetiske fixture i
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)og præsenteres ikke som
livevejr eller som erstatning efter en providerfejl. Til en live research
øvelse skal den bevidst erstattes med
[den testede søgeserver](../web-search-mcp/README.md), mens URL'er og datoer bevares.

## Kør og test

Fra `05-AdvancedTopics`:

```powershell
python -m pytest tests\test_providers.py -q
```

testen kalder `debate` med en faktisk, moderne MCP-klient og en mock-provider. Den kontrollerer
det fælles belæg, de modstridende roller, de separate kald,
inputtet til dommeren, outputgrænserne og fejlhåndteringen.
[Foundry-broen](../mcp-foundry-agent-integration/README.md) tilbyder mønsteret for
udrulning og legitimationsoplysninger til et live-værtsprogram.

For at starte en debat fra den vært skal du angive dens konfigurerede providerklient,
`Client(..., mode="2026-07-28")`, udrulningsnavn og en afgrænset påstand.
Opbevar provider-legitimationsoplysninger uden for prompter og værktøjsargumenter.
De lokale tests afprøver ikke live modeldebatter og fastslår ikke kvalitetsforbedringer
eller cloudfaktureringens adfærd. Evaluering af disse forhold kræver legitimationsoplysninger
og et evalueringsdatasæt.

## Begrænsninger og sikkerhed

To agenter kan dele den samme falske præmis. En dommer kan foretrække velformuleret tekst
frem for belæg. Evaluer mønsteret op imod en baseline med én agent ved hjælp af
spørgsmål med kendte svar, citattjek og menneskelig gennemgang. Mål også den ekstra
latenstid og omkostning samt fejlprocenten.

Adgang til værktøjer er fortsat et spørgsmål om værts/serverpolitik. Modstridende roller giver ikke
tilladelse til at køre kode, tilgå private ressourcer eller omgå godkendelser.
Dette eksempel stiller bevidst ikke et vilkårligt kodekøringsværktøj til rådighed.
Hentet tekst forbliver data, der ikke er til at stole på, også når begge agenter citerer den.

MCP har ingen protokolsession, der implicit deler agenthistorik. Denne
funktion sender en eksplicit evidenspakke til separate provider-kald.
Hvis du gemmer debatmateriale, skal du knytte referencer til den godkendte principal,
begrænse opbevaringstiden og kræve ny godkendelse ved læsning.

## Øvelse

Opret et lille evalueringssæt med tvetydige og falske påstande. Sammenlign
resultater fra én agent, debat og menneskelig gennemgang. Tilføj et tilfælde med en providerfejl,
og bekræft, at programmet rapporterer fejlen i stedet for at fabrikere et
argument eller erklære konsensus.

## Kontrol og opsummering

Hvis begge agenter er enige, er påstanden så bevist? Nej. De kan dele en falsk præmis
eller vildledende belæg. Kontrollér kilderne uafhængigt, og sammenlign debatten
med en baseline; værten håndhæver stadig de samme værktøjstilladelser.

## Hvad nu?

**Forrige:** [protokolfunktioner](../mcp-protocol-features/README.md) ·
**Næste:** vend tilbage til [indekset over avancerede emner](../README.md) for at vælge et andet emne.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->