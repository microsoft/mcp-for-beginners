# Preverjanje pristnosti v podjetjih v Pythonu

> Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

delegiranje uporabnika, razširitev za poverilnice odjemalca in preverjanje pristnosti, upravljano v podjetju,
z lokalnim ponudnikom identitete (IdP), lokalnim avtorizacijskim strežnikom MCP in dvema
lokalnima strežnikoma MCP. Najprej preberite [pregled lekcije](../../README.md) .

> [!CAUTION]
> To so učni pripomočki, ne produkcijska koda. Žetone podpisujejo z
> začasnimi ključi ES256, ustvarjenimi v pomnilniku, uporabljajo fiksno uro in usmerjajo
> zahteve »HTTP« prek klicev funkcij. Ne objavljajo JWKS, ne menjajo
> ključev, ne shranjujejo varno skrivnosti in ne odpirajo vtičnice. V resničnih uvedbah uporabite ponudnika identitete in
> podporo OAuth iz SDK-ja MCP.

## Predpogoji in nastavitev

Uporabite Python 3.13.17. V tem imeniku:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V sistemu macOS/Linuxu aktivirajte z `source .venv/bin/activate` namesto tega.
Edina fiksna različica je MCP SDK 2.3.0. Namesti tudi PyJWT in `cryptography`, ki ga
učni pripomočki uporabljajo za podpisovanje žetonov. Če želite teste zagnati s pytest, namestite tudi
`"pytest>=9.2.0,<10"`. Deluje tudi `unittest` izvajalnik iz standardne knjižnice.

## Zagon

```powershell
python -W error demo.py
```

Predstavitev izvede osem scenarijev in izpiše eno poročilo JSON. Poročilo nikoli ne
vsebuje žetona. Primerjajte ga s
[pričakovanim izhodom](../../README.md#expected-output).

Če želite znova ustvariti prepise HTTP v `../../transcripts`, zaženite:

```powershell
python -W error demo.py --write-transcripts
```

Test primerja shranjene prepise z na novo ustvarjenimi, zato jih znova ustvarite
vsakič, ko spremenite učni pripomoček.

## Preverjanje

```powershell
python -W error -m pytest -q
```

Ali pa brez pytest:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

Pričakujte 33 uspešnih testov. Ne potrebujejo omrežja: en test onemogoči vtičnice in
izvede vse scenarije. Vsak test se zaključi z revizijo, ki preveri vsak izdani ali
sprejeti žeton glede na omejitve iz konfiguracije, zato test, ki ga izvede, spodleti, če potek razširi
dostop. Glejte
[Preverite vedenje](../../README.md#verify-the-behavior) za preslikavo testov
na posamezna merila.

## Vsebina tega imenika

| Datoteka | Funkcija |
| --- | --- |
| `idp.py` | IdP za podjetja. Prijavi uporabnike, nato pa zamenja žeton ID za ID-JAG (RFC 8693) v skladu s pravilnikom skupin. |
| `authorization_server.py` | Avtorizacijski strežnik MCP z izdajateljem, ki vsebuje pot. Podpira `authorization_code` s PKCE, `refresh_token`, `client_credentials`in grant JWT bearer za ID-JAG. Žetone za osvežitev zavrne, razen če so konfigurirani. |
| `resource_server.py` | Plast HTTP strežnika MCP. Preverja `typ`, `iss`, `aud`, obseg in `Mcp-Method` ter `Mcp-Name` glave in streže metapodatke zaščitenega vira. |
| `discovery.py` | Ustvari URL-je metapodatkov v vrstnem redu SEP-2351 in preveri metapodatke `issuer`. |
| `client.py` | Trije odjemalci: delegiranje uporabnika, storitev in posrednik EMA. Tudi preverjanje RFC 9207, pogajanje o razširitvah, nadomestni način in poverilnice, vezane na izdajatelja. |
| `world.py` | Poveže udeležence v en svet v pomnilniku, usmerja zahteve po gostitelju in poti ter zavrne vsak gostitelj, ki ga ne upravlja. |
| `tokens.py` | Pomožne funkcije za podpisovanje in preverjanje JWT, namenjene samo poučevanju. |
| `wire.py` | Majhni tipi zahtev in odgovorov, podobni HTTP. |
| `asgi.py` | Vmesnik ASGI, ki ponudnikom OAuth iz SDK-ja MCP omogoča klicanje učnih pripomočkov znotraj procesa. |
| `demo.py` | Izvede scenarije, izpiše poročilo in izriše prepise. |
| `test_enterprise_auth.py` | Testi. |

## Preizkusite drugačno nastavitev učnega pripomočka

`world.build_world()` sprejema argumente s ključnimi besedami, ki vsakič spremenijo samo eno stvar.
Na primer, v metapodatkih avtorizacijskega strežnika izklopite profil ID-JAG
in posredniku EMA dodelite nadomestnega odjemalca. V tem imeniku zaženite:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

Pričakovani izhod:

```text
200 ['fallback:authorization_code']
```

Brez `fallback=`, posrednik sproži `ExtensionUnavailable` še preden pošlje
kakršno koli zahtevo za žeton. Za druge nastavitve preberite `build_world` v `world.py` ; na primer
kot je `metadata_location`, `issue_refresh_tokens`, `include_iss`in
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->