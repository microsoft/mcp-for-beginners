# Zaženite ponazoritvene scenarije

Ta lokalna aplikacija preizkuša pridobivanje referenc za podporo strankam,
pridobivanje zdravstvenih učnih primerov in finančne aritmetike prek
uradnega SDK-ja MCP za Python. Vsi primeri so izmišljeni. Aplikacija ne pokliče modela,
ne pošlje zahtevka, ne dostopa do elektronskega zdravstvenega kartona (EHR), ne sprejme finančne
odločitve in ne uporablja zunanje storitve.

Ta lekcija se nanaša na [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ta lokalna vaja je namenjena [Lekcije iz zgodnje uporabe](../../README.md).
Za zagon in pregled namenite 10–15 minut, brez namestitve Pythona in
prenosa odvisnosti.

Nadrejena lekcija pojasnjuje stdio, JSON-RPC, sheme in druge izraze MCP.
V Pythonu dekorator registrira funkcijo pri strežniku, model Pydantic pa opisuje in
preverja strukturirane podatke.

## Cilji učenja

- Zaženite odjemalca in prepoznajte rezultate njegovih treh sintetičnih orodij.
- Pojasnite, zakaj pridobljeni poziv sam po sebi ne zagotavlja človeškega pregleda.

## Zahteve

- Python 3.10 ali novejši; osnovni primer uporablja CPython `3.13.17`.
- `mcp==2.3.0`, zaklenjen v `requirements.txt`.
- `pytest==9.2.0` za teste, zaklenjen v `requirements-test.txt`.

Različici SDK-ja in protokola sta ločeni.

## Namestitev in zagon

V korenskem imeniku repozitorija odprite terminal, nato pa se pomaknite v imenik vzorca:

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

V PowerShellu v sistemu Windows:

```powershell
python -m venv .venv
$env:PYTHONUNBUFFERED = "1"
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

V sistemu macOS ali Linux se pomaknite v `07-LessonsfromEarlyAdoption/samples/python`,
uporabite `python3` za ustvarjanje okolja, zaženite `export PYTHONUNBUFFERED=1`, nato pa
zamenjajte `.\.venv\Scripts\python.exe` z `./.venv/bin/python`.
Poverilnice niso potrebne. Odjemalec zažene in zapre podproces stdio; ne pusti
delujoče omrežne storitve, ki bi poslušala.

Ob uspešnem zagonu odjemalec izpiše JSON, ki med
drugimi polji vsebuje naslednje vrednosti:

| Polje | Pričakovana vrednost |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

Ukaz za teste bi se moral končati z več kot nič uspešno opravljenimi testi in brez
napak. Odjemalec v enem zagonu pokliče tri orodja, prebere vir in pridobi
poziv za pregled; ne pokliče modela.

Zaženite `server.py` neposredno samo pri priklopu odjemalca MCP prek stdio. Čaka na
JSON-RPC na stdin; ne gre za interaktivno terminalsko aplikacijo. Nikoli ne izpisujte
diagnostičnih sporočil na stdout, saj ta tok prenaša protokolarna sporočila.

## Odpravljanje težav

- **Python ni najden:** Namestite Python in znova odprite terminal; uporabite
  `python --version` (ali `python3 --version` v sistemu macOS/Linuxu) da to preverite.
- **Odvisnosti ni mogoče namestiti:** Preverite omrežno povezavo in razpoložljivost paketa,
  nato znova zaženite ukaz za namestitev v imeniku vzorca. Datoteki z zahtevami
  zaklepata neposredne odvisnosti, ne pa vseh prehodnih paketov.
- **Modula ni mogoče najti:** Ukaza za namestitev in odjemalca zaženite z
  Pythonom iz navideznega okolja, ne pa s sistemskim tolmačem.
- **Zdi se, da strežnik čaka:** Neposredno zagnani strežnik `server.py` zaustavite z
  Ctrl+C in namesto tega zaženite `client.py` . Strežnik pričakuje protokolarna sporočila na
  stdin, ne pa vnesenih ukazov.
- **`server/discover` poteče časovna omejitev:** Preverite, ali je `PYTHONUNBUFFERED=1` nastavljen v
  terminalu, nato znova poskusite z odjemalcem. Ni znano, ali to pomaga: SDK te spremenljivke
  ne posreduje strežniškemu podprocesu, časovne omejitve pa so se pojavile tudi,
  ko je bila nastavljena. Če se težava ponavlja, zabeležite celotno napako, različico Pythona
  in različice nameščenih paketov. Nezaklenjene prehodne odvisnosti se lahko razlikujejo
  med namestitvami.
- **Test ne uspe ali se izhod razlikuje:** Preverite različico Pythona in nameščenega SDK-ja
  ter preberite sporočeno napako.

## Pregled izvedbe

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) registrira orodja, vir in poziv z uporabo
`MCPServer` dekoratorjev. Modeli Pydantic ustvarijo strukturirane izhodne sheme orodij.
Vrste Pythona `Literal` omejujejo vhode za podporo in zdravstvo na določene
vrednosti; sheme decimalnih nizov omejujejo finančne vhode. Strežnik vrne
izrecne napake orodja za neveljavne vhode. Opombe orodij opisujejo vedenje,
vendar ne podeljujejo ali uveljavljajo dovoljenj.

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) uporablja lastni `sys.executable` za
podproces. Samo pripeti način odjemalca v tem SDK-ju zagotavlja sintetično odkrivanje,
zato izrecno pošlje `server/discover`, preveri vrnjene različice
in uporabi dejanski rezultat. Predpomnjeno odkrivanje se ne sprejema kot dokaz.

[tests/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) zajema obe temi podpore,
zdravstveni primer, vse oglaševane gradnike, natančne meje izgub in zaokroževanja,
neveljavne argumente, manjkajoči vir `-32602`, dokumentiranega
odjemalca, neobdelane metapodatke sodobnega rezultata in nepodprto različico `-32022`.

## Izvor in omejitve

Registracija sledi uradnim izvornim primerom na
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [Primer orodja in vira](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [Primer poziva](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [Izvedba odjemalca](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [Izvedba odkrivanja in uporabe](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

Domenski primeri in aritmetika so izvirni učni primeri, niso kopirani iz
izvedb strank ali kliničnih/in finančnih modelov. Preizkušen je bil samo lokalni stdio.
Preizkušeni niso bili HTTP, preverjanje pristnosti, uvajanje, usmerjanje modelov, skladnost, zunanji
strežniki in izvajanje zunaj sistema Windows. Zastarela združljivost SDK-ja
ni onemogočena ali zajeta s temi testi.

## Povzetek in naslednji koraki

Vrnite se k [trem scenarijem](../../README.md#three-illustrative-scenarios)
in primerjajte njihove opise z izhodom. Vzorec pridobi sintetične
podatke in poziv za pregled; ne zagotavlja odobritve in ne pokliče modela. Nato
poskusite rešiti preverjanje znanja v nadrejeni lekciji.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->