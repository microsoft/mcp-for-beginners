# Madala taseme Python stdio-server

See õppetund on suunatud [MCP spetsifikatsioonile 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uuri serverit, mis käsitleb MCP tööriistapäringuid standardse sisendi ja väljundi kaudu.
Host käivitab serveri alamprotsessina ja vahetab JSON-RPC-sõnumeid
(struktureeritud päringuid ja vastuseid) nende voogude kaudu.

## Mida õpid

Kasuta madala taseme käsitlejaid tööriistade loetlemiseks ja kutsete valideerimiseks.

## Eeldused

Kasuta CPythonit **3.13.17** ja **mcp==2.3.0**.

## Seadistamine ja käivitamine

Sellest kataloogist:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

macOS-is või Linuxis aktiveeri keskkond käsuga `source .venv/bin/activate`.
Server ootab stdin-il. Ühenda moodne MCP-host, kasutades selle keskkonna
Pythoni käivitatavat faili ja absoluutset teed failini `server.py`.
Hoia diagnostikaväljund stderr-is: stdout sisaldab ainult JSON-RPC-d.
Server logib edastatud nimed ja numbrid stderr-i. Kasuta mittetundlikke
näidisväärtusi ja vaata logid enne jagamist üle.

## Mida õpid

Madala taseme `Server` võtab vastu `on_list_tools` ja `on_call_tool` käsitlejad,
mitte vanu dekoraatoreid. See pakub `add`, `multiply`, `get_greeting`, ja
`get_server_info`. Erinevalt `MCPServer`, peab madala taseme käsitleja valideerima
argumente; see näide valideerib iga kutse reklaamitud JSON-skeemi alusel.
Skeem kirjeldab oodatavaid argumendinimesid ja -tüüpe.
Vigased argumendid ja tundmatud tööriistad annavad selgesõnalised veatulemused.
Näiteks kutsudes `add` väärtusega `{"a": 5, "b": 3}` tagastatakse tekst `8`.

Käivita [jagatud Pythoni testid](../../../tests/python/README.md) alates
hoidla juurkataloogist. Need leiavad tegeliku alamprotsessi, kutsuvad kõiki tööriistu ja
kontrollivad moodsaid tulemuse metaandmeid ning toetamata versiooni vigu.

Lähtekoodi muster: [ametlik madala taseme serverijuhend](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Proovi serverit

Pärast jagatud testinõuete installimist käivita see hoidla
juurkataloogist samas Pythoni keskkonnas:

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

Valitud testid peaksid läbima. Need käivitavad oma serveri alamprotsessi, seega
peata server esimeses terminalis, kui oled lõpetanud.

## Tõrkeotsing

Kui importimine ebaõnnestub, aktiveeri keskkond, mis sisaldab näidist ja jagatud
testinõudeid. Kui avastamine Windowsis aegub, proovi määrata
`PYTHONUNBUFFERED=1` testiterminalis enne käsu uuesti käivitamist.
PowerShellis määra see käsuga `$env:PYTHONUNBUFFERED = "1"`.

## Kontrolli arusaamist

Mida peab see madala taseme käsitleja tööriista argumentidega tegema? Valideeri need reklaamitud skeemi alusel enne tööriista
käivitamist.

## Kokkuvõte

Server valideerib tööriista sisendid ja vahetab MCP-sõnumeid stdio kaudu.

## Järgmisena

Jätka teemaga [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->