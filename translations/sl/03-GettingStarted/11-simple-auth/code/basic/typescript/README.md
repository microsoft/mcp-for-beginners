# Lokalno preverjanje pristnosti z žetonom Bearer

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Zaženite lokalni strežnik, zaščiten s poverilnico vrste Bearer.

## Kaj se boste naučili

Z zahtevo pošljite učni žeton in opazujte zavrnitev neveljavnega žetona.

## Predpogoji

Uporabite Node.js 26.14.0 LTS. To je lokalna učna poverilnica, ne strežnik OAuth
za avtorizacijo ali zasnova za produkcijsko okolje. Oddaljene uvedbe
zahtevajo HTTPS in avtorizacijski tok, določen v specifikaciji.
Najprej preglejte [lekcijo o preverjanju pristnosti](../../../README.md) najprej.

## Nastavitev in zagon

V tem imeniku namestite odvisnosti in zgradite vzorčni program:

```sh
npm ci
npm run build
```

V PowerShellu ustvarite naključni učni žeton in zaženite strežnik:

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

Prikazani žeton si zasebno kopirajte; ne dodajte ga v sistem za nadzor različic in ne delite izpisa terminala.
V drugem terminalu PowerShell v tem imeniku nastavite
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` in zaženite
`npm run client`.
Zaklenjeni odjemalec odkrije strežnik in pokliče `get-current-time`.
Izhod prikaže to orodje in vključuje trenutni čas UTC; čas se spreminja.
Strežnik posluša samo na `127.0.0.1:8000`, preverja glavi Host in Origin ter preverja veljavnost
poverilnice Bearer pri vsaki zahtevi. Ne ustvari seje MCP.

Spremenite vrednost okoljske spremenljivke odjemalca, da preverite `401 Unauthorized`. Manjkajoče
poverilnice in poverilnice brez predpone `Bearer` so prav tako zavrnjene.

## Pojmi

Poverilnica vrste Bearer omogoča dostop vsakomur, ki jo predloži. Ohranite jo zasebno.
Ta vzorec primerja lokalni žeton; ne izdaja in ne preverja žetonov OAuth.

## Odpravljanje težav

Če se odjemalec ne more povezati, preverite, ali strežnik še deluje, ali oba
terminala uporabljata isti žeton in ali vrata 8000 ne uporablja drug proces.

## Preverite svoje razumevanje

Ali je učni žeton produkcijska izvedba OAuth? Ne. Ta primer
uporablja lokalno poverilnico Bearer in ne implementira avtorizacijskega strežnika.

## Povzetek

Odjemalec pri vsaki zahtevi strežniku pošlje lokalni učni žeton.

## Kaj sledi

Nadaljujte z [rešitvijo za preverjanje pristnosti](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->