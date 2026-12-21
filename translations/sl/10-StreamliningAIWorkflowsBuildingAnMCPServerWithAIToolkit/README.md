# Ustvarjanje potekov dela MCP z Microsoft Foundry Toolkit

Lekcija iz prejšnjega učnega sklopa: [Modul 07: Spoznanja iz zgodnje uporabe](../07-LessonsfromEarlyAdoption/README.md).
Uporabite koncepte MCP pri agentu brskalnika, vremenskem strežniku in
odobrenem poteku dela z Gitom in/urejevalnikom.
Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

To je **nadaljevalna** razširitev začetne učne poti. Najprej dokončajte
prejšnje lekcije o odjemalcih MCP, strežnikih in orodjih. Vsaka vaja traja
**45–90 minut**, brez časa za namestitev programske opreme, prenose in morebitno
zagotavljanje oblačnih virov. Vaje se nadgrajujejo druga na drugo; stran Inspector je
izbirni referenčni vir za vaje 2–4.

Agent **agent** je aplikacija, ki uporablja model in orodja za izvedbo
opravila. Gostitelj **gostitelj** zažene agenta, odjemalec MCP **odjemalec** ga poveže z
**strežnikom**, strežnik pa ponuja zmogljivosti, kot so orodja. Orodje izvede
operacijo; vir zagotavlja podatke; poziv pa ponuja sporočilo za večkratno uporabo
predlogo. Namestitev **namestitev** je poimenovani primerek modela pri vašem ponudniku.
V vaji z brskalnikom je na primer agent Python gostitelj, `mcp.Client` pa je
odjemalec, adapter brskalnika pa strežnik.
**stdio** povezuje lokalni odjemalec in strežnik prek standardnega vhoda in izhoda.
Streamable HTTP namesto tega uporablja zahteve HTTP; `127.0.0.1` je naslov povratne zanke trenutnega
računalnika, ne pa naslov v javnem omrežju.

## Učna pot

| Vaja | Kaj se boste naučili | Izvedljiv vzorec |
| --- | --- | --- |
| [1: Raziskovanje modelov in agentov](lab1/README.md) | Primerjava namestitev, oblikovanje pozivov ter prepoznavanje meje med gostiteljem,/odjemalcem/in strežnikom | V tej vaji, ki uporablja samo uporabniški vmesnik, ni strežnika MCP |
| [2: Povezovanje agenta brskalnika](lab2/README.md) | Odkrivanje orodij, avtomatizacija Chromiuma in prevajanje klicev orodij za ponudnika modela | [Adapter brskalnika in agent](lab2/code/README.md) |
| [3: Izdelava vremenskega strežnika](lab3/README.md) | Objavljanje tipiziranih orodij, virov in pozivov; odpravljanje napak pri stdio in HTTP | [Vremenski vzorec](lab3/code/weather_mcp/README.md) |
| [4: Avtomatizacija razvojnega poteka dela](lab4/README.md) | Odobritev kloniranja iz GitHuba in zagona urejevalnika; preizkušanje brez zunanjih zapisov | [Vzorec za Git/in urejevalnik](lab4/code/github_mcp_server/README.md) |

Izvirni [videoposnetek delavnice](https://youtu.be/r34Csn3rkeQ) in posnetki zaslona
so nastali pred to selitvijo. Namesto poustvarjanja starih datotek predlog Toolkit
uporabite kodo in ukaze v repozitoriju.

## Različice in predpogoji

Ponovljiva osnovna postavitev uporablja CPython **3.13.17**, MCP Python SDK **2.3.0**,
OpenAI Python SDK **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, in izbirni Inspector **2.18.0** z Node.js **26.14.0 LTS**.
Različice ponudnika modela in knjižnice brskalnika so preizkušene in na voljo,
ne trdimo pa, da gre za najnovejše objavljene pakete.

Najprej namestite Python in Git. Za vizualne vaje namestite VS Code,
razširitvi Python in Python Debugger ter
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
GitHub Copilot ni obvezen. Za privzete poteke dela brskalnika
in/vremenske storitve ali samodejne preizkuse Azurejev vir ali poverilnice niso potrebni.

**Microsoft Foundry** je trenutno ime izdelka. Oznake v uporabniškem vmesniku orodja Toolkit in
razpoložljivost ponudnikov sta odvisni od različice razširitve in računa. Ime
namestitve modela je vezano na vaš vir; ne uporabite imena modela s
starega posnetka zaslona. Izbirni agent uporablja
[Azure OpenAI v v1 API-ju Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
na naslovu `/openai/v1/`, ne pa opuščenega končne točke GitHub Models ali zastarelega predoglednega API-ja.

## Namestitev in preizkus celotnega modula

Te ukaze PowerShell zaženite v tem imeniku. Kratka pot do navideznega okolja
prepreči prekoračitev zastarele omejitve dolžine poti v sistemu Windows v `pywin32` odvisnosti.
Uporabite novo okolje, ne pa tolmača iz drugega projekta.

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

Pričakujte, da bo število preizkusov različno od nič in da ne bo napak. Privzeti zagon agenta zažene
Chromium, odpre priloženo stran in izpiše `resultType: "complete"` z vrednostjo
`structuredContent.title` enako `MCP browser lesson`. Modela ne pokliče.
V sistemih macOS/in Linux uporabite `python3`, kratko pot, kot je `/tmp/mcp10-env`, in tisto
okolje `bin/python`; sistemske predpogoje za Playwright v Linuxu bo morda treba namestiti
`python -m playwright install --with-deps chromium`.

Datoteke zaklepa v repozitoriju beležijo natančne različice odvisnosti in zgoščene vrednosti. Namesto pip lahko
namestite uv **0.13.10** ter zaženete:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

To so lekcije, ki se izvajajo iz izvorne kode, ne nameščene distribucije Pythona. Če
gostitelj paketa ni na voljo, uporabite odobreno zrcalo ali odpravite težavo TLS;
ne onemogočite preverjanja potrdil. Oglejte si
[navodila za namestitev Inspectorja](inspector/README.md) za izbirno pot gradnje iz izvorne kode.

### Spreminjanje odvisnosti

Poskrbite, da bodo `pyproject.toml`, `uv.lock`, in `requirements.lock` medsebojno usklajeni. Po
namerni spremembi odvisnosti uporabite dokumentirano različico uv in iz tega imenika znova ustvarite
obe datoteki zaklepa:

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

Po potrebi posodobite zgornjo osnovno različico. Potek preverjanja vzorcev
preveri, ali se manifest ujema z `uv.lock` in ali se zgoščene vrednosti v
requirements ujemajo z zamrznjenim izvozom. Nato preizkusi obe dokumentirani namestitveni
poti v ločenih čistih okoljih, vključno s preizkusi lokalnega odjemalca HTTP in/strežnika
ter privzetim potekom lokalne strani agenta brskalnika. Ti pregledi ne
preverjajo izbirnega dostopa do modela v živo, prijave v Azure ali zunanjega zapisovanja v GitHub.

## Razumevanje povezave

V teh primerih odkrivanje omogoča odjemalcu, da spozna identiteto strežnika,
podprte različice in zmogljivosti. Odjemalec uporabi
`Client(..., mode="2026-07-28")` in nato
`client.session.send_discover("2026-07-28")`, preveri tipizirani odgovor
ter ga uporabi. S tem se obide sintetični predpomnilnik odkrivanja, ki ga napolni
način z izrecno določeno različico. Preveri oglaševano različico in nikoli ne
uporabi `initialize`. Različica SDK 2.3.0 obravnava različico za posamezno zahtevo, zmožnosti odjemalca
in metapodatke identitete, glave HTTP, `Mcp-Method`/`Mcp-Name` identiteto strežnika, namige za
predpomnjenje ter `resultType`. Vsaka zahteva HTTP je samostojna;
primeri ne uporabljajo `Mcp-Session-Id`, nadaljevalnega SSE ali implicitnega stanja povezave.

Preizkusi preverjajo poti SDK za orodja, vire in pozive. Uporabljajo
sintetične vremenske podatke, začasni lokalni repozitorij Git, prestrežen klic
urejevalnika in simulirane odzive ponudnika. Ne ustvarjajo repozitorijev GitHub,
ne odpirajo urejevalnika, ne uvajajo v Azure in ne povzročajo stroškov za modele.

## Varno povezovanje in uvajanje

Za namizna orodja dajte prednost stdio. HTTP se veže samo na `127.0.0.1`; njegov seznam dovoljenih gostiteljev in izvorov/je omogočen.
Agent, gostovan v oblaku, ne more dostopati do lokalnega naslova povratne zanke.
Vaje HTTP nimajo preverjanja pristnosti in niso produkcijske
storitve. Ne izpostavljajte jih prek javnih tunelov in ne spreminjajte naslova za vezavo
v `0.0.0.0` kot bližnjice.

Za produkcijsko okolje uvedite TLS, avtorizacijo MCP z žetoni, vezanimi na občinstvo,
dovoljenja za orodja za posamezne uporabnike, izrecen seznam dovoljenih izvorov, kvote, časovne omejitve
in izolirane delavce. Poverilnic ponudnika ne posredujte strežnikom MCP in ne
sprejemajte besedila strani strežnika/kot pooblastila za izvajanje sprememb. Pred uvedbo preglejte
[najboljše varnostne prakse MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
.

## Odpravljanje težav

- Če `python --version` ni različica 3.13.17, namestite to različico in znova ustvarite
  okolje, preden namestite datoteko zaklepa.
- Če Chromium ni nameščen, znova zaženite ukaz `playwright install chromium` ukaz
  z istim `$python` tolmačem, s katerim zaganjate agenta.
- Če se vrata 3001 že uporabljajo, ustavite drug strežnik, preden zaženete
  naslednjega, ali nastavite `PORT` in posodobite URL odjemalca.
- Če `server/discover` poteče časovna omejitev, preverite različico Pythona, okolje in
  napake strežnika. Zagon ni uspešen, dokler se odkrivanje ne konča.
- Preizkus z uporabo pripomočka ne dokazuje, da delujejo ponudnik v živo, kloniranje iz GitHuba
  ali namizni gostitelj. Izbirne korake v živo za vsako vajo izvedite posebej.

## Naslednji koraki

Začnite z [vajo 1](lab1/README.md). Po 4. vaji nadaljujte z
[Modul 11: Praktične vaje za strežnik MCP](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->