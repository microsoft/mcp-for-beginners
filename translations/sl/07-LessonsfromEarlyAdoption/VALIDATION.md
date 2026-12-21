# Dokazi o preverjanju modula 07

**Preverjeno:** 2026-12-03. **Obseg:** angleški izvor in nova lokalna Pythonova
samo pod `07-LessonsfromEarlyAdoption` To poročilo ne potrjuje
drugih modulov, prevedenih kopij, zunanjih strežnikov ali produkcijskih uvedb.

## Rezultat

Nadomestni strežnik in odjemalec Python delujeta z uradnim
`mcp==2.3.0` paketom. **Devet integracijskih preizkusov je uspešno prestalo preverjanje** po obnovitvi
neposrednih odvisnosti z zaklenjenimi različicami v svežem okolju. Preizkusi izvajajo dejanske podprocese
stdio in surove sodobne zahteve, ne pa simuliranega SDK-ja.

Trije poslovni scenariji so ponazoritveni. Prej navedeni rezultati strank
in zagotovila glede skladnosti niso bili podprti z dokazi v
člankih in so bili odstranjeni. Resnični rezultati strank ostajajo **NEPREVERJENI**.

## Dokazi za ugotovitve in nadomestne rešitve

Spodnje povezave do izvirnih virov so vezane na pregledano osnovno različico,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`ne na spreminjajočo se vejo.

| Ugotovitev | Dokazi iz izvirnika | Rešitev in dokazi |
| --- | --- | --- |
| 07-01: Adopterji in številčni rezultati brez virov | [Trditev o podpornem rezultatu](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) navaja 30-odstotno zmanjšanje stroškov in 45-odstotno izboljšanje doslednosti; [finančni rezultat](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) navaja 40 % hitrejše uvedbe. Tem številkam niso priloženi nobena študija, navedba stranke, nabor podatkov ali metoda merjenja. | **NEPREVERJENO**, ne gre za izmerjene rezultate. [README.md](README.md) zdaj označuje izmišljene scenarije, ohranja njihove domenske nauke in določa, kako bi bilo mogoče meriti rezultate. Nadomestne številke o učinkovitosti niso navedene. |
| 07-02: Odlomek Python ni izvedljiv primer za uradni SDK | [Izvirni uvozi in obravnavalniki](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) uporabljajo `modelcontextprotocol.create_server`, `ServerConfig`, ter nedefinirane aplikacijske obravnavalnike. V čistem okolju z uradnim SDK-jem se je `find_spec("modelcontextprotocol")` uspešno `None`; `mcp.server.mcpserver.MCPServer` uvozilo. | Nadomeščeno z datotekama [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) in [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), zasnovanima na [uradnem primeru registracije](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), ter z dejanskimi testi stdio. |
| 07-03: Odlomek o zdravstvu in zagotovilo o skladnosti nimata izvedljive podlage | [Izvirni odlomek C# fragment](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) uporablja `MCPHostClient`, `EncryptionLevel.Medical`, in `HIPAACompliantAuthProvider` brez izvedbe projekta paketa/, nato pa trdi, da je zagotovljena popolna skladnost s HIPAA. | Nadomeščeno z izvedenim orodjem za sintetične reference v zdravstvu. Klinična uporabnost in skladnost ostajata **NEPREVERJENI**; klinična ali pravna presoja ni bila opravljena. Ni trditve, da je bil odstranjeni odlomek preveden. |
| 07-04: Finančni odlomek nima izvedljive implementacije | [Izvirni odlomek Java](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) se sklicuje na `org.mcp`, `SOCCompliantAccessControl`in ponudnike, specifične za aplikacijo, brez izvorne kode ali manifesta za gradnjo. | Nadomeščeno z omejeno decimalno aritmetiko prek MCP. Testi zajemajo znan rezultat, ničelno/popolne verjetnosti in okrevanje, največjo izpostavljenost, zaokroževanje polovice centa ter neveljaven vnos. Prevajanje starega odlomka Java je **NEPREVERJENO**; v tem modulu ni bilo celotnega projekta Java. |
| 07-05: Rekonstruirana primera Playwright in Azure nista izvedljivi implementaciji založnikov | [Izvirna koda brskalnika](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) uporablja `createServer` iz razdelka `modelcontextprotocol`; [Azure](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) predstavlja upravljano gostovanje in `mcp.microsoft.com/v1` vir po meri brez implementacije. | Nadomeščeno s povezavami do izvorne kode založnikov in konkretnimi mejami preizkusa. Vir za [Playwright](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) navaja njegov dejanski paket. Vir za [Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) razlikuje med orodji storitve in oddaljenim gostovanjem. Nobena od zunanjih implementacij ni bila izvedena. |
| 07-06: Navodila za nastavitev vključujejo neusklajene pakete in zastarele napotke za gostitelja | [Izvirni vodnik ponudnika](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) preusmerja konfiguracijo VS Code na `settings.json`; vrstice 278, 319 in 338 vsebujejo zastarela imena paketov MarkItDown, Playwright in Dev Box. | [Revidirani vodnik](microsoft-mcp-servers.md) povezuje na aktualne napotke za gostitelje in preverjene dokaze založnikov. Pravilno dokumentirana imena so Python `markitdown-mcp`, npm `@playwright/mcp`in tisti, ki je naveden v imeniku `@microsoft/devbox-mcp`. Namestitev ostaja **NEPREVERJENA**; nepreverjeni ukazi za namestitev z enim klikom so bili odstranjeni, namesto da bi jih tiho zamenjali. |
| 07-07: Stari ukaz Foundry ni aktualno navodilo za storitev | [Izvirna nastavitev Foundry](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) namesti eksperimentalno implementacijo na osnovi Gita. | Obvestilo [založnika](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) izrecno označuje te informacije kot zastarele in uporabnike usmerja k oddaljenemu predogledu. Vodnik zdaj ohranja to razliko. Razpoložljivost predogleda in podpora za protokol ostajata **NEPREVERJENI**. |
| 07-08: Opisi zunanjih strežnikov pretiravajo glede združljivosti in rezultatov | [Izvirni pregled](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) navaja učinek v resničnem svetu brez meritev; [anekdota o brskalniku](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) trdi, da je ustvarjeni preizkus uspel že ob prvem zagonu, vendar ni izvedljivega artefakta. | Vsaka zunanja integracija ima zdaj izrecno označeno mejo **NEPREVERJENE** izvedbe/protokola. Opisi virov niso rezultati odkrivanja, varnostna potrdila ali izmerjeni dokazi o produktivnosti. Navedba nerazpoložljivega SQL-blogerja in nepodprte anekdote so bile odstranjene. |

Gre za ugotovitve o dokumentaciji in ponovljivosti vzorcev. To poročilo
ne objavlja zasebnih informacij o ranljivostih in ne trdi, da gre za izčrpno
varnostno presojo.

## Viri in preverjanje različic

URL za [najnovejšo specifikacijo](https://modelcontextprotocol.io/specification/latest)
je bil med tem pregledom preusmerjen na `2026-07-28.md` . Različena
[dnevnik sprememb](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
določa brezstanjskost zahtev, odkrivanje, metapodatke rezultatov, polja predpomnilnika in
spremembe kod napak, uporabljene v testih.

Oznaka uradnega SDK-ja Python `v2.3.0` je bila prek GitHubovega API-ja za reference Git razrešena
v commit `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
Nameščeni paket je poročal o različici `2.3.0`. Povezave do izvorne kode za registracijo, poziv,
odkrivanje in prevzem so v [vzorčnem README-ju](samples/python/README.md).
Domenske testne podatke in formulo predstavlja izvirna učna koda.

Opisi zunanjih zmožnosti so bili preverjeni glede na naslednje vire založnikov:

| Repozitorij založnika | Pregledana revizija | Vir |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [Imenik](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) in [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [Obvestilo o opustitvi](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Opisi Dev Box, SQL in Microsoft 365 Agents Toolkit so pripisani
imeniku Microsoft, ne pregledu njihovih implementacij.
Ne trdimo, da je bila izvedena katera koli od desetih zunanjih integracij.

## Ponovitev lokalnih preverjanj

V lupini PowerShell, iz korena repozitorija:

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

V zabeleženem zagonu je bilo navidezno okolje nameščeno v sejo za shranjevanje
artefaktov, namesto da bi bilo vključeno v repozitorij. Ukazi so uporabljali
absolutno pot do izvršne datoteke Python v tem okolju; zgornja različica z relativno potjo je
enakovreden potek dela za sodelavce.

| Preverjanje | Opaženi rezultat |
| --- | --- |
| Izvajalno okolje | Windows x64, CPython `3.13.17` |
| Obnovitev svežih odvisnosti | Izhodna koda 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Izhodna koda 0; `No broken requirements found.` |
| Prevajanje Python | Izhodna koda 0 |
| Pytest | Izhodna koda 0; `9 passed` |
| Dokumentirani odjemalec | Izhodna koda 0; opažena polja spodaj |
| Lint za Markdown | Izhodna koda 0; CLI `0.24.2`, mehanizem `0.42.2` |

Opažena polja odjemalca (izsek, ne celoten izpis):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

Integracijski [testi](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) potrjujejo:

- Dejansko odkrivanje strežnika z onemogočenim predpomnjenjem, nato pa preverjanja
  tipiziranih zmožnosti, orodij, virov in pozivov.
- Obe temi podpore in oznake za človeški pregled, fiksni zdravstveni testni podatki
  ter `"12.00"` pričakovani rezultat izgube.
- Pet robnih primerov financ, vključno z ničelnimi/mejami popolne izgube, največjo
  izpostavljenostjo in zaokroževanjem polovice navzgor pri polovici centa.
- Izrecne napake za neznane/manjkajoče argumente testnih podatkov in štirinajst neveljavnih
  finančnih vrednosti, vključno z neskončnimi, negativnimi, zunaj dovoljenega obsega,
  s prekomerno natančnostjo, napačno vrsto, znanstvenim zapisom in zaključnim znakom za novo vrstico.
- Manjkajoči vir JSON-RPC `-32602`.
- Celoten dokumentirani odjemalec kot ločen proces.
- Surovo odkrivanje in izpisi stdio **brez inicializacije**, zahtevana polja rezultata
  in predpomnilnika, metapodatki o identiteti strežnika ter nepodprta različica `-32022`.

Surove zahteve niso odvisne od serializacije visokonivojskega odjemalca.
To ni izčrpno testiranje skladnosti s protokolom.

## Neodvisno preverjanje s CLI Inspector

Uradni CLI Inspector je 2026-12-03 poročal o različici `2.17.0` in
uspešno izpisal orodja novega strežnika ter jih poklical v **sodobnem** načinu.
Preverjeno je bilo stanje izvorne kode samo za branje pri
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js je poročal o različici `v26.14.0`. To je dokaz za ta **CLI, zgrajen iz izvorne kode,**,
ne pa za objavljeni paket npm, uporabniški vmesnik brskalnika ali presojo drevesa Inspector.

Oba klica sta se končala z izhodno kodo nič. `tools/list` je vrnil tri orodja:
`lookup_support_article`, `get_training_case`, in `estimate_demo_expected_loss`.
Klic `estimate_demo_expected_loss` je vrnil `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, in `formula_version="demo-el-v1"`.

Spodnji ukazi uporabljajo isto okolje Python kot zgoraj. Nastavite `$node` na
izvršno datoteko Node, `$inspector` na pot do
`clients\cli\build\index.js`izdelave izvorne kode, in `$artifacts` na obstoječi zasebni začasni
imenik, ki vsebuje `inspector-client.json` z `{}`. Konfiguracija in stanje ostaneta
v tem začasnem imeniku, ne v konfiguraciji Inspectorja drugega uporabnika.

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

`--tool-args-json` ohrani decimalne vnose kot nize, namesto da bi se zanašal na
pretvorbo/ključ-vrednost. Vsak ukaz zažene svoj strežniški proces stdio.
Zabeleženi zagon je shranil celotne datoteke JSON z rezultati in ustrezne
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, ter
`module07-inspector-loss.stderr.log` v sejo za shranjevanje artefaktov. Razčlenjeni
rezultati so bili preverjeni, da vsebujejo natanko tri orodja in uspešen sintetični
rezultat pričakovane izgube v višini `"12.00"`.

To dodaja dokaze iz več odjemalcev, vendar le za lokalni strežnik. Ne preverja
zunanjih integracij, HTTP-ja, potekov dela v uporabniškem vmesniku ali popolne skladnosti s protokolom.

## Omejitve in nadaljnje preverjanje

**NEPREVERJENO:** prenos HTTP in glave, oddaljena avtorizacija OAuth,/uvedba v oblak,
poteki dela v brskalniku, integracije z bazami/EHR, klici ponudnikov,
klinična učinkovitost, veljavnost modela tveganja, skladnost, revizije zunanjih strežnikov,
izvajanje zunaj sistema Windows in različice izvajalnega okolja, ki niso CPython
`3.13.17`. Nobeno od tega ni bilo zahtevano ali preizkušeno v lokalnih testihnih podatkih.

Odvisnosti imajo zaklenjene neposredne različice, ne pa popolne prehodne datoteke zaklepa.
Za prihodnjo razpoložljivost paketov in prihodnje obnovitve v čistem okolju bodo potrebni novi dokazi.
Uspešno prestana preverjanja ne dokazujejo prihodnje ažurnosti ali varnosti.

Pogodbo validacije sestavljajo `requirements-test.txt`, zgornji ukaz pytest
in dokumentirani ukaz odjemalca. Posredovana je bila
odgovorni osebi za korenski CI; ta sprememba, omejena na modul, ne ureja potekov dela na korenski ravni
in ne trdi, da so se ti poteki zagnali.

Angleške spremembe, ki zahtevajo običajno samodejno ponovno prevajanje:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, in
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
Datoteke v `translations/` ali `translated_images/` niso bile spremenjene.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->