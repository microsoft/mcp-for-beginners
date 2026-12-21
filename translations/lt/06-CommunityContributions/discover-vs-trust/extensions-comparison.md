# Įgūdžių, serverio kortelių ir įvykių palyginimas

> Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Įgūdžiai, serverio kortelės ir įvykiai yra oficialūs MCP plėtiniai. Visi trys yra
beta **versijoje**: "Naudoti realiomis sąlygomis galima. Apie nesuderinamus pakeitimus pranešama.“ Kiekvieną
lengva palaikyti tuo, kuo jis nėra, ir nė vienas iš jų nesuteikia leidimo
ką nors daryti. Šiame puslapyje paaiškinama, ką standartizuoja kiekvienas plėtinys, kaip veikia
jo eiga ir ko jis nepatvirtina.

Įsivaizduokite viešbutį. Įgūdis – tai atspausdinta procedūra, kurią registratūra jums
paduoda ir ant kurios nurodyta, kuri registratūra ją pateikė. Serverio kortelė – tai lauke
esanti iškaba. Įvykis – tai skambutis iš registratūros į jūsų kambarį, pranešantis, kad atvyko siuntinys. Jūs
perskaitytumėte procedūrą prieš ja vadovaudamiesi, palygintumėte iškabą su žmogumi prie
registratūros ir vis tiek patys nuspręstumėte, ar leistis pasiimti siuntinio.

Plėtiniai pagal numatytuosius nustatymus išjungti. Serveris skelbia plėtinį per
`server/discover`, o klientas jį naudoja tik pasirinkęs jį įjungti ir pamatęs šį
skelbimą. Šioje laboratorijoje naudojamas Python SDK, kurio versija fiksuota, `mcp==2.3.0`, neturi integruoto palaikymo
nė vienam iš šių trijų plėtinių: jo šaltinio paieškoje nerasta nei `skills/list`,
`skills/get`, `events/list`, `events/poll`, nei `server-card`. Todėl
vienintelė vykdoma šio puslapio dalis yra pasirenkama serverio kortelės užduotis, kurią laboratorija
įgyvendina rankiniu būdu.

## Trumpai

| | Įgūdžiai | Serverio kortelės | Įvykiai |
| --- | --- | --- | --- |
| **Plėtinys** | `io.modelcontextprotocol/skills` | MCP serverio kortelė, medijos tipas `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Etapas** | Beta, tikslas dar nenurodytas | Beta, tikslas dar nenurodytas | Beta, tikslas dar nenurodytas |
| **Beta žyma plėtinių apžvalgoje nuo** | 2026-10-29 (specifikacija taip pat buvo perkelta į `specification/beta/` tą dieną) | 2026-10-29 | 2026-11-20 (specifikacija buvo įtraukta kaip beta 2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), galutinė. Atidaryta 2026-04-23, sujungta 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), galutinė. Atidaryta 2026-01-21, sujungta 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), galutinė. Atidaryta 2026-10-05, sujungta 2026-11-19. |
| **Ką standartizuoja** | Agentų įgūdžių teikimas per MCP: `skills/list`, `skills/get`, pasirenkama `resources/directory/read`ir įgūdžio įrašas su frontmatter bei failų santraukomis. Failai skaitomi naudojant `resources/read`. | JSON dokumentas, kuriame aprašoma vieno serverio tapatybė ir prisijungimo informacija dar prieš prisijungiant; randamas per AI katalogą adresu `/.well-known/ai-catalog.json` | Prenumeruojami aukštesnio lygio įvykiai su argumentais: `events/list`, tada apklausa (`events/poll`), siuntimas (`events/stream`)arba žiniatinklio kabliukas (`events/subscribe`) pristatymas su tęsiamu žymekliu |
| **Kas jį teikia** | Prijungtas MCP serveris per jūsų MCP ryšį | Serverio operatorius HTTP kilmės serveryje. Katalogas gali nurodyti kitų domenų korteles. | Prijungtas MCP serveris, susiejantis aukštesnio lygio sistemą, pavyzdžiui, pašto ar incidentų sistemą |
| **Kada jį skaitote** | Kai `server/discover` paskelbia plėtinį, kai priegloba sudaro įgūdžių sąrašą arba modelis ar naudotojas pasirenka įgūdį | Prieš prisijungiant prie nuotolinio HTTP serverio, pavyzdžiui, konfigūruojant ryšį | Kai `server/discover` paskelbia plėtinį – prenumeruojant ir kiekvieną kartą atėjus įvykiui |
| **Ko jis nepatvirtina** | Kad įgūdis yra saugus arba parašytas to, kuo manote. Santraukos patvirtina, kad failas atitinka įrašą, bet ne tai, kad kuriuo nors iš jų galima pasitikėti. Įgūdžio pavadinimas nepatvirtina autorystės ar rekomendacijos. | Nieko, kas būtų autoritetinga. Klientai PRIVALO nelaikyti kortelės turinio autoritetingu priimant saugumo ar prieigos kontrolės sprendimus. Plėtinio palaikymas gali skirtis priklausomai nuo naudotojo. Kortelėje įrankiai neišvardijami. | Kad naudingoji apkrovos dalis yra teisinga ar saugi. Naudingoji apkrova nepatikima, kaip ir įrankių rezultatai. Įvykio gavimas niekada nesuteikia agentui leidimo veikti. |
| **Tai nėra tas pats, kas** | Tiekėjo įgūdžiai, pavyzdžiui, [įgūdžiai Microsoft Foundry agentuose (peržiūros)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), kuriuos kuriate ir kurių versijas tvarkote tame produkte. Vietinės failų sistemos įgūdžiai, kurių prieglobos PRIVALO neleisti apsimesti per MCP teikiamu įgūdžiu. Įrankis, kuris vykdomas serveryje, o ne nurodo modeliui, ką daryti. | registras `server.json`, į kurį leidėjas pateikia įrašą MCP registre naudodamas autentifikuotą vardų sritį. `server/discover`, kuris yra dinaminis ir priklauso nuo ryšio. Įrankių, kuriuos jums leidžiama iškviesti, katalogas pagal naudotoją. | `notifications/tools/list_changed` ir likusi `list_changed` šeima, kuri tik praneša apie sąrašo pasikeitimą ir nepateikia argumentų, naudingosios apkrovos ar žymeklio. `notifications/resources/updated`. Užduotys, kurios seka operaciją, kurią klientas pradėjo pats. |
| **Palaikymas `mcp==2.3.0`** | Nėra | Nėra. Ši laboratorija korteles gauna ir tikrina naudodama savo kodą. | Nėra |
| **Šioje laboratorijoje** | Palyginama, bet nevykdoma | Pasirenkama [beta užduotis](README.md#elective-check-a-server-card-against-serverdiscover) | Palyginama, bet nevykdoma |

Registro įrašą, serverio kortelę, `server/discover`ir `tools/list`
vieną šalia kito žr.
[Keturi būdai sužinoti apie serverį](README.md#four-ways-to-learn-about-a-server).

## Su kilme susietas įgūdžių aptikimas

Įgūdžio tapatybę sudaro prieglobos serveriui, iš kurio jis gautas, suteikta žyma
ir įgūdžio URI. Du serveriai gali teikti tą patį
`skill://refunds/SKILL.md`, bet tai bus du nesusiję įgūdžiai.

```mermaid
sequenceDiagram
    participant User
    participant Host
    participant Server as Server labeled docs-server
    Host->>Server: server/discover
    Server-->>Host: capabilities: resources + io.modelcontextprotocol/skills
    Host->>Server: skills/list
    Server-->>Host: entries: uri, frontmatter, resources[uri, digest, size]
    Host->>User: Show skill, its origin, and its content on request
    User-->>Host: Approve this skill (bound to every uri and digest)
    Host->>Server: resources/read skill://pdf-processing/SKILL.md
    Server-->>Host: SKILL.md bytes
    Host->>Host: Verify size, digest, and frontmatter, then tag with origin
    Note over Host,Server: Later, skills/list or skills/get shows a different resources set
    Host->>User: Prior approval is revoked. Ask again before loading.
```

1. Serveris deklaruoja `resources` ir `io.modelcontextprotocol/skills` per
   `server/discover`. Klientai iškviečia `skills/list` ir `skills/get` tik po to, kai
   pamato šią deklaraciją.
2. `skills/list` grąžina kiekvieno įgūdžio frontmatter ir išsamų jo
   failų aprašą su SHA-256 santraukomis ir dydžiais. Jei priegloba turi tik URI,
   `skills/get` grąžina tą vieną įrašą. Nežinomas URI grąžina `-32602`.
3. Kai priegloba skaito sąraše nurodytą failą, ji PRIVALO patikrinti dydį ir santrauką ir
   PRIVALO nenaudoti neatitinkančio turinio. Ji taip pat PRIVALO palyginti
   `SKILL.md` frontmatter su įrašu.
4. Prieglobos PRIVALO pažymėti įgūdžio turinį jį pateikusiu serveriu tuo metu, kai jis
   patenka į modelio kontekstą, ir PRIVALO serverius identifikuoti prieglobos priskirta žyma,
   o ne pagal `serverInfo.name`.
5. Jei priegloba išsaugo patvirtinimą, ji PRIVALO susieti jį su kiekviena `uri` ir
   `digest` įraše. Pasikeitus rinkiniui, patvirtinimas atšaukiamas, o
   prieš įkeldama ar vykdydama įgūdį priegloba PRIVALO dar kartą paklausti.

Aptikimas nėra leidimas. Prieglobos PRIVALO laikyti įgūdžių turinį nepatikima įvestimi
ir PRIVALO nelaikyti jo autoritetingesniu už kitą kontekstą. Prieglobos pusės kodo
vykdymui ir laukui `allowed-tools` reikalingas aiškus kiekvieno įgūdžio patvirtinimas. Specifikacija
leidžia priegloboms neleisti įkelti įgūdžio, kol nepatvirtinta; šioje laboratorijoje įprasta
taip daryti ir prašyti patvirtinimo iš naujo kiekvieną kartą pasikeitus manifestui.

Pasirenkama [įgūdžių užduotis](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
tikrina kiekvieną sunumeruotą veiksmą pagal įrašytas momentines kopijas, esančias
`SkillsElectiveTests` adresu
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
Šioje laboratorijoje nėra veikiančio `skills/list` serverio.

## Viešas serverio kortelės gavimas

```mermaid
sequenceDiagram
    participant Client
    participant Origin as Operator origin
    participant Server as MCP server
    Client->>Origin: GET /.well-known/ai-catalog.json
    Origin-->>Client: AI Catalog (application/ai-catalog+json)
    Client->>Client: Pick entries of type application/mcp-server-card+json
    Client->>Origin: GET card url, Accept: application/mcp-server-card+json
    Origin-->>Client: Server Card
    Client->>Client: Validate against the pinned card schema
    Client->>Server: Connect, then server/discover
    Server-->>Client: serverInfo, supportedVersions, capabilities
    Client->>Client: Compare. Where they disagree, prefer server/discover.
    Note over Client,Server: The card grants nothing. Tools still go through host approval.
```

1. Klientai, atliekantys domeno lygmens aptikimą, TURĖTŲ bandyti
   `/.well-known/ai-catalog.json`.
2. Serverio kortelės įraše yra `identifier`, `type` iš
   `application/mcp-server-card+json`, ir tiksliai vienas iš `url` arba `data`.
3. Klientas TURĖTŲ siųsti `Accept: application/mcp-server-card+json` kai
   gauna kortelę. Serveris GALI talpinti savo kortelę adresu
   `<streamable-http-url>/server-card`.
4. Gamybinėje aplinkoje talpinamoms kortelėms PRIVALOMA naudoti HTTPS. HTTP skirtas tik vietinei kūrimo aplinkai,
   todėl pasirenkama užduotis naudoja tik `127.0.0.1`.
5. Klientai TURĖTŲ patikrinti kortelės teiginius pagal aktyvų ryšį ir
   kilus neatitikimui teikti pirmenybę vykdymo aplinkos reikšmėms. Klientai PRIVALO nelaikyti kortelės
   turinio autoritetingu priimant saugumo ar prieigos kontrolės sprendimus.

Aptikimas nėra leidimas. Kortelė yra viešas išankstinis aprašas. Joje
neišvardijami įrankiai, ji nėra pritaikyta konkrečiam naudotojui, o plėtinio palaikymas
derinamas per `server/discover`.

## Aukštesnio lygio įvykių pristatymas

Šioje sekoje parodytas įvykių pristatymas apklausos būdu. Siunčiant įvykius ar naudojant žiniatinklio kabliuką pateikiama tokia pati
įvykio forma.

```mermaid
sequenceDiagram
    participant Agent as Agent runtime
    participant Client
    participant Server
    Client->>Server: server/discover
    Server-->>Client: capabilities: io.modelcontextprotocol/events
    Client->>Server: events/list
    Server-->>Client: name, inputSchema, payloadSchema, delivery
    Client->>Server: events/poll {name, arguments, cursor: null}
    Server-->>Client: {events: [], cursor, nextPollMs}
    Client->>Server: events/poll {name, arguments, cursor}
    Server-->>Client: {events: [eventId, name, timestamp, data, cursor], cursor}
    Client->>Client: Persist cursor, deduplicate by eventId
    Client->>Agent: Hand over the payload as untrusted data
    Note over Agent,Server: Any follow-up tool call goes through normal authorization
    Client->>Server: After a restart, events/poll with the stored cursor
    Server-->>Client: If it can't resume there, {events: [], cursor: fresh, truncated: true}
```

1. Klientas PRIVALO nesiųsti `events/*` užklausų serveriui, kuris nepaskelbė
   plėtinio.
2. `events/list` aprašo kiekvieną įvykio tipą. Klientas prenumeruoja nurodydamas pavadinimą
   ir argumentus, o `null` žymeklis reiškia „pradėti nuo dabar“.
3. Kiekvienas įvykis yra `{eventId, name, timestamp, data, cursor}`. Klientas
   išsaugo žymeklį ir tęsia nuo jo.
4. `truncated: true` reiškia, kad kai kurie įvykiai galėjo būti praleisti. Klientai TURĖTŲ tai laikyti
   spraga ir išsaugoti naują žymeklį.
5. Naudingąsias apkrovas PRIVALOMA vertinti taip pat atsargiai kaip įrankių rezultatus, o
   klientai TURĖTŲ jas išvalyti arba izoliuoti prieš perduodami modeliui.

Aptikimas nėra leidimas. Įvykio gavimas nesuteikia agentui leidimo
veikti. Tolesni jo įrankių iškvietimai vykdomi pagal įprastą MCP autorizavimą, o
tokioje priegloboje kaip ši laboratorija – pagal tą patį įrankių patvirtinimo mechanizmą.

> [!NOTE]
> Šie trys procesai yra beta versijos ir pasirenkami. Laboratorijai užbaigti jų
> nereikia. Prieš kurdami ką nors pagal juos, patikrinkite [plėtinių apžvalgoje](https://modelcontextprotocol.io/extensions/overview)
> nurodytą dabartinį etapą.

## Šaltinių kilmė

Etapai ir jų datos:

- [Plėtinių apžvalga](https://modelcontextprotocol.io/extensions/overview),
  – kiekvieno etapo žymos šaltinis ir beta aprašas. Jos istorijoje
  `modelcontextprotocol/modelcontextprotocol` nurodytos žymų datos:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29 – įgūdžiai ir serverio
  kortelės) bei `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20 – įvykiai).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  „Perkelti įgūdžių specifikaciją į specifikacijos/beta versiją/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  „Pridėti įvykių plėtinio specifikaciją beta versijoje“, 2026-11-19.
- SEP užklausų datos paimtos iš GitHub:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  ir [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Procesai ir taisyklės:

- Įgūdžiai:
  [apžvalga](https://modelcontextprotocol.io/extensions/skills/overview) ir
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (galimybių derinimas L35-67, įgūdžių URI L196-205, vientisumas L476-512,
  saugumo aspektai L921-958).
- Serverio kortelės:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) ir
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (žinomas URI L20-31, katalogo įrašai L33-43, kliento procesas L102-126,
  nuoseklumas L146-179, talpinimo vieta L181-200, transporto saugumas
  L287-290).
- Įvykiai:
  [apžvalga](https://modelcontextprotocol.io/extensions/events/overview) ir
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (įvadas L11-17, atsarginis variantas L78, apklausos žymeklis L281, spragos L689,
  nepatikimos naudingosios apkrovos L823-831, autorizavimas L837-843).
- Tiekėjo įgūdžiai:
  [Įgūdžių naudojimas su Microsoft Foundry agentais (peržiūros)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  AR GALIMA naudoti šią funkciją su per MCP teikiamais įgūdžiais, NEPATVIRTINTA.
- SDK palaikymas: įdiegto `mcp==2.3.0` paketo paieškoje pagal metodo
  pavadinimus ir anksčiau nurodytus plėtinių identifikatorius atitikmenų nerasta.

Grįžti į [laboratoriją](README.md) arba į [bendruomenės indėlio puslapį](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->