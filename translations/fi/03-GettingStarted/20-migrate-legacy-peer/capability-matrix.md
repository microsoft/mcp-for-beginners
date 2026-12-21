# Ominaisuusmatriisi: mitä kukin kieli todistaa

Tämä oppitunti kohdistuu määritykseen [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tällä sivulla näytetään, mitkä MCP:n `2026-07-28` toiminnot tämä kurssi todentaa kussakin
kielessä ja miten. Jokainen solu on jokin seuraavista:

- **Testattu**: esimerkkien CI-putken testi suorittaa toiminnon ja epäonnistuu
  oikeasta syystä. Solussa mainitaan testi.
- **Ei tuettu odotetusti**: kiinnitetty SDK ei tarjoa ominaisuutta. Tämä on
  tunnettu rajoitus, ei virhe.
- **Ei toteutettu**: kurssilla ei ole esimerkkiä tälle parille. Solussa kerrotaan
  syy.
- **VAHVISTAMATON**: esimerkki tai katkelma on olemassa, mutta mikään tämän repositorion testi
  ei suorita toimintoa. Solussa kerrotaan syy.

Go on mukana vain vertailusarakkeena. Kurssilla ei ole Go-osiota, joten Go-soluja ei
arvioida. Katso [Go- ja Ruby-viitemuistiinpanot](cards/reference-go-ruby.md).

Tarkistettu viimeksi 2026-12-05 tiedostossa [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 Node-sovittimen 2.1.2 kanssa, C# 2.4.1, Java
2.2.0 ja Rust `rmcp` 3.12.1. Kaikki ”Testattu”-solut läpäisivät paikallisen esimerkkien CI-ajon
2026-12-04 ja 2026-12-05.

> [!IMPORTANT]
> Tämä matriisi ei takaa kaikkia soluja. Java 2.2.0:n uudenaikaisessa rajapinnassa ei ole Tasks-tukea,
> kaksi isännöityä Foundry-päätepistettä ei vahvista protokollaversiota, eikä
> kurssilla ole Go-moduulia. Määritä tämä sivu uudelleen vain tunnisteellisen vakaan
> MCP-version perusteella.

## Ydinprotokolla

| Toiminto | Python | TypeScript | C# | Java | Rust | Go (viite) |
| --- | --- | --- | --- | --- | --- | --- |
| Yhteinen yhdeksänvaiheinen protokollatapahtumien jälki: etsintä, `_meta`, `-32022`, `tools/list` ensimmäisenä uudenaikaisena pyyntönä, tunnistetiedot valinnaisia | Testattu: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) versiota vasten `solution/python` | Testattu: `npm test` suoritetaan `test_transcript.py` versiota vasten `solution/typescript` | Testattu: `test_transcript.py` versiota vasten `solution/dotnet` | Testattu: `test_transcript.py` versiota vasten `solution/java` | Testattu: `test_transcript.py` versiota vasten `solution/rust` | Vain viite |
| Tilattomat kahvat sidottuina kutsujaan replikoiden välillä (M1) | Testattu: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | Testattu: sama komentosarja käyttäen `npm test` | Testattu: sama komentosarja käyttäen `solution/dotnet` | Testattu: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | Testattu: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | Vain viite |
| Versiotarkistus jokaiselle stdio-pyynnölle (M2) | Testattu: `17 test_protocol.py` | Testattu, nimetyllä kiertotavalla: SDK 2.4.0 `serveStdio` tarkistaa vain ensimmäisen pyynnön. Katso [TypeScript-kortti](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | Testattu: `17 test_protocol.py` | Testattu: `17 test_protocol.py` | Testattu: `17 test_protocol.py` | Vain viite |
| SDK-asiakas kiinnittää version (`ProtocolVersion`, tyhjäksi sallittu rakenteinen tuloste, annotoitu sisältö) | Testattu: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | Testattu: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | Testattu: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | VAHVISTAMATON: Java-kortissa esitellään uudenaikainen asiakas, mutta testit kattavat vain palvelimen ja URL-asiakkaan | Testattu: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | Vain viite |
| Vanhan vertaisversion varatoiminto, huomaamattoman version alentamisen esto, ei tuettu vs. epäonnistunut (oppitunti 3.20) | Testattu: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 25 testiä, mukaan lukien päivätyn etänäytön tarkistukset | Testattu: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` tapausta, mukaan lukien käyttöoikeusvirhe, joka ei koskaan alenna versiota, sekä virheellinen `structuredContent` | Testattu: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 tarkistusta; SDK siirtyy stdio- `-32010` koetilanteessa varatoimintoon, joten laboratorioympäristön kääre hylkää sen | Testattu: [`solution/java`](solution/java/README.md), 19 JUnit-testiä SDK 2.2.0:n uudenaikaiselle rajapinnalle; automaattista varatoimintoa ei ole, joten version alentaminen on nimenomaisesti valittava ja tiukka asiakas ilmoittaa virheestä | Testattu: [`solution/rust`](solution/rust/README.md), 13 `cargo test` tapaukset; `Discover` kieltäytyy `-32010`, `Auto` siirtyy varatoimintoon | Vain viite |
| Ylävirran vaatimustenmukaisuus, `0.2.0-alpha.12` osoitteessa `c37eec8` | Testattu: 32 vaadittua SDK-asiakastapausta ja molempien roolien negatiiviset kontrollit kohdassa [`conformance.yml`](../../../../.github/workflows/conformance.yml). Viitekoejärjestely läpäisee 37/vaadittua palvelintapausta ilman vertailutasoa; tämä ei sertifioi kanonista koripalvelinta, jossa on edelleen 29 tarkistusta, joiden tunnisteena on `not implemented in lesson scope`. [Yksi asiakastestikokonaisuuden valekohde on nimenomaisesti vanha](../../.github/conformance/README.md#sdk-client-and-negative-client) | Ei toteutettu: suunnittelun mukaan vain yksi kanoninen kieli | Ei toteutettu: suunnittelun mukaan vain yksi kanoninen kieli | Ei toteutettu: suunnittelun mukaan vain yksi kanoninen kieli | Ei toteutettu: suunnittelun mukaan vain yksi kanoninen kieli | Vain viite |

## Vuorovaikutusmallit

| Toiminto | Python | TypeScript | C# | Java | Rust | Go (viite) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, uusi pyyntötunnus, läpinäkymätön sidottu tila (M7) | Testattu: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | Testattu: `npm test` suoritetaan `18 test_protocol.py` | Testattu: `18 test_protocol.py` vastaan `solution/dotnet` | Ei toteutettu: Java 3.18 -esimerkki on vain URL-tilan asiakas | Ei toteutettu: Rust 3.18 -esimerkkiä ei ole; [Rust-kortissa](cards/rust.md) nimetään MRTR-tietoiset vastaustyypit | Vain viite |
| Tuntematon `resultType` hylätään; puuttuminen tarkoittaa täydellistä vain aiemmille vertaisversioille (M8) | Testattu: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Ei toteutettu | Ei toteutettu | Testattu: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) muuntaa yhden `resultType` | Ei toteutettu | Vain viite |
| URL-tilan kehotus: täsmällinen kohde, suostumus, ei ennakkohakua, tuloksen uudelleenyritys (m11) | Testattu: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Ei toteutettu | Ei toteutettu | Testattu (asiakkaiden yhdenmukaisuus): `UrlClientTest` ja `parity_check.py` | Ei toteutettu | Vain viite |
| `subscriptions/listen`: kuittaus, suodatus, uudelleenkuuntelu, ei toistoa; edistyminen kutsuvirrassa (M4, M9) | Testattu: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Ei toteutettu: lyhyt kuvaus pyytää TS- tai Python-esimerkkiä | Ei toteutettu | Ei toteutettu | Ei toteutettu | Vain viite |
| Yksityinen välimuisti valtuutuskontekstien yli; `listChanged` mitätöi kerran (m5) | Testattu: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | Testattu: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Ei toteutettu | Ei toteutettu | Ei toteutettu | Vain viite |

## Laajennukset

| Toiminto | Python | TypeScript | C# | Java | Rust | Go (viite) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (Vakaa) tekstivaihtoehdolla | Ei toteutettu | Testattu: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | Ei toteutettu | Ei toteutettu | Ei toteutettu | Vain viite |
| Tasks (Beeta): valitse käyttöön, kysely, `tasks/update`, peruutus, kutsujan sidonta, uudelleenkäynnistys (M6) | Testattu: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | Ei toteutettu | Testattu: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) käyttäen `ModelContextProtocol.Extensions.Tasks` | Ei tuettu odotetusti: Java SDK 2.2.0:n uudenaikaisessa rajapinnassa ei ole Tasks-tukea | Ei toteutettu | Vain viite |
| Laajennuksen neuvottelu laajennuksen kanssa ja ilman sitä (m1) | Testattu: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | Ei toteutettu | Testattu: `SelfTest.cs` | Ei tuettu odotetusti: Java-laajennusta ei testata | Ei toteutettu | Vain viite |
| Tapahtumat (Beeta) valinnainen | Testattu: `test_events.py` | Ei toteutettu | Ei toteutettu | Ei toteutettu | Ei toteutettu | Vain viite |
| Yrityksen hallinnoima valtuutus ja asiakastunnistetiedot (Vakaa) | Testattu: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testattu: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), vain ydinsopimus | Ei toteutettu | Ei toteutettu | Ei toteutettu | Vain viite |

## Siirto, yhdyskäytävä ja valtuutus

| Toiminto | Python | TypeScript | C# | Java | Rust | Go (viite) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` vastaavat runkoa; `400` käyttäen `-32020` (m4) | Testattu: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | Testattu: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Ei toteutettu | Ei toteutettu | Ei toteutettu | Vain viite |
| Välitetyt otsakkeet eivät koskaan valtuuta; käyttöoikeuden epääminen ja lisävarmennus | Testattu: `test_gateway.py` | Testattu: `gateway.test.ts` | Ei toteutettu | Ei toteutettu | Ei toteutettu | Vain viite |
| W3C-jäljityskonteksti siirtymän läpi (m2) | Testattu: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Testattu: `gateway.test.ts` | Ei toteutettu | Ei toteutettu | Ei toteutettu | Vain viite |
| RFC 9207 `iss` tarkistus ennen tunnuspyyntöä (m7) | Testattu: `test_gateway.py` lisävarmennustestit; `test_enterprise_auth.py` | Testattu: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | Ei toteutettu | Ei toteutettu | Ei toteutettu | Vain viite |
| Ensin CIMD, DCR yhteensopivuuden varatoimintona (D4, m8) | Testattu: `test_enterprise_auth.py` rekisteröintitestit | Testattu: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | Ei toteutettu | Ei toteutettu | Ei toteutettu | Vain viite |

## Etähavainnot

Päivänä **2026-12-05 klo 01:47 UTC**, Python `mcp==2.3.0` havaitsi Microsoftin julkisen
Learn-päätepisteen. Päivätyt [tallenteet ja toistamisohje](remote-observations/README.md)
erottavat epäonnistuneen uudenaikaisen kokeilun nimenomaisesti valitusta vanhasta yhteydestä.

| Etäkäyttäytyminen | Näyttö ja tila |
| --- | --- |
| Heinäkuu `server/discover` | Havaittu ei-tuetuksi: HTTP 200 sisälsi `-32601`. Tiukka asiakas kieltäytyi alentamasta versiota; heinäkuun tukea ei vahvistettu. |
| Vanha alustus ja luettelon haku | Havaittu: erillinen yhteys neuvotteli **2025-06-18** ja listasi kolme julkista työkalua. Työkaluja ei kutsuttu. |
| Valtuutus, tilaukset, laajennukset ja työkalujen suoritus | VAHVISTAMATON: vain metatiedot; ilmoitettuja ominaisuuksia ei kokeiltu. |
| Foundry Toolboxin isännöidyt päätepisteet | VAHVISTAMATON: projektipäätepistettä tai tunnistetietoja ei käytetty. [3.16](../16-foundry-toolbox/README.md) ja [5.x Foundry toolbox](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) sisältävät edelleen varauksensa; niiden asiakkaat käyttävät CI:ssä paikallisia koejärjestelyjä. |
| Inspector, VS Code ja muut vuorovaikutteiset isännät | Tämä havainto ei vahvista niitä: siinä käytetään Python SDK -asiakasta, ei näitä isäntiä. |

Paikallinen `RemoteObservationTests` tarkistaa nämä tallenteet ottamatta yhteyttä
Microsoft Learn, mukaan lukien kielteinen väite, joka ei todista mitään heinäkuun
tueksi. Isännöity päätepiste voi muuttua SDK:sta tai näistä tilannekuvista
riippumatta; älä nosta havaintoa protokollatakuuksi.

## Näin päivität tätä sivua

1. Lisää tai muuta solua vain, jos mukana on testi, jonka esimerkkien CI suorittaa, tai jos esität
   VAHVISTAMATTOMAN syyn.
2. Kirjaa päivämäärä ja tarkistamasi SDK-versiot.
3. Jos SDK:hon lisätään ominaisuus, joka oli **Odotetusti ei tuettu**, muuta solua
   vasta, kun testi läpäisee.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->