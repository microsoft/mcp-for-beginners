# Naučite se podpisanih zahtevkov JWT

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Podpišite in preverite lokalni učni žeton brez zagona strežnika MCP.

## Kaj se boste naučili

Prepoznajte pogoste zahtevke JWT in pojasnite, kaj preverja podpis.

## Predpogoji

Uporabite CPython **3.13.17** in **PyJWT[crypto]==2.15.1**.
Vzorci MCP v širšem gradivu uporabljajo **mcp==2.3.0**; ta uvodna laboratorijska vaja pa ne
ponuja končne točke MCP.

## Nastavitev in zagon

Iz tega imenika:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

V sistemu macOS ali Linux aktivirajte z `source .venv/bin/activate`.
Program ustvari začasni ključ RSA, podpiše petminutni JWT RS256,
ter preveri podpis, izdajatelja, občinstvo in potek veljavnosti, preden izpiše zahtevke.
Ključ in žeton se ne shranita na disk.

Izhod je slovar Python, ki vsebuje `iss` (izdajatelj), `aud` (predvideno
občinstvo), `sub` (subjekt), `client_id`, `scope`, `iat` (čas izdaje), in
`exp` (potek veljavnosti). Časi se pri vsakem zagonu spremenijo.

## Kaj se naučite

Žetoni JSON Web (JWT-ji) vsebujejo zahtevke: izjave, na primer kdo je izdal žeton in
komu je namenjen. RS256 je algoritem za podpisovanje, ki uporablja zasebni ključ
za podpisovanje in javni ključ za preverjanje. JWKS je objavljen nabor javnih ključev, ki
ga lahko preveritelj uporabi za preverjanje podpisov.

Podpisovanje JWT dokazuje celovitost, ne pa prijave OAuth ali avtorizacijskega
strežnika. Ustvarjeni ključ v vzorcu je namenjen samo učenju; tega laboratorija ne
uporabljajte za ustvarjanje žetonov za zaščiteni strežnik.
Osnovni [strežnik MCP](../../basic/python/README.md) namesto tega zaupa
JWKS-u zunanjega izdajatelja in zahteva dostopni žeton, vezan na vir.

Zaženite [skupne teste Python](../../../../tests/python/README.md) iz
korena repozitorija za laboratorij in primere napak pri preverjanju HTTP v živo.
Interaktivna prijava in PKCE v tem laboratoriju nista implementirana.

Referenca: [uporaba PyJWT](https://pyjwt.readthedocs.io/en/stable/usage.html).

## Odpravljanje težav

Če Python ne more uvoziti `jwt` ali `cryptography`, aktivirajte navidezno okolje
in znova zaženite `python -m pip install -r requirements.txt` iz tega imenika.

## Preverite svoje razumevanje

Ali podpis JWT implementira prijavo OAuth? Ne. Podpisovanje dokazuje celovitost;
prijava in avtorizacija zahtevata dodatne mehanizme.

## Povzetek

Podpis JWT ščiti zahtevke pred neopaženimi spremembami; ne
implementira prijave.

## Kaj sledi

Nadaljujte z [osnovnim strežnikom MCP](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->