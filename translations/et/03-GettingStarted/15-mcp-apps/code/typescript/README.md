# Käivita MCP Appi näidis

See õppetund järgib [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käivita kohalik MCP-server, mis pakub interaktiivseid rakenduse liideseid ühilduvale
hostile.

## Mida õpid

Käivita server, loo ühendus hostiga ning vaata tööriista tulemust ja selle liidest.

## Eeltingimused

Läbi [MCP Appsi õppetund](../../README.md), kasuta Node.js 26.14.0 LTS-i ja
alusta kogu hoidla kloonist. Vajad VS Code'i Copilotiga või
kaasasolevat lihtsat hosti ja brauserit.

## Installimine

1. Ava kaust *my-app* kaust
1. Käivita `npm ci` lukustatud esi- ja tagarakenduse sõltuvuste installimiseks.

Koosta enne serveri käivitamist tagarakenduse deklaratsioonid ja kasutajaliides:

```sh
npm run build
```

Ehitamine kontrollib tagarakenduse tüüpe ja kirjutab kasutajaliidese komplekti asukohta `dist/mcp-app.html`.
Loodud väljundit ei lisata hoidlasse. Käivita `npm test` uuesti ehitamiseks ja
serveri kasutamiseks kasutajaliideseta hostis.

## Käivita tagarakendus

`npm start` käivitab kaks protsessi: Vite ehitab rakenduse kasutajaliidese (`mcp-app.html`)
muudatuste korral ja `tsx` käivitab serveri (`main.ts`). Skript töötab ka
Windowsis.

Sellel rakendusel on kaks osa: tagarakenduse osa ja hosti osa.

Käivita tagarakendus käsuga:

```sh
npm start
```

See käivitab tagarakenduse aadressil `http://127.0.0.1:3001/mcp`. See pakub `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`ning rakenduse
tööriista nimega `ping` (mitte eemaldatud protokolli ping-meetodit). Kõik peale `ping`
viitavad kasutajaliidese ressursile (`ui://...`) mida host renderdab.

Näidis lubab ainult loopback-ühendusi ja brauseri päritolud `http://127.0.0.1:8080`
ja `http://localhost:8080`. Ära muuda edastatud porti avalikuks. Kaug-
juurutus vajab selgesõnaliselt usaldatud Host- ja/Origin-seadeid, HTTPS-i ning
autentimist; juurutamine ei kuulu selle kohaliku harjutuse juurde.

## Valik 1: testi rakendust Visual Studio Code'is

Kui tagarakendus töötab, vali **Copilot** VS Code'i seansi sihtkohaks.
Käivita **MCP: Add Server**, vali **HTTP**, ja sisesta
`http://127.0.0.1:3001/mcp`. Anna serverile nimi, vali **Global** >
**Copilot Global**, ja vaata üle kõik usalduspäringud.

Palu Copilotil kasutada serveri `get-faq` tööriista ja vaata tööriista tulemust.
MCP Appsiga ühilduv host saab seotud liidese renderdada, nagu selles
varasemas VS Code'i näites:

![KKK-liides, kus kuvatakse garantiivastus ja päringuväli.](../../../../../../translated_images/et/vscode-ui.f2771dcfce25ca0f.webp)

## Valik 2: testi rakendust hostiga

See õppetund sisaldab lihtsa hosti koopiat asukohast
<https://github.com/modelcontextprotocol/ext-apps> asukohas
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
See installitakse ja ehitatakse iseseisvalt, seega ei pea ülesvoolu
hoidlat kloonima. See hoidla sisaldab veel hoste, mida saad proovida.

Hoia eelmise sammu tagarakendus töös, seejärel ava eraldi terminal:

1. Ava kaust *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. Installi sõltuvused:

    ```sh
    npm ci
    ```

1. Ehita ja käivita host:

    ```sh
    npm start
    ```

    See teenindab hosti aadressil `http://localhost:8080` (ja selle liivakasti pordil
    8081). Ava see brauseris; see loob ühenduse tagarakendusega aadressil
    `http://127.0.0.1:3001/mcp`. Host kuvab serveri- ja tööriistavalija:

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/et/mcp-app.50dd20a779bea32f.webp)

Kaasasolev host kasutab fikseeritult `2026-07-28` ega proovi uuesti pärand-SSE-
transpordiga. Kasuta Node.js 26.14.0 LTS-i ja MCP Appsiga ühilduvat hosti, mis toetab seda
protokolliversiooni.

## Proovi rakendust

Proovi rakendust järgmiselt:

- Vali **Call Tool** nupp, kui valitud on `get-time` . Tagastatav
  ajatempel on muutuv:

    ![Tööriista tulemus, kus kuvatakse ajatempel ja kasutajaliidese laadimisnäidik.](../../../../../../translated_images/et/tool-result.cfec4814ce8e0146.webp)

Enne jätkamist kontrolli tööriista tulemust ja renderdatud liidest.

## Tõrkeotsing

Kui host ei saa ühendust luua, kontrolli, kas tagarakendus töötab endiselt aadressil
`http://127.0.0.1:3001/mcp`. Kui liides ei ilmu, veendu, et
sinu host toetab MCP Appsi, ja vaata tööriista tulemust.

## Kontrolli arusaamist

Kas kohaliku rakenduse näide pakub tootmiskeskkonna autentimist? Ei. See seotakse
loopback-aadressiga ning vajab enne kaugjuurutamist täiendavaid kaitsemeetmeid.

## Kokkuvõte

MCP Appsi host saab renderdada tööriistaga seotud kasutajaliidese ressursi.

## Järgmisena

Vaata üle [basic host](../../ext-apps/examples/basic-host/README.md) et teada saada,
kuidas see rakenduse liideseid renderdab.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->