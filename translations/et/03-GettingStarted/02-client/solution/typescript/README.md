# Selle näidise käivitamine

See õppetund on mõeldud [MCP spetsifikatsioonile 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käivita klient, mis käivitab kohaliku MCP-serveri ja suhtleb sellega.

## Mida õpid

Hangi viip, loe ressurssi ja kutsu välja tööriist.

## Eeltingimused

Vaja on [Node.js-i](https://nodejs.org/) 26.14.0 LTS-i. Kasuta toetatud LTS-versiooni.
See näidis täiendab [kliendi õppetundi](../../README.md).
Käivita alltoodud käsud sellest kataloogist.

## -1- Paigalda sõltuvused

```bash
npm ci
```

## -2- Koosta näidis

```bash
npm run build
```

See kompileerib serveri (`src/index.ts`) ja kliendi (`src/client.ts`)
sisse `build/`.

## -3- Käivita klient

```sh
npm run client
```

Klient käivitab serveri standardse sisendi ja väljundi kaudu (stdio), seega sa
ei vaja eraldi serveriterminali. See hangib viiba ((korduvkasutatava sõnumi)),
loetleb ressursimallid ((ressursiaadresside mustrid)), loeb
`greeting://hello` ressursi, kutsub välja `add` tööriista ja lõpetab seejärel.

Tulemus peaks välja nägema umbes selline:

```text
Prompt:  {
  type: 'text',
  text: 'Please review this code:\n\nconsole.log("hello");'
}
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { content: [ { type: 'text', text: '9' } ] }
```

Tööriista tulemus võib sisaldada täiendavaid metaandmeid.

## Tõrkeotsing

Kui klient serverit ei leia, käivita `npm ci` ja `npm run build` kõigepealt selles
kataloogis. Klient käivitab `build/index.js` ise.

## Kontrolli, kas said aru

Kas vajad eraldi serveriterminali? Ei. Klient käivitab stdio-serveri.

## Kokkuvõte

Klient käivitab serveri, kasutab selle viipa, ressurssi ja tööriista ning sulgeb selle seejärel.

## Mis järgmiseks

Jätka [LLM-kliendi õppetunniga](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->