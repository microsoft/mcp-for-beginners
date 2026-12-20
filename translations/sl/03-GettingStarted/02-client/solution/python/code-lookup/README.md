# Izbirna vaja: lokalno iskanje kode prek stdio

Ta lekcija je usklajena s [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Uporabite CPython **3.13.17** in **mcp==2.3.0**, kot v
[nastavitvi odjemalca Python](../README.md). Potrebovali boste tudi Git.

Ustvarite začasni repozitorij Git, ga izrecno izberite in uporabite odjemalca MCP
za odkrivanje in klicanje lokalnega orodja za iskanje. Račun v oblaku ni potreben.
Po namestitvi določene različice odvisnosti vaja ne potrebuje dostopa do omrežja.

## Pripravite začasni repozitorij

V tem imeniku izberite **novo, prazno** mapo. Ti primeri ustvarijo
mapo z imenom `lookup-fixture` v začasnem imeniku sistema in vanjo kopirajo
samo priloženi primer. Če ta pot že obstaja, izberite drugo.

PowerShell:

```powershell
$env:LOOKUP_REPO = Join-Path $env:TEMP "lookup-fixture"
New-Item -ItemType Directory -Path $env:LOOKUP_REPO -ErrorAction Stop
git init $env:LOOKUP_REPO
Copy-Item fixture\example.py $env:LOOKUP_REPO
python client.py
```

macOS ali Linux:

```bash
export LOOKUP_REPO="$(mktemp -d)"
git init "$LOOKUP_REPO"
cp fixture/example.py "$LOOKUP_REPO/"
python client.py
```

Odjemalec zažene `server.py` z izbranim imenikom, pošlje dejanski
`server/discover`, izpiše `find_symbol`in ga pokliče za `parse_config`. Rezultat
označuje njegovo definicijo v 1. vrstici in klic v 6. vrstici znotraj
`load_config`Poskusite urediti začasni `example.py` in znova zaženite odjemalca.
Ko končate, odstranite samo začasno mapo, ki ste jo ustvarili.

## Razumevanje omejitev

- Izbira mape ne pomeni peskovniške izolacije. Proces strežnika ima dovoljenja operacijskega
  sistema uporabnika, ki ga je zagnal. Uporabite začasno mapo,
  pred zagonom preglejte vsak strežnik in po potrebi uporabite izolacijo na ravni operacijskega sistema.
- Ta primer bere samo `example.py` in ne ustvari indeksa ali predpomnilnika.
  Drugi lokalni strežniki za iskanje kode lahko zapisujejo indekse ali predpomnilnike. `git init`
  sam zapisuje `.git` imenik.
- Ta odjemalec se ne poveže z modelom. Odjemalec, povezan z modelom, lahko pošlje
  vrnjene vrstice izvorne kode svojemu ponudniku. Preden omogočite takšno integracijo, preverite podatke in dovoljenja;
  ne pošiljajte skrivnosti.
- Orodje razčleni sintakso Pythona, ne da bi izvedlo datoteko. Poroča o neposrednih
  klicih imen, ne pa o popolnem ali preverjenem grafu klicev: vzdevki, metode,
  dinamični klici, uvozi in izvajanje med izvajanjem zahtevajo ločeno analizo.
  Klici v dekoratorjih funkcij in privzetih vrednostih se pripišejo nadrejeni
  funkciji ali obsegu modula, če nadrejene funkcije ni. Prebere največ 64 KiB
  in zavrne simbolno povezano datoteko `example.py`.

Zaženite [skupne teste Python za Modul 03](../../../../tests/python/README.md)
za preizkus odkrivanja, klicev in obravnave napak. Kot skupnostni primer
[Sem](https://github.com/Ataraxy-Labs/sem) je odprtokodni strežnik za iskanje kode,
ki uporablja sorodne zamisli v resničnih repozitorijih. Za to vajo ni potreben in ga vaja ne
priporoča.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->