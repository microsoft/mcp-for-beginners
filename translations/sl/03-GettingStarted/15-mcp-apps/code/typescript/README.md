# Zaženite vzorec aplikacije MCP

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Zaženite lokalni strežnik MCP, ki združljivemu
gostitelju ponuja interaktivne vmesnike aplikacije.

## Kaj se boste naučili

Zaženite strežnik, povežite gostitelja ter preglejte rezultat orodja in njegov vmesnik.

## Predpogoji

Dokončajte [lekcijo MCP Apps](../../README.md), uporabite Node.js 26.14.0 LTS in
začnite s popolnim klonom repozitorija. Potrebujete VS Code s Copilotom ali
priloženim osnovnim gostiteljem in brskalnik.

## Namestitev

1. Pomaknite se v mapo *my-app* folder
1. Zaženite `npm ci` za namestitev zaklenjenih odvisnosti za sprednji in zaledni del.

Pred zagonom strežnika zgradite deklaracije zaledja in uporabniški vmesnik sprednjega dela:

```sh
npm run build
```

Z gradnjo se preverijo tipi zaledja in paket uporabniškega vmesnika se zapiše v `dist/mcp-app.html`.
Ustvarjeni izhod ni vključen v repozitorij. Za ponovno gradnjo in preizkus `npm test` strežnika
brez gostitelja, ki podpira uporabniški vmesnik.

## Zagon zaledja

`npm start` zažene dva procesa: Vite ob spremembah znova zgradi uporabniški vmesnik aplikacije (`mcp-app.html`)
ob spremembah, `tsx` pa zažene strežnik (`main.ts`). Skript deluje tudi v sistemu
Windows.

Ta aplikacija ima dva dela: zaledni del in del gostitelja.

Zaledje zaženite s klicem:

```sh
npm start
```

S tem se zaledje zažene na `http://127.0.0.1:3001/mcp`. Ponuja `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`, aplikacija pa
orodje z imenom `ping` (ne pa odstranjene metode ping protokola). Vse razen `ping`
vodi do vira uporabniškega vmesnika (`ui://...`) , ki ga gostitelj izriše.

Vzorec je omejen na povratno zanko in dovoljuje izvore brskalnika `http://127.0.0.1:8080`
in `http://localhost:8080`. Posredovanih vrat ne izpostavljajte javnosti. Oddaljena
uvedba zahteva izrecne nastavitve zaupanja vrednih glav Host/in Origin, HTTPS ter
preverjanje pristnosti; uvedba ni del te lokalne vaje.

## Možnost 1: Preizkusite aplikacijo v Visual Studio Code

Ko zaledje deluje, izberite **Copilot** kot cilj seje v VS Code.
Zaženite **MCP: Add Server**, izberite **HTTP**, in vnesite
`http://127.0.0.1:3001/mcp`. Poimenujte strežnik, izberite **Global** >
**Copilot Global**, in preglejte morebitna opozorila o zaupanju.

Prosite Copilot, naj uporabi strežnikovo `get-faq` orodje in preglejte rezultat orodja.
Gostitelj, ki podpira MCP Apps, lahko izriše povezani vmesnik, kot v tem
prejšnjem primeru v VS Code:

![Vmesnik pogostih vprašanj s prikazom odgovora o garanciji in poljem za poizvedbo.](../../../../../../translated_images/sl/vscode-ui.f2771dcfce25ca0f.webp)

## Možnost 2: Preizkusite aplikacijo z gostiteljem

Ta lekcija vključuje kopijo osnovnega gostitelja iz
<https://github.com/modelcontextprotocol/ext-apps> v
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
Namesti se in zgradi samostojno, zato vam ni treba klonirati izvornega
repozitorija. Ta repozitorij vsebuje še druge gostitelje, če želite preizkusiti še katerega.

Zaledje iz prejšnjega koraka pustite delovati, nato v ločenem terminalu:

1. Pomaknite se v *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. Namestite odvisnosti:

    ```sh
    npm ci
    ```

1. Zgradite in zaženite gostitelja:

    ```sh
    npm start
    ```

    Gostitelj je na voljo na `http://localhost:8080` (njegovo peskovno okolje pa na vratih
    8081). Odprite ga v brskalniku; poveže se z zaledjem na
    `http://127.0.0.1:3001/mcp`. Gostitelj prikaže izbirnik strežnika in orodja:

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/sl/mcp-app.50dd20a779bea32f.webp)

Priloženi gostitelj uporablja določeno različico `2026-07-28` in ob neuspehu ne poskusi znova uporabiti starejšega prenosa SSE
. Uporabite Node.js 26.14.0 LTS in gostitelja MCP Apps, ki podpira to
različico protokola.

## Preizkusite aplikacijo

Preizkusite aplikacijo takole:

- Izberite **Call Tool** z izbranim `get-time` Prikazani
  časovni žig se razlikuje:

    ![Rezultat orodja s časovnim žigom in kazalnikom nalaganja vmesnika.](../../../../../../translated_images/sl/tool-result.cfec4814ce8e0146.webp)

Preden nadaljujete, preverite rezultat orodja in izrisani vmesnik.

## Odpravljanje težav

Če se gostitelj ne more povezati, preverite, ali zaledje še vedno deluje na
`http://127.0.0.1:3001/mcp`. Če se vmesnik ne prikaže, preverite, ali
vaš gostitelj podpira MCP Apps, in preglejte rezultat orodja.

## Preverite svoje razumevanje

Ali lokalni primer aplikacije zagotavlja preverjanje pristnosti za produkcijsko okolje? Ne. Veže se na
povratno zanko in pred oddaljeno uvedbo potrebuje dodatne zaščitne ukrepe.

## Povzetek

Gostitelj MCP Apps lahko izriše vir uporabniškega vmesnika, povezan z orodjem.

## Kaj sledi

Preglejte [osnovnega gostitelja](../../ext-apps/examples/basic-host/README.md) in se naučite,
kako izrisuje vmesnike aplikacij.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->