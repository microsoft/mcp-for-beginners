# Neobavezna vježba: lokalno pretraživanje koda putem stdio

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Upotrijebite CPython **3.13.17** i **mcp==2.3.0**, kao u
[uputama za postavljanje Python klijenta](../README.md). Trebat će vam i Git.

Stvorite privremeni Git repozitorij, izričito ga odaberite i upotrijebite MCP
klijent za otkrivanje i pozivanje lokalnog alata za pretraživanje. Nije potreban račun u oblaku.
Nakon instalacije zaključane ovisnosti, za vježbu nije potreban pristup mreži.

## Pripremite privremeni repozitorij

U ovom direktoriju odaberite **novu, praznu** mapu. Ovi primjeri stvaraju
mapu naziva `lookup-fixture` unutar privremenog direktorija sustava i kopiraju
samo priloženi primjer u nju. Ako ta putanja već postoji, odaberite drugu.

PowerShell:

```powershell
$env:LOOKUP_REPO = Join-Path $env:TEMP "lookup-fixture"
New-Item -ItemType Directory -Path $env:LOOKUP_REPO -ErrorAction Stop
git init $env:LOOKUP_REPO
Copy-Item fixture\example.py $env:LOOKUP_REPO
python client.py
```

macOS ili Linux:

```bash
export LOOKUP_REPO="$(mktemp -d)"
git init "$LOOKUP_REPO"
cp fixture/example.py "$LOOKUP_REPO/"
python client.py
```

Klijent pokreće `server.py` s odabranim direktorijem, šalje stvarni zahtjev za
`server/discover`popisuje `find_symbol`i poziva ga za `parse_config`.
Rezultat navodi njegovu definiciju u retku 1 i poziv u retku 6 unutar
`load_config`Isprobajte urediti privremeni `example.py` i ponovno pokrenite klijent.
Kad završite, uklonite samo privremenu mapu koju ste stvorili.

## Razumijevanje ograničenja

- Odabir mape ne znači da je ona u izoliranom okruženju. Proces poslužitelja ima iste dozvole operacijskog
  sustava kao korisnik koji ga je pokrenuo. Upotrijebite privremenu mapu,
  pregledajte svaki poslužitelj prije pokretanja i po potrebi primijenite izolaciju na razini operacijskog sustava.
- Ovaj ogledni primjer čita samo `example.py` i ne stvara indeks ni predmemoriju.
  Drugi lokalni poslužitelji za pretraživanje koda mogu zapisivati indekse ili predmemorije. `git init`
  sam zapisuje direktorij `.git` .
- Ovaj se klijent ne povezuje s modelom. Klijent povezan s modelom može poslati
  vraćene retke izvornog koda svom pružatelju usluge. Prije
  omogućivanja takve integracije pregledajte podatke i dozvole; nemojte slati tajne.
- Alat obrađuje sintaksu Pythona bez izvršavanja datoteke. Prijavljuje izravne
  pozive po imenu, a ne potpun ili provjeren graf poziva: pseudonimi, metode,
  dinamički pozivi, uvozi i ponašanje tijekom izvođenja zahtijevaju zasebnu analizu.
  Pozivi u dekoratorima funkcija i zadanim vrijednostima pripisuju se obuhvatnoj
  funkciji ili, ako je nema, opsegu modula. Čita najviše 64 KiB
  i odbacuje datoteku povezanu simboličkom vezom `example.py`.

Pokrenite [zajedničke Python testove za modul 03](../../../../tests/python/README.md)
kako biste isprobali otkrivanje, pozive i obradu pogrešaka. Kao primjer zajednice,
[Sem](https://github.com/Ataraxy-Labs/sem) je poslužitelj otvorenog koda za pretraživanje koda
koji primjenjuje srodne ideje na stvarne repozitorije. Nije obavezan niti ga
ova vježba preporučuje.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->