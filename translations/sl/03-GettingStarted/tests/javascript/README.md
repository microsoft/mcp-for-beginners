# Preverjanja protokola JavaScript in TypeScript

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Kaj se boste naučili

To neobvezno referenco za srednje zahtevno raven uporabite skupaj z
[Preizkušanjem in odpravljanjem napak](../../08-testing/README.md).
Všteta je v oceno trajanja te lekcije, ki znaša 45–90 minut in ne vključuje priprave okolja.
Zagnali boste vzorčne teste, nato pa preverili, ali se strežniki pravilno odzivajo
pravemu odjemalcu MCP.

## Predpogoji

Dokončajte lekcijo [Prvi strežnik v TypeScriptu](../../01-first-server/solution/typescript/README.md).
Za osvežitev znanja o orodjih, virih in pozivih glejte
[Osnovne koncepte](../../../01-CoreConcepts/README.md).
Uporabite Node.js 26.14.0 LTS in npm. Spodnji ukazi uporabljajo Bash (Git Bash v sistemu
Windows) iz korenske mape repozitorija. Pred delom z vzorci za preverjanje pristnosti preberite [Modul 02](../../../02-Security/README.md)
Preizkusi ne potrebujejo pravih poverilnic.

## Kako delujejo preverjanja

Vsak vzorec ima svoje odvisnosti. Skupni zaganjalnik uvozi SDK 2.4.0
iz vzorca first-server, namesto da bi namestil še eno kopijo. Vmesnik Node
je različice 2.1.2; vzorci, ki uporabljajo razširitev MCP Apps, so zaklenjeni na različico 2.0.4.

## 1. korak: Namestitev in gradnja

Pred gradnjo namestite točno določene pakete iz vsake datoteke lock. Nadrejeni
[MCP Apps](../../15-mcp-apps/README.md) zaganjalnik prav tako zgradi `my-app` zato morata oba
najprej dobiti svoje pakete. Ta blok zaženite v Bashu:

```bash
(
set -e
cd 03-GettingStarted
projects=(
01-first-server/solution/typescript
02-client/solution/typescript
03-llm-client/solution/typescript
05-stdio-server/solution/typescript
10-advanced/code/typescript
11-simple-auth/code/basic/typescript
11-simple-auth/code/jwt-lab/typescript
11-simple-auth/solution/typescript
15-mcp-apps/assignment/typescript/my-app
15-mcp-apps/code/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" ci
done
for project in "${projects[@]}"; do
  if [ "$project" = samples/javascript ]; then
    node --check "$project/index.js"
  else
    npm --prefix "$project" run build
  fi
done
)
```

## 2. korak: Preizkus posameznih vzorcev

Zaženite lastne teste vzorcev iz korenske mape repozitorija:

```bash
(
set -e
cd 03-GettingStarted
projects=(
03-llm-client/solution/typescript
10-advanced/code/typescript
11-simple-auth/solution/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" test
done
)
```

## 3. korak: Skupni preizkus strežnikov

Skupni nabor protokolnih testov zaženite enkrat iz korenske mape repozitorija:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

V končnem povzetku Nodeovih testov preverite, ali je število napak nič. Če zaganjalnik javi
manjkajoči paket SDK ali `build/index.js`, preverite, kateri vzorec je naveden v sporočilu o napaki. Počakajte, da se končata obe zanki
v 1. koraku, nato pa znova zaženite 3. korak.

Zaganjalnik zažene devet strežnikov, ki uporabljajo standardni vhod in izhod (stdio),
tri cilje HTTP in testni gostitelj za MCP Apps. Njegovi odjemalci uporabljajo
`2026-07-28` različico, ne da bi prešli na starejšo. Odkrijejo
funkcije, izpišejo seznam orodij in jih kličejo ter berejo vire, predloge in pozive
kjer so na voljo. Druga preverjanja neposredno pregledajo sporočila: na primer,
nepodprta različica vrne `-32022` manjkajoči vir pa vrne `-32602`.

Isti nabor testov prevede in izvede dejanski samostojni
`02-client/client_example_typescript.ts`ter zažene tudi zgrajeni osnovni
odjemalec.

Preverjanja HTTP zajemajo usmerjevalne glave, preverjanja lokalnih Host in Origin,
napake pri preverjanju pristnosti ter preverjanja žetonov iz vaje
[Preprosto preverjanje pristnosti](../../11-simple-auth/README.md):
obseg, uporabnika, izdajatelja, ciljno občinstvo in potek veljavnosti. Preverijo tudi
odsotnost glav protokolne seje in potrdijo, da ni samostojnega
toka GET.
Vaja z JWT uporablja izrecno podana imena datotek, ne pa stanja povezave.
Samostojna vaja z JWT je vaja podpisovanja žetonov, ne strežnik MCP.

Preizkusi odjemalca modela simulirajo ponudnika, medtem ko izvajajo pravi strežnik MCP.
Poverilnice za oblak, uvajanje ali plačljive storitve niso potrebne.
Upodabljanje v brskalniku, klici ponudnika v živo, integracije z zunanjimi urejevalniki in
uvajanje v vsebnik/ter uvajanje v oblak zahtevajo ločeno preverjanje.

## Inspector

Uporabite Inspector 2.18.0 z različico `--protocol-era modern`Če register za to različico vrne napako 404, zgradite
namesto da bi uporabili starejši paket.
[uradno izdajo](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
Testi SDK niso zagoni Inspectorja.

Inspector poenostavi prikazani izhod. Skupni testi preverijo tudi
polja v izvirnih protokolnih sporočilih.

## Preverite svoje razumevanje

Ali uspešen test odjemalca modela pomeni, da je vaš ponudnik v živo konfiguriran?
Ne. Odgovor modela je simuliran; odjemalec še vedno kliče pravi lokalni
strežnik MCP.

## Povzetek in naslednji korak

Usmerjeni testi preverijo posamezne vzorce. Skupni nabor preveri
sporočila, ki si jih izmenjujejo odjemalci in strežniki. Vrnite se k lekciji
[Preizkušanje in odpravljanje napak](../../08-testing/README.md) in načrtujte svoje teste.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->