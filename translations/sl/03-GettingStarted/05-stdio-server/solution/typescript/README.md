# Strežnik TypeScript stdio

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Zaženite lokalni strežnik MCP, ki komunicira prek standardnega vhoda in izhoda.
Gostitelj zažene strežnik kot podproces in prek teh tokov izmenjuje strukturirane zahteve in odgovore JSON-RPC
.

## Kaj se boste naučili

Odkriti in klicati orodja s prenosom stdio.

## Predpogoji

Uporabite Node.js 26.14.0 LTS in modularni SDK 2.4.0.
Ta primer spremlja lekcijo o [stdio](../../README.md).

## Nastavitev in zagon

V tem imeniku:

```sh
npm ci
npm run build
npm run inspector
```

V Inspectorju izberite sodobno obdobje protokola. Za preverjanje samo z vmesnikom ukazne vrstice:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Seznam orodij vključuje `add`, `multiply`, `get_greeting`, in `get_server_info`.
Na primer, `add` z `a` nastavljeno na `2` in `b` nastavljeno na `3` vrne
`2 + 3 = 5`.

Če v registru paketov ne najdete Inspectorja 2.18.0, uporabite
[navodila za gradnjo iz izvorne kode](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
kot alternativo samo z vmesnikom ukazne vrstice.

Pokličite `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`, in `get_server_info()`.
`serveStdio(createServer)` skrbi za odkrivanje in sodobne ovojnice zahtev
(informacije, ki spremljajo posamezno zahtevo). SDK doda protokolarna `resultType`
in polja predpomnilnika, ki opisujejo popolnost odziva in ponovno uporabo; klicatelji ne
zaženejo seje MCP. Diagnostika ob zagonu se izpisuje v stderr, nikoli v stdout.

`npm start` čaka na vhod JSON-RPC in ne odpre vrat HTTP. Gostitelj
ta proces običajno zažene sam. Uporabite gostitelja, ki podpira `2026-07-28`
odkrivanje, in zaklenite to različico, namesto da bi predpostavljali privzeto različico SDK-ja.

## Odpravljanje težav

Če Inspector ne more zagnati strežnika, preverite, ali sta `npm ci` in `npm run build`
končana v tem imeniku, preden poskusite znova.

## Preverite svoje razumevanje

Ali `npm start` odpre vrata HTTP? Ne. Strežnik čaka na sporočila prek stdio.

## Povzetek

Gostitelj MCP zažene strežnik kot podproces in prek stdio izmenjuje sporočila.

## Kaj sledi

Nadaljujte z [HTTP s pretočnim prenosom](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->