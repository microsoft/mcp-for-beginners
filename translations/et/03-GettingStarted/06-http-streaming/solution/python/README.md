# MCP edenemisteabe voogedastus HTTP kaudu

See õppetund lähtub [MCP spetsifikatsioonist 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käivita kohalik HTTP-server ja klient, mis annavad tööriistakutse ajal edenemisest teada.

## Mida õpid

Võta Streamable HTTP kaudu vastu päringupõhiseid edenemisteavitusi.
Need teavitused kuuluvad neid käivitanud tööriistapäringule.

## Eeldused

Kasuta CPythoni **3.13.17** ja **mcp==2.3.0**.

## Seadistamine ja käivitamine

Sellest kataloogist:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

macOS-is või Linuxis aktiveeri käsuga `source .venv/bin/activate`.
Käivita teises terminalis, kasutades sama keskkonda `python client.py`.
Lõpp-punkt on `http://127.0.0.1:8000/mcp`.
Oota järjest suuremaid edenemisteateid `1.0/3.0`, `2.0/3.0`, `3.0/3.0`, millele järgnevad
töödeldud failinimed ja teade `hello`.

## Mida õpid

`process_files` simuleerib tööd ega loe faile kettalt.
`ctx.report_progress` saadab teavitused Server-Sent Events-ina (SSE) kaudu
HTTP POST-i vastuses. Tavaline FastAPI `/stream` marsruut ei ole MCP
teostus ega seda siin kasutata. Vana `welcome.html` ei paku see näidis
.

Server on olekuvaba: iga päring kannab oma protokollikonteksti. See
kuulab ainult loopback-liidesel (kohalikus masinas) ning valideerib Host- ja Origin-
päiseid, et piirata aktsepteeritavaid aadresse ja brauseri päritolukohti.
Klient kasutab tänapäevast avastamist ja päringupõhiseid metaandmeid. See ei saada
`initialize`, ei kasuta seansipäist ega ava eraldiseisvat GET-voogu.
Ära luba `json_response=True` , kui vajad voogedastatavat edenemisteavet.
See autentimata kohalik õppetund ei ole internetis juurutamiseks mõeldud; jätka
autoriseerimise õppetunniga enne lõpp-punkti teistele kasutajatele avamist.

Käivita [ühised Pythoni testid](../../../tests/python/README.md) hoidla juurkataloogist.
Need kontrollivad päris HTTP-edenemisteavet, marsruutimise päiseid ja versiooni
vigu/Origin-väärtusi.

Lähtekoodi näited: [SDK edenemisteave](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
ja [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## Tõrkeotsing

Kui klient ei saa ühendust, kontrolli, kas server töötab endiselt
esimeses terminalis ja kas port 8000 pole juba kasutusel. Kui importimine ebaõnnestub,
aktiveeri keskkond, kuhu nõuded paigaldasid.

## Kontrolli, kas said aru

Kas `process_files` loeb faile kettalt? Ei. See simuleerib tööd ja annab teada
etteantud nimede edenemisest.

## Kokkuvõte

Klient saab päringupõhist edenemisteavet, kui kohalik HTTP-server töötab.

## Mis järgmiseks

Jätka [MCP Inspectoriga](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->