# Pokrenite oglednu aplikaciju MCP App

Ova je lekcija namijenjena [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pokrenite lokalni MCP poslužitelj koji pruža interaktivna sučelja aplikacija kompatibilnom
domaćinu.

## Što ćete naučiti

Pokrenite poslužitelj, povežite domaćina te pregledajte rezultat alata i njegovo sučelje.

## Preduvjeti

Dovršite [lekciju MCP Apps](../../README.md), koristite Node.js 26.14.0 LTS i
započnite s potpunim klonom repozitorija. Trebat će vam VS Code s Copilotom ili
uključeni osnovni domaćin i preglednik.

## Instalacija

1. Idite u *my-app* mapu
1. Pokrenite `npm ci` za instalaciju zaključanih ovisnosti frontenda i backenda.

Izgradite deklaracije backenda i korisničko sučelje frontenda prije pokretanja poslužitelja:

```sh
npm run build
```

Izgradnjom se provjeravaju tipovi backenda i zapisuje paket korisničkog sučelja u `dist/mcp-app.html`.
Generirani izlaz nije predan u repozitorij. Pokrenite `npm test` da biste ponovno izgradili i pokrenuli
poslužitelj bez domaćina koji podržava korisnička sučelja.

## Pokrenite backend

`npm start` pokreće dva procesa: Vite ponovno izgrađuje korisničko sučelje aplikacije (`mcp-app.html`)
pri promjenama, a `tsx` pokreće poslužitelj (`main.ts`). Skripta radi i na
sustavu Windows.

Ova aplikacija ima dva dijela: backend i dio za domaćina.

Pokrenite backend pozivom:

```sh
npm start
```

Time se backend pokreće na `http://127.0.0.1:3001/mcp`. Izlaže `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`, i aplikaciju
alat naziva `ping` ((ne uklonjenu metodu ping protokola)). Svi osim `ping`
povezuju se s resursom korisničkog sučelja (`ui://...`) koji domaćin prikazuje.

Ogledni primjer prihvaća samo loopback veze i dopušta ishodišta preglednika `http://127.0.0.1:8080`
i `http://localhost:8080`. Nemojte učiniti proslijeđeni port javno dostupnim. Udaljena
implementacija zahtijeva izričite pouzdane postavke Host/i Origin, HTTPS te
autentifikaciju; implementacija nije dio ove lokalne vježbe.

## Opcija 1: Testirajte aplikaciju u Visual Studio Codeu

Dok backend radi, odaberite **Copilot** kao cilj sesije VS Codea.
Pokrenite **MCP: Add Server**, odaberite **HTTP**, i unesite
`http://127.0.0.1:3001/mcp`. Imenujte poslužitelj, odaberite **Global** >
**Copilot Global**, i pregledajte sve upite za povjerenje.

Zatražite od Copilota da upotrijebi alat `get-faq` poslužitelja i pregledajte rezultat alata.
Domaćin koji podržava MCP Apps može prikazati povezano sučelje, kao u ovom
ranijem primjeru za VS Code:

![Sučelje s čestim pitanjima koje prikazuje odgovor o jamstvu i polje za upit.](../../../../../../translated_images/hr/vscode-ui.f2771dcfce25ca0f.webp)

## Opcija 2: Testirajte aplikaciju s domaćinom

Ova lekcija uključuje kopiju osnovnog domaćina iz
<https://github.com/modelcontextprotocol/ext-apps> u
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
Instalira se i izgrađuje samostalno pa ne morate klonirati uzvodni
repozitorij. Taj repozitorij sadrži još domaćina ako želite isprobati druge.

Ostavite backend iz prethodnog koraka pokrenut, a zatim u zasebnom terminalu:

1. Idite u *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. Instalirajte ovisnosti:

    ```sh
    npm ci
    ```

1. Izgradite i pokrenite domaćina:

    ```sh
    npm start
    ```

    Ovo poslužuje domaćina na `http://localhost:8080` (i njegov sandbox na portu
    8081). Otvorite ga u pregledniku; povezuje se s backendom na
    `http://127.0.0.1:3001/mcp`. Domaćin prikazuje birač poslužitelja i alata:

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/hr/mcp-app.50dd20a779bea32f.webp)

Uključeni domaćin fiksira `2026-07-28` i ne pokušava ponovno upotrijebiti naslijeđeni SSE
transport. Koristite Node.js 26.14.0 LTS i domaćina MCP Apps koji podržava ovu
reviziju protokola.

## Isprobajte aplikaciju

Isprobajte aplikaciju na sljedeći način:

- Odaberite **gumb Call Tool** s `get-time` odabranim. Vraćena
  vremenska oznaka varira:

    ![Rezultat alata koji prikazuje vremensku oznaku i indikator učitavanja sučelja.](../../../../../../translated_images/hr/tool-result.cfec4814ce8e0146.webp)

Prije nastavka provjerite rezultat alata i prikazano sučelje.

## Otklanjanje poteškoća

Ako se domaćin ne može povezati, provjerite radi li backend i dalje na
`http://127.0.0.1:3001/mcp`. Ako se sučelje ne pojavljuje, provjerite podržava li
vaš domaćin MCP Apps i pregledajte rezultat alata.

## Provjerite svoje razumijevanje

Pruža li primjer lokalne aplikacije autentifikaciju za produkciju? Ne. Veže se na
loopback adresu i zahtijeva dodatne kontrole prije udaljene implementacije.

## Sažetak

Domaćin MCP Apps može prikazati resurs korisničkog sučelja povezan s alatom.

## Što slijedi

Pregledajte [basic host](../../ext-apps/examples/basic-host/README.md) da biste saznali
kako prikazuje sučelja aplikacija.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->