# Uvajanje strežnikov MCP

Ta lekcija se osredotoča na [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Stopnja:** Srednja. **Predvideno trajanje:** 60–120 minut, brez priprave
in zagotavljanja virov. **Predpogoj:** [Testiranje](../08-testing/README.md) in
varnostna faza, opisana v [učni poti](../README.md#your-learning-path).

**Potovanje:** [Prejšnje: Testiranje](../08-testing/README.md) |
[Naslednje: Praktična izvedba](../../04-PracticalImplementation/README.md).

Zapakirajte aktualni strežnik MCP, preden izberete platformo za gostovanje. Paket
sam po sebi ne zadostuje za nadgradnjo: nameščeni odjemalci morajo uporabljati sodobno odkrivanje in
pri vsakem klicu pošiljati metapodatke zahteve ter glave HTTP za usmerjanje.

## Učni cilji

- Izberite med lokalnim podprocesom in omrežno storitvijo.
- V vsebnik zapakirajte trenutno različico strežnika, ki je vključena v repozitorij.
- Določite potrebne avtorizacijske in omrežne nadzorne mehanizme pred uvedbo v oblak.

## Lokalni podprocesi

Gostitelj stdio sam zažene strežnik. Zgradite
[strežnik, pri katerem je TypeScript na prvem mestu](../01-first-server/solution/typescript/README.md)
z Node.js 26.14.0 LTS:
Te ukaze zaženite iz `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

Gostitelja nastavite za zagon `node` z absolutno potjo do `build/index.js`.
Uporabite gostitelja, ki podpira `2026-07-28`; odjemalci po meri morajo zakleniti to revizijo.
Diagnostike ob zagonu ne izpisujte na stdout.

## Lokalni vsebniki HTTP

Uporabite v repozitorij vključeni [kalkulator Java](../samples/java/calculator/README.md),
ki implementira sodobni MCP, ne pa nepovezanega starega vremenskega strežnika.
Njegov Dockerfile za gradnjo uporablja Javo 25 in Maven 3.9.16.

Iz `03-GettingStarted/samples/java/calculator`, zaženite:

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

Preglasitev naslova omogoča storitvi prejemanje prometa **znotraj vsebnika**.
Vrata gostitelja ostanejo dostopna samo prek povratne zanke. Povezave vrat gostitelja ne spreminjajte v
`0.0.0.0` ali ga objavite na internetu: ta lokalni kalkulator ni
avtenticirana oddaljena storitev.

Povežite Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

Sodoben Streamable HTTP uporablja samozadostne zahteve POST, ne `/sse`,
`initialize`, ID-jev sej ali samostojnega toka obvestil GET. SDK
nastavi `MCP-Protocol-Version`, `Mcp-Method`, in pri poimenovanih operacijah,
`Mcp-Name`, skladno s telesom JSON-RPC.

## Namestitev v oblaku

Storitve za vsebnike, Kubernetes in ustrezne platforme brez strežnika lahko gostijo
isti protokol. Preden izpostavite ta lokalni primer, implementirajte in preverite:

1. HTTPS in avtorizacija v skladu z
   [trenutnimi zahtevami za avtorizacijo](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. Natančna pravila zaupanja za Host in Origin za uvedeno končno točko.
1. Shranjevanje skrivnosti, preverjanje občinstva žetona in avtorizacija pri vsaki operaciji.
1. Omejitve zahtev, preklic, časovne omejitve, preverjanja stanja ter beleženje v stderr ali telemetrijo.
1. Po potrebi skupna trajna shramba za izrecne ročaje aplikacije, z
   vezavo na klicatelja, potekom veljavnosti in avtorizacijo za vsako operacijo.

Sej protokola ne uporabljajte kot identitete ali za avtorizacijo. Konfigurirajte
odjemalca za nameščeni `/mcp` končno točko in preverite odkrivanje, vsako izpostavljeno
orodje, zavrnitev glave za usmerjanje in napako zaradi nepodprte različice `-32022`.

**Omejitve preverjanja:** lokalni testi protokola Java se izvajajo brez virov v oblaku.
Izdelavo slik Docker, pripravo platforme, javni vhodni promet in avtorizacijo v delujočem oblaku
je treba še vedno preveriti v vašem okolju.
Ta vaja ne vključuje uvajanja v oblak ali ustvarjanja plačljivih virov.

## Odpravljanje težav

Če se lokalni vsebnik ne more zagnati, preverite izpis Dockerja in ali so vrata
8080 že zasedena. Če se Inspector ne more povezati, preverite, ali vsebnik
deluje in ali so vrata gostitelja vezana na povratno zanko.

## Preverite svoje razumevanje

1. Zakaj primer vsebnika veže vrata gostitelja na `127.0.0.1`?
2. Ali je seja protokola MCP mehanizem za preverjanje pristnosti?

Vezava na povratni naslov omejuje dostop z drugih gostiteljev. Seje protokola niso
mehanizem za preverjanje pristnosti; namesto tega uporabite avtorizacijo za vsako operacijo.

## Povzetek

Zaženite lokalne strežnike z omejeno izpostavljenostjo ter preverite transportne in avtorizacijske
mehanizme, preden uvedete strežnik za oddaljeni dostop.

## Dodatni viri

- [Pregled storitve Azure Container Apps](https://learn.microsoft.com/azure/container-apps/overview)
- [Zahteve za prenos MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Najboljše prakse za varnost MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## Kaj sledi

Nadaljujte s [praktično izvedbo](../../04-PracticalImplementation/README.md).
Za neobvezno podrobnejšo obravnavo raziščite [napredne teme o strežnikih](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->