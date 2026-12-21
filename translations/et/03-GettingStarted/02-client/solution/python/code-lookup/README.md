# Valikuline harjutus: kohaliku koodiotsing stdio kaudu

See õppetund kasutab [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Kasuta CPythonit **3.13.17** ja **mcp==2.3.0**, nagu
[Pythoni kliendi seadistuses](../README.md). Vaja läheb ka Giti.

Loo ajutine Giti hoidla, vali see selgesõnaliselt ja kasuta MCP
klienti kohaliku otsingutööriista leidmiseks ja käivitamiseks. Pilvekontot pole vaja.
Pärast kindla versiooni sõltuvuse paigaldamist pole harjutuse jaoks võrguühendust vaja.

## Valmista ette ajutine hoidla

Vali sellest kataloogist **uus tühi** kaust. Need näited loovad
kausta nimega `lookup-fixture` süsteemi ajutisse kataloogi ja kopeerivad sinna
ainult kaasasoleva näite. Kui see tee on juba olemas, vali mõni teine.

PowerShell:

```powershell
$env:LOOKUP_REPO = Join-Path $env:TEMP "lookup-fixture"
New-Item -ItemType Directory -Path $env:LOOKUP_REPO -ErrorAction Stop
git init $env:LOOKUP_REPO
Copy-Item fixture\example.py $env:LOOKUP_REPO
python client.py
```

macOS või Linux:

```bash
export LOOKUP_REPO="$(mktemp -d)"
git init "$LOOKUP_REPO"
cp fixture/example.py "$LOOKUP_REPO/"
python client.py
```

Klient käivitab `server.py` valitud kataloogiga, saadab tõelise
`server/discover`päringu, loetleb `find_symbol`tööriistad ja käivitab selle `parse_config`jaoks. Tulemuses
on määratluse asukoht 1. real ja väljakutse asukoht 6. real failis
`load_config`Proovi ajutist `example.py` muuta ja klient uuesti käivitada.
Kui oled lõpetanud, eemalda ainult enda loodud ajutine kaust.

## Mõista piire

- Kausta valimine ei tähenda liivakastis käitamist. Serveriprotsessil on need
  operatsioonisüsteemi õigused, mis on selle käivitanud kasutajal. Kasuta ajutist kausta,
  kontrolli iga serverit enne selle käivitamist ja vajaduse korral rakenda operatsioonisüsteemi tasemel isolatsiooni.
- See näidis loeb ainult `example.py` ega loo indeksit ega vahemälu.
  Teised kohalikud koodiotsingu serverid võivad luua indekseid või vahemälu. `git init`
  ise loob `.git` kataloogi.
- See klient ei loo ühendust mudeliga. Mudeliga ühendatud klient võib saata
  tagastatud lähtekoodiread oma teenusepakkujale. Enne sellise integratsiooni
  lubamist vaata andmed ja õigused üle; ära saada saladusi.
- Tööriist parsib Pythoni süntaksit faili käivitamata. See leiab otsesed
  nimega tehtud väljakutsed, mitte täieliku ega kontrollitud väljakutsegraafi: aliased, meetodid,
  dünaamilised väljakutsed, impordid ja käitusaegne käitumine vajavad eraldi analüüsi.
  Funktsiooni dekoraatorites ja vaikeväärtustes olevad väljakutsed omistatakse ümbritsevale
  funktsioonile või selle puudumisel mooduli tasemele. Loetakse kuni 64 KiB
  ning keeldutakse sümbollingiga viidatud `example.py`.

Käivita [Module 03 ühised Pythoni testid](../../../../tests/python/README.md)
et testida avastamist, väljakutseid ja vigade käsitlemist. Kogukonna näitena
[Sem](https://github.com/Ataraxy-Labs/sem) on avatud lähtekoodiga koodiotsingu
server, mis rakendab sarnaseid ideid päris hoidlates. See pole kohustuslik ega
selle harjutuse poolt heaks kiidetud.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->