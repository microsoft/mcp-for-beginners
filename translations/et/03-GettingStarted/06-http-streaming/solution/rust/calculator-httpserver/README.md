# Rust Streamable HTTP server

See õppetund lähtub spetsifikatsioonist [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käivita kohalik Rusti kalkulaatoriserver Streamable HTTP kaudu.

## Mida õpid

Paku HTTP kaudu lisamistööriista ja testi seda.

## Eeldused

Kasuta ametlikku Rusti SDK-d `rmcp` ja Node.js-i Inspectoriga.
Kasuta Rusti versiooni 1.100.1 (väljaanne 2024).
Käivita allolevad käsud sellest kataloogist.
Vaata üle [Streamable HTTP õppetund](../../../README.md).

## -1- Paigalda sõltuvused ja ehita projekt

```bash
cargo build --locked
```

## -2- Käivita näidis

```bash
cargo run --locked
```

Server kuulab aadressil `http://127.0.0.1:8000` ja pakub MCP-d Streamable HTTP kaudu
aadressil `/mcp`. Valmista ette lähtekoodist ehitatud Inspector 2.18.0 CLI, nagu kirjeldatud
[esimese serveri juhistes](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
seejärel testi seda tänapäevases protokollirežiimis:

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

Tööriistakutse tagastab teksti `6` väärtusega `isError: false`. PowerShellis kasuta
`$env:INSPECTOR_CLI` asemel `"$INSPECTOR_CLI"` ja asenda iga lõpus olev
`\` tagurpidi ülakomaga.

See on kohalik autentimata õppimisnäidis, mitte tootmiskeskkonda juurutamiseks.
See seob end ainult loopback-aadressiga ja kontrollib `Host` päist. Päisega
`Origin` brauseripäringud lükatakse tagasi; ilma päiseta `Origin` käsureakliendid on lubatud.

Iga päring sisaldab oma protokollikonteksti päistes `_meta` ja standardset
`Mcp-Method` päist (`Mcp-Name` tööriistakutsete puhul). Server kasutab olekuta
vastuseid, mitte lähtestuskätlust, seansi ID-sid ega GET-sündmuste voogu.

## -3- Testi näidist

```bash
cargo test --locked
```

Testid seovad serveri kasutamata loopback-pordiga ning testivad avastamist, loetlemist ja liitmist
ametliku Rusti kliendi ja töötlemata HTTP-päringutega. Need kontrollivad tulemuste tüüpe,
loendi vahemäluvihjeid, toetamata versioone, tagasilükatud brauseri päritolu ja hosti
ning seansi ID ja GET-lõpp-punkti puudumist.

## Mida õppisid

Paku kalkulaatoritööriista olekuta Streamable HTTP kaudu, kasutades päringupõhist konteksti.

## Tõrkeotsing

Kui Inspector ei saa ühendust luua, kontrolli, kas server töötab pordil 8000 ja
ega mõni teine protsess porti ei kasuta.

## Kontrolli oma arusaamist

Kas loopback-server on tootmiskeskkonda juurutamiseks? Ei. See ei autentida
kutsujaid ja on mõeldud kohalikuks õppimiseks.

## Kokkuvõte

Server pakub kohalikku autentimata liitmistööriista HTTP kaudu.

## Järgmiseks

Jätka teemaga [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->