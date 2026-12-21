# Usporedba vještina, kartica poslužitelja i događaja

> Ova lekcija cilja na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Vještine, kartice poslužitelja i događaji službena su MCP proširenja. Sva tri su
u **Beta**: "Stvarna uporaba je dobrodošla. Prekidne promjene su dokumentirane." Svako od njih
lako je zamijeniti s nečim što nije, a nijedno od njih ne daje dopuštenje
za bilo kakvo djelovanje. Ova stranica objašnjava što svako od njih standardizira, kako funkcionira njegov tijek
i što ono ne dokazuje.

Zamislite hotel. Vještina je tiskani postupak koji vam daje recepcija,
s pečatom recepcije koja vam ga je uručila. Kartica poslužitelja je natpis ispred
ulaza. Događaj je poziv recepcije u vašu sobu kada stigne paket. Pročitali biste
postupak prije nego što ga slijedite, usporedili natpis s osobom na
recepciji i ipak sami odlučili hoćete li sići po paket.

Proširenja su prema zadanim postavkama isključena. Poslužitelj oglašava proširenje u
`server/discover`, a klijent ga koristi tek nakon što ga uključi i vidi tu
Python SDK koji ova laboratorijska vježba fiksira na određenu verziju, `mcp==2.3.0`, nema ugrađenu
podršku ni za jedno od ta tri proširenja: pretraživanjem njegova izvornog koda ne pronalaze se `skills/list`,
`skills/get`, `events/list`, `events/poll`, ni `server-card`. Zato je
jedini dio ove stranice koji se može pokrenuti neobvezna Kartica poslužitelja, koju laboratorijska vježba
implementira ručno.

## Ukratko

| | Vještine | Kartice poslužitelja | Događaji |
| --- | --- | --- | --- |
| **Proširenje** | `io.modelcontextprotocol/skills` | MCP Server Card, vrsta medija `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Faza** | Beta, odredište još nije navedeno | Beta, odredište još nije navedeno | Beta, odredište još nije navedeno |
| **Oznaka Beta na pregledu proširenja od** | 2026-10-29 (specifikacija je također prešla na `specification/beta/` tog dana) | 2026-10-29 | 2026-11-20 (specifikacija je dodana u fazi Beta 2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), dovršen. Otvoren 2026-04-23, spojen 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), dovršen. Otvoren 2026-01-21, spojen 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), dovršen. Otvoren 2026-10-05, spojen 2026-11-19. |
| **Što standardizira** | Posluživanje Agent Skillsa putem MCP-a: `skills/list`, `skills/get`, neobavezno `resources/directory/read`, te unos vještine s početnim metapodacima i manifestom sažetaka datoteka. Datoteke se čitaju pomoću `resources/read`. | JSON dokument koji opisuje identitet i pojedinosti povezivanja jednog poslužitelja prije povezivanja; pronalazi se putem AI kataloga na `/.well-known/ai-catalog.json` | Pretplata na događaje iz uzvodnog sustava s argumentima: `events/list`, zatim dohvaćanje (`events/poll`), slanje (`events/stream`)ili isporuka putem webhooka (`events/subscribe`) s nastavkom od prethodno spremljenog pokazivača |
| **Tko ga poslužuje** | Povezani MCP poslužitelj putem vaše MCP veze | Operater poslužitelja na HTTP izvoru. Katalog može upućivati na kartice na drugim domenama. | Povezani MCP poslužitelj koji povezuje uzvodni sustav, kao što su pošta ili incidenti |
| **Kada ga čitate** | Nakon što `server/discover` oglašava proširenje, kada domaćin sastavlja popis vještina ili model odnosno korisnik odabere vještinu | Prije povezivanja s udaljenim HTTP poslužiteljem, primjerice radi konfiguriranja veze | Nakon što `server/discover` oglašava proširenje, kada se pretplatite i svaki put kada stigne događaj |
| **Što ne dokazuje** | Da je vještina sigurna ili da ju je napisala osoba za koju mislite da jest. Sažeci dokazuju da se datoteka podudara s unosom, a ne da je išta od toga pouzdano. Naziv vještine ne potvrđuje autorstvo ni preporuku. | Ništa mjerodavno. Klijenti NE SMIJU smatrati sadržaj kartice mjerodavnim za sigurnosne odluke ili odluke o kontroli pristupa. Podrška za proširenja može se razlikovati ovisno o korisniku. Kartica ne navodi alate. | Da je sadržaj istinit ili siguran. Sadržaji su nepouzdani, kao i rezultati alata. Primanje događaja nikada ne ovlašćuje agenta na djelovanje. |
| **Nije isto što i** | Vještine dobavljača, kao što su [vještine u agentima Microsoft Foundryja (pretpregled)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), koje izrađujete i verzionirate unutar tog proizvoda. Vještine iz lokalnog datotečnog sustava, za koje domaćini NE SMIJU dopustiti da ih oponaša vještina koju poslužuje MCP. Alat, koji se izvršava na poslužitelju umjesto da daje upute modelu. | Registar `server.json`, u koji izdavač šalje sadržaj u MCP Registry pod autentificiranim prostorom imena. `server/discover`, koji je aktivan i specifičan za vezu. Katalog alata za pojedinog korisnika koje smijete pozivati. | `notifications/tools/list_changed` i ostatak obitelji `list_changed` , koji samo navode da se popis promijenio i ne sadrže argumente, sadržaj ni pokazivač. `notifications/resources/updated`. Zadaci, koji prate operaciju koju je klijent sam pokrenuo. |
| **Podrška u `mcp==2.3.0`** | Nema | Nema. Ova laboratorijska vježba dohvaća i provjerava kartice vlastitim kodom. | Nema |
| **U ovoj laboratorijskoj vježbi** | Uspoređuje se ovdje, ne pokreće | Neobavezna [Beta vježba](README.md#elective-check-a-server-card-against-serverdiscover) | Uspoređuje se ovdje, ne pokreće |

Usporednu analizu unosa registra, kartice poslužitelja, `server/discover`i `tools/list`
pogledajte
[Četiri načina upoznavanja s poslužiteljem](README.md#four-ways-to-learn-about-a-server).

## Otkrivanje vještina vezano uz izvor

Identitet vještine čini par: oznaka poslužitelja koju je dodijelio domaćin, a koji ju je poslužio,
i URI vještine. Dva poslužitelja mogu posluživati
`skill://refunds/SKILL.md`, a pritom se radi o dvjema nepovezanim vještinama.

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

1. Poslužitelj objavljuje `resources` i `io.modelcontextprotocol/skills` u
   `server/discover`. Klijenti pozivaju `skills/list` i `skills/get` tek nakon što
   vide tu objavu.
2. `skills/list` vraća početne metapodatke svake vještine i potpuni manifest
   njezinih datoteka sažetaka SHA-256 i veličina. Ako domaćin ima samo URI,
   `skills/get` vraća taj jedan unos. Nepoznati URI vraća `-32602`.
3. Kada domaćin čita navedenu datoteku, MORA provjeriti njezinu veličinu i sažetak te
   NE SMIJE upotrebljavati sadržaj koji se ne podudara. Također MORA usporediti
   `SKILL.md` početne metapodatke s unosom.
4. Domaćini MORAJU označiti sadržaj vještine s podrijetlom od poslužitelja na mjestu na kojem
   ulazi u kontekst modela i MORAJU identificirati poslužitelje oznakom koju dodjeljuje domaćin,
   a ne pomoću `serverInfo.name`.
5. Ako domaćin pohranjuje odobrenje, MORA ga povezati sa svakim `uri` i
   `digest` u unosu. Drugačiji skup znači da se odobrenje opoziva, a
   domaćin MORA ponovno zatražiti odobrenje prije učitavanja ili izvršavanja.

Otkrivanje nije dopuštenje. Domaćini MORAJU tretirati sadržaj vještine kao nepouzdan unos
i NE SMIJU mu davati veći autoritet od ostalog konteksta. Izvršavanje koda na strani domaćina
i polje `allowed-tools` zahtijevaju izričito odobrenje za svaku vještinu. Specifikacija
dopušta domaćinima da učitavanje uvjetuju odobrenjem; praksa ove laboratorijske vježbe jest
to činiti i ponovno zatražiti odobrenje svaki put kada se manifest promijeni.

Vježba [Vještine](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
provjerava svaki numerirani korak u odnosu na zabilježene snimke u
`SkillsElectiveTests` u
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
U ovoj laboratorijskoj vježbi nema aktivnog `skills/list` poslužitelja.

## Dohvaćanje javne Kartice poslužitelja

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

1. Klijenti koji provode otkrivanje na razini domene TREBALI BI pokušati
   `/.well-known/ai-catalog.json`.
2. Unos Kartice poslužitelja sadrži `identifier`, a `type` od
   `application/mcp-server-card+json`, te točno jedno od `url` ili `data`.
3. Klijent TREBA slati `Accept: application/mcp-server-card+json` kada
   dohvati karticu. Poslužitelj MOŽE smjestiti svoju karticu na
   `<streamable-http-url>/server-card`.
4. U produkciji hostirane kartice MORAJU koristiti HTTPS. HTTP je namijenjen samo lokalnom razvoju,
   zbog čega se ova neobvezna vježba oslanja na `127.0.0.1`.
5. Klijenti TREBALI BI provjeriti tvrdnje kartice u odnosu na aktivnu vezu i
   dati prednost vrijednostima tijekom izvođenja kada se one razlikuju. Klijenti NE SMIJU smatrati sadržaj kartice
   mjerodavnim za sigurnosne odluke ili odluke o kontroli pristupa.

Otkrivanje nije dopuštenje. Kartica je javni opis unaprijed. Ona
ne navodi alate, nije specifična za pojedinog korisnika, a podrška za proširenje
dogovara se u `server/discover`.

## Isporuka događaja iz uzvodnog sustava

Ovaj slijed prikazuje isporuku putem dohvaćanja. Slanje i isporuka putem webhooka daju isti
oblik događaja.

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

1. Klijent NE SMIJE slati zahtjeve `events/*` poslužitelju koji nije
   oglasio proširenje.
2. `events/list` opisuje svaku vrstu događaja. Klijent se pretplaćuje koristeći naziv
   i argumente, a `null` pokazivač znači „započni od sada”.
3. Svaki događaj je `{eventId, name, timestamp, data, cursor}`. Klijent
   pohranjuje pokazivač i nastavlja od njega.
4. `truncated: true` znači da su neki događaji možda preskočeni. Klijenti TREBALI BI to tretirati
   kao prazninu i pohraniti novi pokazivač.
5. Sadržaje MORA tretirati s istim oprezom kao rezultate alata, a
   klijenti BI ih TREBALI očistiti ili izolirati prije nego što dospiju do modela.

Otkrivanje nije dopuštenje. Primanje događaja ne ovlašćuje agenta na
djelovanje. Njegovi naknadni pozivi alata prolaze uobičajenu MCP autorizaciju, a u
domaćinu poput ovog iz laboratorijske vježbe i isti postupak odobravanja alata.

> [!NOTE]
> Ova tri tijeka u fazi su Beta i neobvezna su. Nisu vam potrebna za završetak
> laboratorijske vježbe. Pogledajte [pregled proširenja](https://modelcontextprotocol.io/extensions/overview)
> da biste provjerili trenutačnu fazu prije nego što se oslonite na bilo koje od njih.

## Podrijetlo izvora

Faze i datumi faza:

- [Pregled proširenja](https://modelcontextprotocol.io/extensions/overview),
  izvor je svake oznake faze i opisa faze Beta. U povijesti se na
  `modelcontextprotocol/modelcontextprotocol` navode datumi oznaka:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills i Server
  Cards) te `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  „Premještanje specifikacije Skills u specifikaciju/beta/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  „Dodavanje specifikacije proširenja Events u fazi Beta”, 2026-11-19.
- Datumi SEP zahtjeva za povlačenje preuzeti su s GitHuba:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  i [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Tijekovi i pravila:

- Skills:
  [pregled](https://modelcontextprotocol.io/extensions/skills/overview) i
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (pregovaranje o mogućnostima L35-67, URI-ji vještina L196-205, cjelovitost L476-512,
  sigurnosna razmatranja L921-958).
- Kartice poslužitelja:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) i
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known URI L20-31, unosi kataloga L33-43, tijek klijenta L102-126,
  dosljednost L146-179, hostirana lokacija L181-200, sigurnost prijenosa
  L287-290).
- Događaji:
  [pregled](https://modelcontextprotocol.io/extensions/events/overview) i
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (uvod L11-17, rezervna mogućnost L78, pokazivač dohvaćanja L281, praznine L689,
  nepouzdani sadržaji L823-831, autorizacija L837-843).
- Vještine dobavljača:
  [Upotreba vještina s agentima Microsoft Foundryja (pretpregled)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  Nije POTVRĐENO može li ta značajka koristiti vještine koje poslužuje MCP.
- Podrška SDK-a: pretraživanjem instaliranog `mcp==2.3.0` paketa za nazive metoda
  i identifikatore proširenja navedene iznad nisu pronađena podudaranja.

Povratak na [laboratorijsku vježbu](README.md) ili na [Doprinose zajednice](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->