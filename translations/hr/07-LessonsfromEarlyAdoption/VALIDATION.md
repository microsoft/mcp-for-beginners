# Dokazi o provjeri modula 07

**Provjereno:** 2026-12-03. **Opseg:** izvorni tekst na engleskom i novi lokalni Python
uzorkom `07-LessonsfromEarlyAdoption` samo. Ovaj zapis ne potvrđuje
druge module, prevedene kopije, vanjske poslužitelje ni produkcijske implementacije.

## Rezultat

Zamjenski Python poslužitelj i klijent rade s izvornim službenim
`mcp==2.3.0` paketom. **Devet integracijskih testova prošlo je** nakon vraćanja
izravnih ovisnosti s fiksnim verzijama u svježe okruženje. Testovi provjeravaju stvarne
stdio podprocese i neobrađene zahtjeve novog formata, a ne lažirani SDK.

Tri poslovna scenarija služe kao ilustracije. Prethodno navedeni rezultati za korisnike
i tvrdnje o usklađenosti nisu potkrijepljeni dokazima u
člancima te su uklonjeni. Stvarni ishodi za korisnike ostaju **NEPROVJERENI**.

## Dokazi za nalaze i zamjene

Izvorne poveznice u nastavku fiksirane su na pregledanu osnovnu verziju,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`, a ne na granu koja se stalno mijenja.

| Nalaz | Dokazi iz izvornika | Rješenje i dokazi |
| --- | --- | --- |
| 07-01: Nepotkrijepljene tvrdnje o korisnicima i brojčanim rezultatima | [Tvrdnja o rezultatu](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) navodi smanjenje troškova od 30 % i poboljšanje dosljednosti od 45 %; [tvrdnja o financijskom rezultatu](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) navodi 40 % bržu implementaciju. Uz te brojke nisu navedeni studija, konkretan korisnik, skup podataka ni metoda mjerenja. | **NEPROVJERENO**, nisu izmjereni rezultati. [README.md](README.md) sada navodi da su scenariji izmišljeni, zadržava pouke iz područja i određuje kako bi se rezultati mogli mjeriti. Ne iznose se zamjenske brojke o uspješnosti. |
| 07-02: Fragment koda za Python nije izvršiv primjer službenog SDK-a | [Izvorni uvozi i rukovatelji](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) upotrebljavaju `modelcontextprotocol.create_server`, `ServerConfig`, kao i nedefinirane rukovatelje aplikacije. U čistom okruženju sa službenim SDK-om, `find_spec("modelcontextprotocol")` uspješno se `None`; `mcp.server.mcpserver.MCPServer` uvezao. | Zamijenjeno s [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) i [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), koji se temelje na [službenom primjeru registracije](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), uz stvarne stdio testove. |
| 07-03: Fragment za zdravstvo i tvrdnja o usklađenosti nemaju izvršivu osnovu | [Izvorni C# fragment](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) upotrebljava `MCPHostClient`, `EncryptionLevel.Medical`, i `HIPAACompliantAuthProvider` bez implementacije projekta/paketa, a zatim tvrdi da je u potpunosti usklađen s HIPAA-om. | Zamijenjeno izvršenim alatom za sintetičke zdravstvene reference. Klinička korisnost i usklađenost ostaju **NEPROVJERENE**; nije provedena klinička ni pravna procjena. Ne tvrdi se da je uklonjeni fragment bio kompiliran. |
| 07-04: Fragment za financije nema izvršivu implementaciju | [Izvorni fragment Java koda](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) referencira `org.mcp`, `SOCCompliantAccessControl`, kao i pružatelje specifične za aplikaciju, bez izvornog koda ili manifesta za izgradnju. | Zamijenjeno ograničenom decimalnom aritmetikom preko MCP-a. Testovi obuhvaćaju poznati rezultat, nulte/pune vjerojatnosti i oporavak, maksimalnu izloženost, zaokruživanje polovice centa i nevaljan unos. Kompilacija starog Java fragmenta **NEPROVJERENA**; u ovom modulu nije postojao cjelovit Java projekt. |
| 07-05: Rekonstruirani primjeri Playwrighta i Azurea nisu izvršive implementacije izdavača | [Izvorni kod preglednika](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) upotrebljava `createServer` iz odjeljka `modelcontextprotocol`; [Azure](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) prikazuje upravljani hosting i `mcp.microsoft.com/v1` prilagođeni resurs bez implementacije. | Zamijenjeno poveznicama na izvorni kod izdavača i konkretnim granicama eksperimenta. Izvorni kod za [Playwright](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) navodi njegov stvarni paket. Izvorni kod za [Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) razlikuje servisne alate od udaljenog hostinga. Nijedna vanjska implementacija nije izvršena. |
| 07-06: Upute za postavljanje uključuju neusklađene pakete i zastarjele smjernice za hostove | [Izvorni vodič dobavljača](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) upućuje konfiguraciju za VS Code na `settings.json`; u redcima 278, 319 i 338 navedeni su stari nazivi paketa za MarkItDown, Playwright i Dev Box. | [Prerađeni vodič](microsoft-mcp-servers.md) povezuje na aktualne smjernice za hostove i fiksirane dokaze izdavača. Ispravni dokumentirani identifikatori su Python `markitdown-mcp`, npm `@playwright/mcp`, kao i naziv naveden u direktoriju `@microsoft/devbox-mcp`. Instalacija ostaje **NEPROVJERENA**; neprikvačene naredbe za instalaciju jednim klikom uklonjene su, umjesto da budu neprimjetno zamijenjene. |
| 07-07: Stara naredba za Foundry nije aktualna uputa za servis | [Izvorno postavljanje Foundryja](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) instalira eksperimentalnu implementaciju temeljenu na Gitu. | Obavijest [izdavača](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) izričito označava te informacije zastarjelima i upućuje čitatelje na udaljeni pretpregled. Vodič sada zadržava tu razliku. Dostupnost pretpregleda i podrška za protokol ostaju **NEPROVJERENE**. |
| 07-08: Opisi vanjskih poslužitelja preuveličavaju kompatibilnost i rezultate | [Izvorni pregled](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) iznosi tvrdnje o učinku u stvarnom svijetu bez mjerenja; [anegdota o pregledniku](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) tvrdi da je generirani test prošao iz prvog pokušaja, bez izvršivog artefakta. | Svaka vanjska integracija sada ima izričito navedenu granicu **NEPROVJERENO** izvršavanja protokola. Opisi izvora nisu rezultati otkrivanja, sigurnosne potvrde ni dokazi o izmjerenoj produktivnosti. Uklonjeni su nedostupna atribucija SQL bloga i nepotkrijepljene anegdote./Ovo su nalazi o dokumentaciji i ponovljivosti uzoraka. Ovaj zapis |

ne objavljuje privatne informacije o ranjivostima niti tvrdi da je provedena iscrpna
sigurnosna procjena.
Izvori i provjere verzija

## Službeni URL

najnovije specifikacije [preusmjeravao je na](https://modelcontextprotocol.io/specification/latest)
tijekom ovog pregleda. Verzijski `2026-07-28.md` zapis promjena
[definira zahtjeve bez stanja, otkrivanje, metapodatke rezultata, polja predmemorije i promjene kodova pogrešaka upotrijebljene u testovima.](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
Oznaka službenog Python SDK-a
razriješena je putem Git Reference API-ja na GitHubu

u commit `v2.3.0` Instalirani paket prijavio je verziju
. Poveznice na izvorni kod za registraciju, promptove, `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
otkrivanje i primjere upotrebe nalaze se u `2.3.0`README-u uzorka
Domenske testne podatke i formulu čini izvorni nastavni kod. [Opisi vanjskih mogućnosti provjereni su prema ovim izvorima izdavača:](samples/python/README.md).
Repozitorij izdavača

Pregledana revizija

| Izvor | README.md | Direktorij |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [i](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [README za Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) README.md [README.md](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [MCP README](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [Obavijest o zastarijevanju](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [Opisi za Dev Box, SQL i Microsoft 365 Agents Toolkit pripisani su](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [Microsoftovu direktoriju, a ne pregledu njihovih implementacija.](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Ne tvrdi se da je bilo koja od deset vanjskih integracija pokrenuta.
Ponovno izvođenje lokalnih provjera
U PowerShellu, iz korijena repozitorija:

## U zabilježenom pokretanju virtualno okruženje smješteno je u pohranu artefakata

sesije, umjesto da bude predano u repozitorij. Naredbe su upotrebljavale apsolutnu

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

putanju do izvršne datoteke Pythona u tom okruženju; gore navedena inačica s relativnom putanjom
jednakovrijedan je tijek rada za suradnike.
Provjera
Uočeni rezultat

| Okruženje izvođenja | Windows x64, CPython |
| --- | --- |
| Vraćanje ovisnosti u svježe okruženje | Izlazni kod 0; `3.13.17` |
| Izlazni kod 0; | Kompilacija Pythona `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Izlazni kod 0 `No broken requirements found.` |
| Pytest | Izlazni kod 0; |
| Dokumentirani klijent | Izlazni kod 0; uočena polja u nastavku `9 passed` |
| Lint za Markdown | Izlazni kod 0; CLI |
| , pogon | Uočena polja klijenta `0.24.2`izvadak, a ne cjelovit izlaz `0.42.2` |

Izvorni kod (Integracijski testovi):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

potvrđuju: [Stvarno otkrivanje s poslužitelja uz isključenu predmemoriju, nakon čega slijede provjere tipiziranih](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) mogućnosti, alata, resursa i promptova.

- Obje teme podrške i oznake za ljudski pregled, fiksni zdravstveni testni podaci
  i očekivani gubitak.
- Pet graničnih slučajeva za financije, uključujući nulte
  i pune granice gubitka, maksimalnu `"12.00"` izloženost te zaokruživanje polovice naviše na pola centa.
- Izričite pogreške za nepoznati/nedostajuće argumente testnih podataka i četrnaest nevaljanih
  financijskih vrijednosti, uključujući nefinite, negativne, izvan raspona,
- preveliku preciznost, pogrešan tip, znanstveni zapis i završni novi redak./JSON-RPC pogrešku za nedostajući resurs
  Cjelovit dokumentirani klijent kao zaseban proces.
  Neobrađeno otkrivanje i popisi putem stdio sučelja
- bez inicijalizacije `-32602`.
- obvezna polja rezultata
- i predmemorije, metapodaci identiteta poslužitelja te nepodržana verzija **Neobrađeni zahtjevi neovisni su o serijalizaciji klijenta više razine.**, Ovo nije iscrpno testiranje sukladnosti protokolu.
  Neovisna provjera putem Inspector CLI-ja `-32022`.

Dana 2026-12-03 službeni Inspector CLI prijavio je verziju
i

## uspješno izlistao i pozvao alate novog poslužitelja u

modernom `2.17.0` načinu rada.
Provjerena je kopija izvornog koda samo za čitanje pri **Node.js je prijavio** . Ovo je dokaz za taj CLI izgrađen iz
izvornog koda
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
a ne za objavljeni npm paket, korisničko sučelje preglednika ili reviziju stabla izvornog koda Inspectora. `v26.14.0`Oba su poziva završila s izlaznim kodom nula. **vratio je tri alata:**,
, i

Poziv `tools/list` vratio je
`lookup_support_article`, `get_training_case`, i `estimate_demo_expected_loss`.
Naredbe u nastavku upotrebljavaju isto Python okruženje kao i gore. Postavite `estimate_demo_expected_loss` na `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`izvršnu datoteku Nodea, `formula_version="demo-el-v1"`.

na `$node` izgradnju iz izvornog koda, a
na postojeći privatni privremeni `$inspector` direktorij koji sadrži
`clients\cli\build\index.js`s `$artifacts` . Konfiguracija i stanje ostaju
u tom privremenom direktoriju, a ne u konfiguraciji Inspectora drugog korisnika. `inspector-client.json` čuva decimalne ulaze kao nizove, umjesto da se oslanja na `{}`pretvorbu vrijednosti
. Svaka naredba pokreće vlastiti stdio proces poslužitelja.

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` Zabilježeno pokretanje pohranilo je potpune JSON datoteke s rezultatima i pripadajuće
, i/u pohranu artefakata sesije. Raščlanjeni
rezultati provjereni su kako bi sadržavali točno tri alata i uspješan sintetički
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`rezultat očekivanog gubitka od
`module07-inspector-loss.stderr.log` Time se dodaju dokazi iz više klijenata samo za lokalni poslužitelj. Ne provjeravaju se
vanjske integracije, HTTP, tijekovi rada korisničkog sučelja ni potpuna sukladnost protokolu.
Ograničenja i tekuća provjera valjanosti `"12.00"`.

NEPROVJERENO
HTTP prijenos i zaglavlja, udaljena OAuth

## autorizacija, implementacija u oblaku,

**tijekovi rada preglednika, integracije s bazama podataka EHR-a,:** pozivi pružateljima,/klinička učinkovitost, valjanost modela rizika, usklađenost, revizije vanjskih poslužitelja,
izvršavanje izvan sustava Windows i verzije okruženja izvođenja osim CPythona/. Ništa od navedenog nije bilo potrebno niti je provjereno u lokalnim testovima.
Ovisnosti su izravno fiksirane verzijama, ali ne čine potpunu tranzitivnu zaključanu datoteku.
Za buduću dostupnost paketa i buduća čista vraćanja ovisnosti potrebni su novi dokazi.
`3.13.17`Prolazak ovih provjera ne potvrđuje buduću aktualnost ni sigurnost.

Ugovor o provjeri valjanosti sastoji se od
, naredbe pytest
iznad i dokumentirane naredbe klijenta. Dostavljen je

odgovornom vlasniku koordinacije korijenskog CI-ja; ova promjena ograničena na modul ne uređuje tijekove rada korijena `requirements-test.txt`niti tvrdi da su oni pokrenuti.
Promjene na engleskom koje zahtijevaju uobičajeno automatsko ponovno prevođenje:
, i
Nijedna datoteka u

ni
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`nije promijenjena.
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
No files under `translations/` or `translated_images/` were changed.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->