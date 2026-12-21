# Povežite model z orodji MCP

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Povežite model z lokalnim kalkulatorjem MCP prek odjemalca Python.

## Kaj se boste naučili

Model bo izbral orodje in vrnil njegov rezultat za končni odgovor.

## Predpogoji

Uporabite CPython **3.13.17**, **mcp==2.3.0**, in **openai==3.44.0**.
Potrebujete ponudnika, združljivega z OpenAI, in konfiguriran model.
Oglejte si [primer odjemalca Python](../../../02-client/solution/python/README.md)
za odkrivanje in stdio (standardni vhod in izhod).

## Nastavitev in zagon

V tem imeniku:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

V sistemu macOS ali Linux uporabite `source .venv/bin/activate` in
`[ -e .env ] || cp .env.example .env`. Korak kopiranja ohrani obstoječo
`.env` datoteko.
Izpolnite `OPENAI_BASE_URL`, `OPENAI_API_KEY`in `OPENAI_MODEL` v `.env`.
Uporabite končno točko, združljivo z OpenAI, na primer končno točko svojega vira Azure OpenAI
`https://<resource>.openai.azure.com/openai/v1/`in ime svojega uvedenega modela.
Nikoli ne vključite v repozitorij `.env` in poverilnice ponudnika ne pošiljajte strežniku MCP.
Datoteko hranite zasebno; zahteve ponudniku lahko povzročijo stroške.
Ponudnik prejme poziv, opise orodij in rezultate orodij. Uporabite
neobčutljive primere in preglejte pravilnike ponudnika glede ravnanja s podatki.

```powershell
python client.py
```

Preglejte predlagano ime orodja in argumente, nato vnesite `y` za odobritev
klica. Zavrnitev ali neinteraktiven vnos varno prepreči klic orodja.
Odjemalec izpiše končni odgovor modela v `Add 2 to 20`. Pravilen
aritmetični rezultat je `22`, vendar se lahko ubeseditev in delovanje modela razlikujeta.

Odjemalec zažene `server.py` prek stdio, izrecno odkrije sodobni
strežnik, modelu predstavi sheme orodij, pred izvedbo izbranega orodja MCP zahteva potrditev
in ponudniku vrne rezultat orodja za končni odgovor.
Neznana imena orodij in nepravilno oblikovani argumenti JSON povzročijo izrecno napako.

## Odpravljanje težav

Če manjka zahtevana `OPENAI_` spremenljivka, preverite, ali je `.env` v tem
imeniku in vsebuje končno točko, ključ API in ime uvedenega modela. Če
ponudnik zavrne zahtevo, preverite te vrednosti in
razpoložljivost uvedbe, ne da bi delili svoj ključ.

## Kaj se boste naučili in preverili

Model izbere orodje, odjemalec MCP pa ga izvede. Shema orodja opisuje
njegove vhodne parametre. Če ohranite izvirni klic orodja pomočnika in njegov
`tool_call_id` (identifikator, ki povezuje rezultat s klicem) v pogovoru s ponudnikom, lahko model uporabi rezultat, namesto da bi ugibal.
tako lahko model uporabi rezultat, namesto da bi ugibal.

Zaženite [skupne teste Python](../../../tests/python/README.md) iz
korenske mape repozitorija. Nedelujoči nadomestni ponudnik pošlje zahteve `add(2, 20)` prek
resničnega odjemalca SDK in preveri, ali se `22` vrne ponudniku.
Izvajanje v oblaku v živo zahteva poverilnice ponudnika in uveden model.

Vzorec izvorne kode: [uradni odjemalec SDK](https://py.sdk.modelcontextprotocol.io/client/).

## Preverite svoje razumevanje

Kdo izvede orodje, ki ga izbere model? Odjemalec MCP pokliče strežnik MCP,
nato pa modelu vrne rezultat.

## Povzetek

Odjemalec izvede orodje, ki ga izbere model, in mu vrne njegov rezultat.

## Kaj sledi

Nadaljujte z [uporabo strežnika v VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->