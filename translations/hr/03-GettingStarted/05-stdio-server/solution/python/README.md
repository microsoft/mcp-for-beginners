# Niskorazinski Python stdio poslužitelj

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Istražite poslužitelj koji obrađuje zahtjeve za MCP alate putem standardnog ulaza i izlaza.
Domaćin pokreće poslužitelj kao podproces i razmjenjuje JSON-RPC poruke
(strukturirane zahtjeve i odgovore) putem tih tokova.

## Što ćete naučiti

Upotrijebite niskorazinske rukovatelje za popisivanje alata i provjeru poziva.

## Preduvjeti

Upotrijebite CPython **3.13.17** i **mcp==2.3.0**.

## Postavljanje i pokretanje

Iz ovog direktorija:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Na macOS-u ili Linuxu aktivirajte pomoću `source .venv/bin/activate`.
Poslužitelj čeka na stdin. Povežite se s modernim MCP domaćinom koristeći izvršnu datoteku
Pythona iz ovog okruženja i apsolutnu putanju do `server.py`.
Dijagnostički izlaz zadržite na stderr-u: stdout sadrži samo JSON-RPC.
Poslužitelj zapisuje navedena imena i brojeve u stderr. Upotrijebite neosjetljive
ogledne vrijednosti i pregledajte zapisnike prije dijeljenja.

## Što ćete naučiti

Niskorazinski `Server` prima `on_list_tools` i `on_call_tool` rukovatelje,
a ne zastarjele dekoratore. Izlaže `add`, `multiply`, `get_greeting`, kao i
`get_server_info`. Za razliku od `MCPServer`, niskorazinski rukovatelj mora provjeriti
argumente; ovaj primjer provjerava svaki poziv prema objavljenoj JSON shemi.
Shema opisuje očekivane nazive i vrste argumenata.
Nevaljani argumenti i nepoznati alati daju eksplicitne rezultate pogreške.
Primjerice, poziv `add` s `{"a": 5, "b": 3}` vraća tekst `8`.

Pokrenite [zajedničke Python testove](../../../tests/python/README.md) iz
korijena repozitorija. Oni pronalaze stvarni podproces, pozivaju svaki alat i
provjeravaju metapodatke modernih rezultata i pogreške zbog nepodržane verzije.

Izvorni obrazac: [službeni vodič za niskorazinski poslužitelj](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Isprobajte poslužitelj

Nakon instaliranja zajedničkih testnih preduvjeta, pokrenite ovo iz korijena
repozitorija u istom Python okruženju:

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

Odabrani testovi trebali bi proći. Pokreću vlastiti podproces poslužitelja, zato
zaustavite poslužitelj u prvom terminalu kad završite.

## Rješavanje problema

Ako uvoz ne uspije, aktivirajte okruženje koje sadrži primjer i zajedničke
testne preduvjete. Ako istekne vrijeme čekanja pri otkrivanju u sustavu Windows, pokušajte postaviti
`PYTHONUNBUFFERED=1` u testnom terminalu prije ponovnog pokretanja naredbe.
U PowerShellu to postavite naredbom `$env:PYTHONUNBUFFERED = "1"`.

## Provjerite svoje razumijevanje

Što ovaj niskorazinski rukovatelj mora učiniti s argumentima alata? Provjeriti ih prema
objavljenoj shemi prije pokretanja alata.

## Sažetak

Poslužitelj provjerava ulaze alata i razmjenjuje MCP poruke putem stdio-a.

## Što slijedi

Nastavite s [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->