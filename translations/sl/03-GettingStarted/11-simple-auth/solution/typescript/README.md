# Lokalna avtorizacija JWT

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Zaženite lokalni strežnik, ki preverja podpisan učni žeton in njegov obseg.

## Kaj se boste naučili

Ustvarite žeton, pokličite zaščiteno orodje in raziščite zavrnjen obseg.

## Predpogoji

Uporabite Node.js 26.14.0 LTS. Ta lokalna vaja s HS256 uči preverjanja žetonov in
preverjanja obsega, ne pa produkcijskega OAuth. Ne izpostavljajte je javnosti in ne uporabljajte znova njenih
učnih žetonov.
Najprej preglejte [lekcijo o preverjanju pristnosti](../../README.md) .

## Nastavitev in zagon

V tem imeniku namestite odvisnosti in izvedite gradnjo:

```sh
npm ci
npm run build
```

V PowerShellu ustvarite skrivnost za podpis, nato pa kratkotrajni žeton:

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

Generator shrani žeton v prezrto `.env.token` datoteko, ne da bi ga
izpisal ali spreminjal `.env`. Z ustvarjanjem novega žetona se zamenja `.env.token`.
Žetona ne delite in datoteke ne oddajte v repozitorij. Dostop do datoteke omejite z
dovoljenji operacijskega sistema. Žeton poteče po eni uri.
V sistemih POSIX generator pred zapisovanjem nastavi dovoljenja samo za lastnika,
tudi pri zamenjavi obstoječe datoteke. V sistemu Windows sami konfigurirajte ACL datoteke;
biti načina POSIX ne zagotavljajo zaščite z ACL v sistemu Windows.
V drugem terminalu v tem imeniku zaženite `npm run client`Odjemalec prebere
ta žeton in pripne `2026-07-28`;
strežnik preverja HS256, potek veljavnosti, izdajatelja, občinstvo, uporabnika in `User.Read` obseg
pri vsaki zahtevi. Ob ponovnem zagonu strežnika nastavite enak `JWT_SECRET` .

Strežnik se veže na `127.0.0.1:8000/mcp`, zavrača nezaupanja vredne vrednosti Host/in Origin,
ter ne vzdržuje sejnih prenosov. `process-files` prejme svoj seznam datotek
izrecno, namesto da bi ohranjal skrito stanje posamezne seje. Odjemalec
poroča `Files processed: 3`: primer šteje podana imena; teh datotek ne
bere. V `src/server.ts`, spremenite zahtevani obseg iz `User.Read`
v `User.Write`, znova zgradite in zaženite, da opazite `403`. Obnovite prvotni
obseg in po koncu znova izvedite gradnjo.

## Koncepti

Spletni žeton JSON (JWT) vsebuje trditve, kot sta izdajatelj in ciljno občinstvo.
HS256 podpiše žeton z uporabo skupne skrivnosti; obseg določa dovoljenje.
Ta lokalna vaja ni avtorizacijski strežnik OAuth.

## Odpravljanje težav

Če odjemalec ali skript za preverjanje žetona sporoči `Run npm run generate first`,
zaženite `npm run generate` iz tega imenika, da ustvarite `.env.token`, nato poskusite znova.

Če odjemalec prejme `401`, ustvarite nov žeton z isto `JWT_SECRET`
skrivnostjo kot delujoči strežnik. Če je povezava zavrnjena,
preverite, ali strežnik deluje.

## Zaženite regresijske teste

Zaženite `npm test` iz tega imenika za regresijske teste ustvarjanja žetona in datoteke z žetonom.
Te teste izvaja tudi skupni nabor preverjanj JavaScript.
Preizkus dovoljenj POSIX je v sistemu Windows preskočen in ne preverja ACL-jev sistema Windows.

## Preverite svoje razumevanje

Ali veljaven podpis sam po sebi zagotavlja dostop? Ne. Ta strežnik preverja tudi
trditve žetona in zahtevani obseg.

## Povzetek

Strežnik preverja podpis žetona, trditve in zahtevani obseg.

## Kaj sledi

Nadaljujte na [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->