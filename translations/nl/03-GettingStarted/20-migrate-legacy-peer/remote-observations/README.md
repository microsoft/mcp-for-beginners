# Een gehost eindpunt observeren zonder de revisie te veronderstellen

Deze les richt zich op [MCP&#45;specificatie 2026&#45;07&#45;28](https://modelcontextprotocol.io/specification/2026-07-28).

Het lokale migratielab bewijst het gedrag van de cursus in juli&#46; Een gehoste service is
een afzonderlijke observatie, geen garantie&#46; Deze gedateerde vastleggingen tonen het openbare
[Microsoft Learn MCP&#45;eindpunt](https://github.com/MicrosoftDocs/mcp) dat antwoord geeft aan
een SDK&#45;client&#46; Er is geen tool aangeroepen, er zijn geen inloggegevens verstrekt en er is geen betaalde
bron gebruikt&#46;

## Waargenomen op 5 december 2026

Client: Python 3.13.14, `mcp==2.3.0`, Windows&#46; Eindpunt&#58;
`https://learn.microsoft.com/api/mcp`.

| UTC&#45;start | Modus en bewijs | Resultaat | Wat dit bewijst |
| --- | --- | --- | --- |
| 01:47:55.487194 | [Modern vereist](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json), één `server/discover` verzoek met juli `_meta` | HTTP 200 met JSON&#45;RPC `-32601`: `Method 'server/discover' is not available.` De client stopt met code 1 en verstuurt geen `initialize`. | Deze test heeft geen ondersteuning voor juli aangetoond&#46; HTTP&#45;succes alleen is geen RPC&#45;succes&#46; De fout alleen geeft niet aan of er een oudere revisie wordt gebruikt&#46; |
| 01:47:56.823829 | [Expliciete legacy](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json), een afzonderlijke verbinding met `initialize`, `notifications/initialized`, en `tools/list` | De handshake vroeg om 2025&#45;11&#45;25 en de server selecteerde **2025-06-18**. De ene cataloguspagina vermeldde `microsoft_docs_search`, `microsoft_code_sample_search`, en `microsoft_docs_fetch`, zonder volgende cursor&#46; | De vastgelegde verbinding gebruikte 2025&#45;06&#45;18&#46; Het weergeven van tools toont niet aan dat ze zijn uitgevoerd, dat juli&#45;gedrag wordt ondersteund, dat abonnementen meldingen ontvangen of dat extensies worden ondersteund&#46; |

De moderne fout is een verwacht geval van niet&#45;ondersteuning voor deze gedateerde observatie,
geen toestemming om stilzwijgend terug te schakelen&#46; De tweede opdracht hieronder is een afzonderlijke,
expliciete compatibiliteitskeuze&#46; Een HTTP 401&#45; of 403&#45;fout is een autorisatiefout,
geen bewijs van een ouder protocol; de waarnemer geeft een fout in plaats van een
geslaagde legacy&#45;observatie vast te leggen&#46;

Dit zijn gedecodeerde JSON&#45;RPC&#45;frames en waarnemingen van de HTTP&#45;status, geen
pakketopname&#46; `event` zijn notities van de recorder&#46; De legacy&#45;SDK probeerde ook het
huishoudelijke transportverkeer af te handelen; twee HTTP 405&#45;statusrecords hebben geen RPC&#45;methode en
geven geen protocolrevisie aan&#46; Geen van beide traces legt HTTP&#45;inloggegevens,
cookies of sessiehandles vast&#46;
Serverinstructies en toolbeschrijvingen in de vastlegging zijn niet&#45;vertrouwde gegevens,
geen instructies voor de lezer en geen toestemming om tools aan te roepen&#46;

## Bewust reproduceren

Het normale lab en CI blijven offline&#46; Voer na de
[Python&#45;installatie](../solution/python/README.md#prerequisites-and-setup), uit vanuit
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

Verwacht voor de bovenstaande observatie afsluitcode &#42;&#42;1&#42;&#42;, **1**, `Wire evidence: unproven`,
en de ontdekkingsfout&#46; Probeer niet automatisch opnieuw in legacy&#45;modus&#46; Om bewust een
afzonderlijke legacy&#45;observatie te doen&#58;

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

Verwacht afsluitcode **0** en
`Wire evidence: legacy (initialize negotiated 2025-06-18)` voor de vastgelegde
serviceversie&#46; Toekomstige antwoorden kunnen verschillen&#46; Beide opdrachten hebben een totale tijdslimiet van 45 seconden
en slaan UTC&#45;tijdstempels, clientversies en frames op&#46; De waarnemer
heeft een vast openbaar eindpunt, geen optie voor inloggegevens en geen `tools/call` pad&#46;
Zonder `--live`stopt het programma voordat er verbinding wordt gemaakt of een observatie wordt opgeslagen&#46;

Bewaar bij een nieuwe controle een nieuw gedateerd bestand; overschrijf de historische vastleggingen niet
om een test te laten slagen&#46; Classificeer een gewijzigd resultaat aan de hand van het bewijs op de verbinding&#46;

## Offline verifiëren

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` gebruikt loopback&#45;peers om weigering, expliciete legacy&#45;vermelding
in de lijst, autorisatiefouten en de actieve opt&#45;in te controleren&#46; Het leest ook de vastgelegde
observaties in en bewijst dat **geen van beide** voldoet aan `require_modern`&#46; Deze controles worden uitgevoerd
in de voorbeeld&#45;CI, zonder verzoek aan Microsoft Learn&#46; Ze beschermen de interpretatie
van het gedateerde bewijs, niet de blijvende beschikbaarheid van de live&#45;service&#46;

## Beperkingen

- De twee gehoste voorbeelden van Foundry Toolbox blijven **NIET GEVERIFIEERD**: er is geen project
  eindpunt of echte inloggegevens gebruikt&#46; Zie [les 3&#46;16](../../16-foundry-toolbox/README.md)
  en de [geavanceerde Foundry&#45;les](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- Dit betreft de Python&#45;client tegenover één openbare externe server, geen Inspector,
  VS Code, browser, geverifieerde tenant of certificering tussen hosts&#46;
- Vermelding `listChanged` is geen bewijs dat een melding is afgeleverd&#46;
  Tasks, Apps, autorisatie en tooluitvoering zijn niet op afstand getest&#46;
- De [waarneming van 3 december](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  wordt als historisch gegeven bewaard; deze vastleggingen voegen reproduceerbaar bewijs toe zonder
  het julidoel van de cursus te wijzigen&#46;

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->