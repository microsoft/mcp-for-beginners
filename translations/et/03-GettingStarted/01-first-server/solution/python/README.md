# Pythoni esimene MCP-server

See õppetund põhineb [MCP spetsifikatsioonil 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Koosta kohalik server, mis pakub aritmeetikavahendeid ja tervitusressurssi.
Server kasutab standardset sisendit ja väljundit (stdio) et vahetada struktureeritud
JSON-RPC-sõnumeid kliendiga.

## Mida õpid

Käivita stdio-server ja ühenda klient selle tööriistade ning ressursiga.

## Eeldused

Kasuta CPythonit **3.13.17** ja ametlikku Pythoni SDK-d **mcp==2.3.0**.

## Seadistamine ja käivitamine

Loo selles kataloogis virtuaalkeskkond ja aktiveeri see:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

macOS-is või Linuxis aktiveeri käsuga `source .venv/bin/activate` selle asemel.
Server ootab stdin-is JSON-RPC-sõnumeid; jõudeolekus terminal on ootuspärane.
Peatumiseks vajuta Ctrl+C. Näidiskliendi proovimiseks ava teine terminal,
aktiveeri sama virtuaalkeskkond ja käivita sellest kataloogist:

```sh
python ../../../02-client/client_example_python.py
```

Klient käivitab oma serveri, leiab selle üles ja kutsub `add` ja `subtract`,
ning loeb `greeting://World`. Selle väljund sisaldab tulemusi `8` ja `6` ning
tervitust `Hello, World!`. Serveri tee leitakse sinu
praegusest kataloogist sõltumatult. Kui oled lõpetanud, peata esimene server eraldi.

## Mida õpid

`MCPServer` tuletab tüübivihjete põhjal tööriistade skeemid ja registreerib dünaamilise
ressursimalli. Skeem kirjeldab tööriista eeldatavaid sisendeid; ressursi
mall sisaldab muutujat, näiteks `{name}` aadressil `greeting://{name}`. Tüübivihje
näiteks `a: int`, määrab eeldatava Pythoni väärtuse tüübi. SDK haldab
avastamist ja päringu metaandmeid (päringuga kaasnevat teavet)ning tõrkeid.
Kohandatud protokollivoo adapterit ega lähtestuskäepigistust pole vaja.

Järgige hoidla juurkataloogist
[ühiseid Pythoni testimisjuhiseid](../../../tests/python/README.md).
Need testivad tegelikku stdio-serverit, mõlemat tööriista, ressursimalli,
vigaseid argumente, deterministlikke loendeid, vahemäluvihjeid ja toetamata versioone.

Lähtekoodimuster: [ametliku SDK esimesed sammud](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## Tõrkeotsing

Kui klient ei saa importida `mcp`, aktiveeri keskkond, kuhu paigaldasid
vajalikud paketid. Kui server näib jõude olevat, on see ootuspärane, kuni klient
saadab stdio kaudu päringu.

## Kontrolli, kas said aru

Kas näidisklient vajab serverit, mille käivitasid esimeses terminalis?
Ei. See käivitab oma serveriprotsessi.

## Kokkuvõte

Server pakub stdio kaudu aritmeetikavahendeid ja tervitusressurssi.

## Järgmisena

Jätka teemaga [sinu esimene klient](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->