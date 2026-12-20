# Preverjanje vzorcev za Python iz modula 03

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Uporabite CPython **3.13.17** in MCP Python SDK **2.3.0**.

## Kaj se boste naučili

To neobvezno referenco za uporabnike s srednjim predznanjem uporabite skupaj z lekcijo
[Testiranje in odpravljanje napak](../../08-testing/README.md).
Vključeno je v 45–90-minutno oceno trajanja te lekcije, brez časa za nastavitev.
Zagnali boste preverjanja vzorcev za Python in razlikovali dejanski promet MCP od
simuliranih odzivov ponudnika.

## Predpogoji

Opravite lekcijo [Prvi strežnik za Python](../../01-first-server/solution/python/README.md)
in preberite [Modul 02](../../../02-Security/README.md) pred primeri za avtorizacijo
Če želite osvežiti znanje o odjemalcih, orodjih in prenosih, glejte
[Osnovni koncepti](../../../01-CoreConcepts/README.md). Začnite v korenu
repozitorija, pri čemer naj bo aktivno navidezno okolje iz lekcije o prvem strežniku. Zaženite
`python --version` da preverite tolmač.

## Kako delujejo preverjanja

Priprava *testna priprava* pripravi preizkus in nato počisti za seboj. Te priprave zaženejo
strežnike na lokalnem računalniku in ustvarijo začasne ključe za podpisovanje. Ponudnik
modela je simuliran, zahteve do strežnikov MCP pa so resnične. Ne potrebujete
računa v oblaku ali žetona za dostop.

## Zagon zbirke testov

### 1. korak: Namestite testne pakete

V aktivnem okolju zaženite:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### 2. korak: Zaženite obe skupini testov

pytest posredujte obe mapi, da preverite vzorce in kalkulator:

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Uspešen zagon se konča s prikazom `passed` števila v pytestu in brez napak. Če
pytest ne more uvoziti paketa, uporabite `python -m pip --version` za preverjanje
okolja, preden ponovite 1. korak. Če test ne uspe, ponovite 2. korak z možnostjo
`-x` da se izvajanje ustavi ob prvi napaki in prikaže njeno ime.

## Pokritost po korenskih mapah vzorcev

Vse spodnje poti so relativne glede na `03-GettingStarted`. Za terminologijo žetonov
(JWT in javnih ključih, ki se uporabljajo za njegovo preverjanje), glejte
[Preprosta avtentikacija](../../11-simple-auth/README.md).
MRTR pomeni [zahtevo z več izmenjavami][mrtr]:
strežnik lahko od odjemalca zahteva dodatne podatke.

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| Korenska mapa vzorca | Pokritost |
| --- | --- |
| `01-first-server/solution/python` | Odkrivanje, obe orodji in predloga |
| `02-client/solution/python` | Odjemalec, zagnan zunaj svoje mape; neobvezno iskanje kode prek stdio |
| `03-llm-client/solution/python` | Rezultat orodja, vrnjen simuliranemu modelu |
| `05-stdio-server/solution/python` | Štiri orodja in neveljavni argumenti |
| `06-http-streaming/solution/python` | Napredek, usmerjanje in glave HTTP |
| `10-advanced/code/python` | Definicije orodij, preverjanje veljavnosti in odjemalec |
| `11-simple-auth/code/basic/python` | Preverjanje žetonov in `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | Podpisovanje žetonov; brez strežnika MCP |
| `11-simple-auth/solution/python` | Preverjanje žetonov in `Admin.Write` |
| `16-foundry-toolbox/python` | Glava Bearer, seznam orodij in metapodatki o odobritvi v primerjavi z lokalnim nadomestnim strežnikom; brez Azure |
| `samples/python` | Orodja kalkulatorja, deljenje z nič in odjemalec |

Nekateri primeri si delijo pomožne funkcije: oba primera avtentikacije uporabljata enaka
preverjanja žetonov.
V 2. koraku zaženite obe poti, da poleg kalkulatorja preizkusite tudi skupno
kodo. Zbirka testov tudi prevede izbrane delčke kode Python iz lekcij
ter brez povezave zažene primer testiranja in kalkulator Toolkit.

## Preverjanja protokola in varnosti

Pri odkrivanju strežnik pove, kaj podpira. Odjemalci pripnejo `mode="2026-07-28"`,
in pošljejo dejanski `server/discover` z
`client.session.send_discover("2026-07-28")`, ga preverijo `DiscoverResult`ter
sprejmejo. V tem SDK-ju `session.discover()` sam vrne sintetični
rezultat iz predpomnilnika, nameščen v načinu pripetega delovanja. Samodejni prehod na starejšo različico in
sintetični rezultat ne dokazujeta podpore sodobnim funkcijam.
Drugi testi neposredno pregledajo sporočila. Preverijo vrsto rezultata,
ali je mogoče rezultate znova uporabiti, ali so ponovljeni seznami orodij še naprej v
istem vrstnem redu in ali nepodprta različica vrne `-32022`.
Testi preverjajo orodja, vire in predloge virov. Ti
strežniki ne ponujajo pozivov.

Preverjanja HTTP zahtevajo zahteve POST z ujemajočimi se metapodatki za različico/metodo/in ime ter brez
starejše inicializacije, glav sej ali samostojnega toka GET.
Preizkusi avtorizacije razlikujejo med manjkajočimi ali neveljavnimi poverilnicami (401)
in poverilnicami brez dovoljenja za izvedbo operacije (403). Preverijo tudi
podpise, potek veljavnosti ter izdajatelja in predvidenega prejemnika žetona.
Preizkusi MRTR uporabljajo [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py), preizkusni
strežnik za elicitation namesto odstranjenih primerov Sampling. Preizkušajo
dejanske klice prek stdio in HTTP ter odobritev,/zavrnitev/preklic, nedovoljeno spreminjanje, potek veljavnosti,
spremenjene argumente, zavrnitev nadaljevanja med orodji in različnimi klicatelji
ter ponovitev enakih zahtev. Preizkus avtenticiranega subjekta še vedno uporablja resnični JWT
preverjevalnik iz rešitve za avtentikacijo.

## Omejitve

Zbirka testov ne preverja resničnega ponudnika modela, prijave ali uvajanja.
Testna priprava hrani zapise v pomnilniku; ob ponovnem zagonu se ti podatki izgubijo.
Zapečateno stanje ne prepreči, da bi ponovitev enake zahteve ustvarila nov
zapis. Spremembe v produkciji potrebujejo trajno idempotentnost, vezano na klicatelja, in
avtorizacijo za vsako operacijo. Ta testna priprava ni primer za uvajanje.

Nadaljnje branje: [uradno testiranje SDK-ja](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
in [avtorizacija](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Preverite svoje razumevanje

Če test odjemalca modela uspe, katero pot je preveril? Simulirani model
lahko zahteva orodje in prejme njegov rezultat prek resničnega odjemalca in
strežnika MCP. Test ni preveril vašega dejanskega računa pri ponudniku.

## Povzetek in naslednji korak

Z lokalnimi preverjanji lahko preizkusite orodja, prenose in avtorizacijo, ne da bi
podatke pošiljali ponudniku. Vrnite se k lekciji
[Testiranje in odpravljanje napak](../../08-testing/README.md) in zasnujte svoje preverjanje.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->