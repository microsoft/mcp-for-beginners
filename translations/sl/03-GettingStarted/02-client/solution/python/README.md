# Odjemalec MCP za Python

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Zaženite odjemalca, ki zažene lokalni strežnik MCP in z njim komunicira.

## Kaj se boste naučili

Odkrijte zmogljivosti strežnika, preberite vir in pokličite orodje.

## Predpogoji

Uporabite CPython **3.13.17** in **mcp==2.3.0**.

## Nastavite in zaženite

Iz tega imenika:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

V macOS ali Linuxu aktivirajte z `source .venv/bin/activate`.
Odjemalec zažene `server.py` prek stdio z `sys.executable`, odkrije
strežnik, navede orodja in vire, prebere `greeting://World`, ter pokliče
`add(1, 7)`. Rezultat orodja je `{"result": 8}`.
Stdio pomeni, da si procesa izmenjujeta sporočila prek standardnega vhoda in izhoda;
`sys.executable` določa tolmač Python, ki izvaja odjemalca.

## Kaj se boste naučili

`Client(..., mode="2026-07-28")` preprečuje samodejni preklop na zastarelo
rokovanje (začetno izmenjavo za dogovor o protokolu). V načinu s pripeto konfiguracijo se predpomni
sintetični rezultat odkrivanja: vrednost, ustvarjena
lokalno, namesto da bi bila prejeta od strežnika. Zato
`session.discover()` lahko vrne brez vzpostavitve stika s strežnikom. Odjemalec
izrecno uporabi `send_discover("2026-07-28")`, preveri `DiscoverResult`, ter
prevzame vrnjeni rezultat za nadaljnje zahteve.
Objekti z določenim tipom razkrivajo `.tools`, `.resources`, in `.resource_templates`;
niso zgolj seznami.

Iz korenskega imenika repozitorija zaženite
[skupne teste Python](../../../tests/python/README.md).
Teste zaženejo tudi iz drugega delovnega imenika.

Za neobvezno lokalno vajo iskanja kode glejte
[iskanje kode prek stdio](./code-lookup/README.md). Raziskuje razliko
med izbiro mape, dovoljenji procesa in izpostavljenostjo podatkov modelu.

Izvorni vzorec: [transporti odjemalca uradnega SDK-ja](https://py.sdk.modelcontextprotocol.io/client/transports/).

## Odpravljanje težav

Če odjemalec ne more uvoziti `mcp`, aktivirajte okolje, v katerem ste namestili
zahteve. Če odkrivanje ne uspe, preverite izpis napake in preverite, ali so
datoteke odjemalca in strežnika prisotne v tem imeniku rešitve.

## Preverite svoje razumevanje

Zakaj ta odjemalec pošlje izrecno zahtevo za odkrivanje? Že sam način pripenjanja lahko
vrne predpomnjen sintetični rezultat, namesto da bi vzpostavil stik s strežnikom.

## Povzetek

Odjemalec zažene strežnik, odkrije njegove zmogljivosti in pokliče orodje.

## Kaj sledi

Nadaljujte z [lekcijo o odjemalcu LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->