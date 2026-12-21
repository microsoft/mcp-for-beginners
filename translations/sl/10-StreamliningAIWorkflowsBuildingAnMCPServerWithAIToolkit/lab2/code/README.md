# Vzorec agenta brskalnika

Uporabite CPython **3.13.17**, SDK MCP **2.3.0**, Playwright **1.65.2**,
SDK OpenAI **3.59.0**, in po želji debugpy **1.8.22**.
Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Strežnik neposredno ovije Playwright, namesto da bi zagnal zunanji strežnik MCP z nezaklenjeno različico.
strežnik MCP.

To je izvedljiv spremljevalni primer za [Laboratorijsko vajo 2](../README.md). Zažene strežnik MCP
za priloženo stran in odjemalca, ki pokliče njegovo edino orodje samo za branje.
Pred zagonom spodnjih ukazov namestite Python 3.13.17.

## Namestitev in zagon

V tem imeniku v PowerShellu:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

Privzeta možnost brez poverilnic uporablja stdio. Strežnik izrecno odkrije,
izpiše protokol `2026-07-28`, vrne pa povzetek strani z naslovom
`MCP browser lesson` in tremi naslovi. Chromium odpre
`https://lesson.invalid/`, vendar Playwright to zahtevo izpolni iz
`lesson.html`; vse druge omrežne zahteve so prekinjene.

Za uv nastavite `UV_PROJECT_ENVIRONMENT` na kratko namensko pot
`$env:TEMP\mcp10-browser-uv` pred sinhronizacijo. Zaženite te ukaze:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

Glejte
[opombe o nastavitvi in platformah v modulu](../../README.md#install-and-test-the-complete-module).

## Uporaba Streamable HTTP

V enem terminalu se vrnite v imenik tega vzorca in nastavite `$python` na
tolmač za ustvarjeno okolje. Za pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Za uv nastavite projektno okolje na isto pot, kot ste jo uporabili za `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Zaženite strežnik:

```powershell
& $python .\browser_server.py http
```

V drugem terminalu se vrnite v imenik tega vzorca in nastavite `$python` na
tolmač za ustvarjeno okolje. Za pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Za uv nastavite projektno okolje na isto pot, kot ste jo uporabili za `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Nato zaženite odjemalca v katerem koli okolju:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` skupaj spremeni poslušalnik in seznam dovoljenih vrednosti Host/in Origin. Ustrezno posodobite tudi URL
odjemalca. Strežnik se veže samo na povratni naslov; tega
učnega strežnika brez preverjanja pristnosti ne izpostavljajte javnosti. Ko končate, ga ustavite s Ctrl+C.

## Izbirno: sklepanje z Microsoft Foundry

Uporabite obstoječo uvedbo, ki podpira orodja. Končna točka mora biti osnovni URL vira HTTPS,
ne URL projekta ali URL, ki se že konča z `/openai/v1/`.
Poverilnice nastavite v terminalu ali odobrenem upravitelju skrivnosti, nikoli v izvorni
kodi. Na primer:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

S tem omogočite plačljivo sklepanje. Odjemalec pokliče API
[za dokončanje klepeta v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
z imenom uvedbe, asinhronimi klici, brez samodejnih ponovnih poskusov sklepanja
in omejeno zanko orodij. Ne uporablja vzorčenja MCP ali opuščene končne točke
GitHub Models. Poročajte o napakah ponudnika, namesto da manjkajoče poverilnice
ali nedostopne uvedbe nadomestite s trdo kodiranim modelom.

## Pregled, razhroščevanje in preizkušanje

Uporabite [skupna navodila za Inspector](../../inspector/README.md) z
`browser_server.py stdio` ali končno točko HTTP. Pokličite `inspect_lesson_page`
z `{}`. Če Chromium manjka, orodje vrne napako: zaženite ukaz za namestitev brskalnika
in ne predpostavljajte, da je sistemski brskalnik združljiv.

Za prekinitvene točke v Pythonu v VS Code izberite to navidezno okolje in
zaženite skript prek Python Debugger ali zaženite:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

Razhroščevalnik povežite z vrati 5678, odjemalca pa povežite ločeno.
Vnaprej konfiguriran profil za razhroščevanje Toolkit ni priložen.

Za vse preizkuse ustvarite [okolje za preverjanje v korenu modula](../../README.md#install-and-test-the-complete-module),
nato pa iz imenika modula zaženite:

```powershell
& $python -m pytest -q tests
```

To zajema izvajanje v resničnem brskalniku, sodobno odkrivanje HTTP prek stdio/ter metapodatke protokola, tipizirana sporočila orodij ponudnika in neveljavne klice ponudnika. Dejavno
sklepanje Foundry in vizualni gostitelji zahtevajo ločeno interaktivno preverjanje.
Sklepanje Foundry v živo in vizualni gostitelji zahtevajo ločeno interaktivno preverjanje.

## Odpravljanje težav

- Če orodje brskalnika sporoči, da Chromium manjka, zaženite
  `& $python -m playwright install chromium` v istem okolju.
- Če povezava HTTP ne uspe, najprej zaženite strežnik, preverite URL in vrata
  ter ustavite vse druge strežnike, ki uporabljajo ta vrata.
- Če `server/discover` poteče časovna omejitev, preverite izbrano različico Pythona in
  okolje ter poiščite napake strežnika. Časovna omejitev pomeni, da odkrivanje ni bilo
  dokončano; tega ne obravnavajte kot uspešen zagon in tiho ne uporabljajte starejšega
  protokola. Če stdio še vedno ni na voljo, poskusite lokalne korake za
  [Streamable HTTP](#use-streamable-http) namesto tega.
- Če `--model` sporoči, da manjkajo spremenljivke okolja, nastavite tri
  `AZURE_OPENAI_...` zgoraj opisane vrednosti. Preverite dostop do uvedbe in
  podrobnosti o napakah ponudnika, namesto da bi poverilnice shranjevali v izvorne datoteke.

Vrnite se na [Laboratorijsko vajo 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->