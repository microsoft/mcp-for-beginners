# TypeScripti stdio-server

See õppetund järgib [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käivitage kohalik MCP-server, mis suhtleb standardse sisendi ja väljundi kaudu.
Host käivitab serveri alamprotsessina ning vahetab struktureeritud JSON-RPC-päringuid
ja -vastuseid nende voogude kaudu.

## Mida õpite

Avastage tööriistu ja kutsuge neid stdio-transpordi kaudu.

## Eeltingimused

Kasutage Node.js 26.14.0 LTS-i ja modulaarset SDK-d 2.4.0.
See näidis täiendab [stdio-õppetundi](../../README.md).

## Seadistamine ja käivitamine

Sellest kataloogist:

```sh
npm ci
npm run build
npm run inspector
```

Valige Inspectoris kaasaegne protokolliajastu. Ainult CLI-ga kontrollimiseks:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Tööriistade loend sisaldab `add`, `multiply`, `get_greeting`, ja `get_server_info`.
Näiteks `add` mille väärtuseks on `a` määratud `2` ja mille `b` väärtuseks on `3` tagastab
`2 + 3 = 5`.

Kui teie paketiregister ei leia Inspector 2.18.0, kasutage
[lähtekoodist järgu loomise juhiseid](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
CLI-põhise alternatiivi jaoks.

Kutsuge `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`, ning `get_server_info()`.
`serveStdio(createServer)` tegeleb avastamise ja kaasaegsete päringuümbristega
(iga päringuga kaasas oleva teabega). SDK lisab juhtmeprotokolli `resultType`
ja vahemäluväljad, mis kirjeldavad vastuse täielikkust ja taaskasutamist; kutsujad ei
algata MCP-seanssi. Käivituse diagnostika suunatakse stderr-i, mitte kunagi stdout-i.

`npm start` ootab JSON-RPC-sisendit ega ava HTTP-porti. Host
käivitab selle protsessi tavaliselt ise. Kasutage hosti, mis toetab `2026-07-28`
avastamist, ja fikseerige see versioon, selle asemel et eeldada SDK vaikeväärtust.

## Tõrkeotsing

Kui Inspector ei saa serverit käivitada, kontrollige, kas `npm ci` ja `npm run build`
on selles kataloogis lõpule viidud, enne kui uuesti proovite.

## Kontrollige, kas saite aru

Kas `npm start` avab HTTP-pordi? Ei. Server ootab stdio-sõnumeid.

## Kokkuvõte

MCP-host käivitab serveri alamprotsessina ja vahetab sõnumeid stdio kaudu.

## Edasi

Jätkake teemaga [voogedastatav HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->