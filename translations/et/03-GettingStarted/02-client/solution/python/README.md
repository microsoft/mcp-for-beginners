# Python MCP klient

See õppetund järgib [MCP spetsifikatsioon 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käivitage klient, mis käivitab kohaliku MCP-serveri ja suhtleb sellega.

## Mida õpite

Avastage serveri võimalused, lugege ressurssi ja kutsuge tööriista.

## Eeltingimused

Kasutage CPythoni **3.13.17** ja **mcp==2.3.0**.

## Seadistamine ja käivitamine

Sellest kataloogist:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

macOS-is või Linuxis aktiveerige keskkond käsuga `source .venv/bin/activate`.
Klient käivitab `server.py` stdio kaudu käsuga `sys.executable`, avastab
serveri, loetleb tööriistad ja ressursid, loeb `greeting://World`ning kutsub
`add(1, 7)`. Tööriista tulemus on `{"result": 8}`.
Stdio tähendab, et protsessid vahetavad sõnumeid standardse sisendi ja väljundi kaudu;
`sys.executable` tuvastab kliendi käitamiseks kasutatava Pythoni interpretaatori.

## Mida õpite

`Client(..., mode="2026-07-28")` väldib automaatset tagasiminekut vanale
käepigistusele (esialgne protokolli kokkuleppimise vahetus). Kinnitatud režiim salvestab vahemällu
sünteetilise avastamistulemuse: väärtuse, mis on loodud
kohapeal, mitte serverilt saadud. Seetõttu,
`session.discover()` võib tagastada tulemuse ilma serveriga ühendust võtmata. Klient
kasutab selgesõnaliselt `send_discover("2026-07-28")`, valideerib `DiscoverResult`ning
võtab saadud tulemuse kasutusele järgnevate päringute jaoks.
Tüübitud tulemiobjektid pakuvad `.tools`, `.resources`, ning `.resource_templates`;
need ei ole tavalised loendid.

Käivitage hoidla juurkataloogist
[ühised Pythoni testid](../../../tests/python/README.md).
Need käivitavad kliendi ka teisest töökataloogist.

Valikulise kohaliku koodiotsingu harjutuse kohta leiate lisateavet teemast
[koodiotsing stdio kaudu](./code-lookup/README.md). Seal uuritakse erinevust
kausta valimise, protsessiõiguste ja mudeliandmete avalikustamise vahel.

Lähtekoodi muster: [ametliku SDK kliendi transpordid](https://py.sdk.modelcontextprotocol.io/client/transports/).

## Tõrkeotsing

Kui klient ei saa importida `mcp`, aktiveerige keskkond, kuhu paigaldasite
vajalikud paketid. Kui avastamine ebaõnnestub, kontrollige veaväljundit ja veenduge, et
kliendi- ja serverifailid asuvad selles lahenduse kataloogis.

## Kontrollige, mida olete õppinud

Miks saadab see klient selgesõnalise avastamispäringu? Ainuüksi kinnitatud režiim võib
tagastada vahemällu salvestatud sünteetilise tulemuse, selle asemel et serveriga ühendust võtta.

## Kokkuvõte

Klient käivitab serveri, avastab selle võimalused ja kutsub tööriista.

## Järgmisena

Jätkake teemaga [LLM-kliendi õppetund](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->