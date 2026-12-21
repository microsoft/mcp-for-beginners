# Neposredno klicanje modela

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Uporabite Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, in
`azure-identity` **1.27.1**, določenih v [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Stopnja 5 · Napredno · Predvidoma 60–120 minut**, brez časa za nastavitev, prenose
in pripravo okolja v oblaku. Dokončajte [modul 09](../../09-CaseStudy/README.md)
in pripravite [lokalno testno okolje](../README.md#run-and-validate).
Ponudnik modela zagotavlja storitev, ki ustvarja odgovore modela.
Responses API je vmesnik ponudnika, ki ga tukaj uporabljamo za zahteve za generiranje.

## Cilji učenja

- Izberite parametre generiranja za pridobivanje podatkov, razlage in zbiranje idej.
- Omejite velikost vhoda, velikost izhoda, zakasnitev in stroške.
- Namesto zastarelega MCP Samplinga se neposredno povežite s ponudnikom.
- Ločite cilje ponovljivosti od zagotovil, ki jih storitev modela ne more dati.
- Človeško odobritev in poverilnice ponudnika hranite zunaj nezaupanja vrednega vhoda modela.

## Arhitektura

Strežnik za [generiranje](../../../../05-AdvancedTopics/samples/generation_server.py) ponuja `generate`
orodje prek uradnega MCP SDK. Pokliče konfigurirano uvedbo modela Microsoft Foundry
prek Responses API, združljivega z OpenAI. MCP prenaša zahtevo za orodje in
rezultat; ne izbira in ne izvaja modela.

| Naloga | Raven sklepanja | Največje število izhodnih žetonov |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

To so prednastavitve aplikacije, ne polja MCP ali univerzalno podprti parametri
modela. Ta primer uporablja raven sklepanja GPT-5 prek Responses API;
izberite uvedbo, ki podpira oboje. Višja raven lahko poveča zakasnitev in
porabo žetonov za sklepanje. Omejitev `max_output_tokens` vključuje sklepanje in
vidni izhod, zato je lahko odgovor nepopoln, če je proračun premajhen.
Nepodprti parametri se morajo vidno zavrniti; ne poskušajte tiho znova z drugim
modelom in ne odstranite omejitev.

Raven sklepanja določa, koliko model sklepa; ne gre za nastavitev naključnosti in
ne **zagotavlja determinističnega izhoda**. Spremembe različice ponudnika,
infrastrukture in nedeterministične operacije lahko spremenijo odgovore.
Če je podprto, določite različico uvedbe, zabeležite vhodne podatke za vrednotenje in identifikatorje ponudnika
ter primerjajte meritve kakovosti, namesto da obljubljate ponovitev
identičnih bajtov.

## Zaženite z uvedbo svojega modela

Klic konfiguriranega modela lahko povzroči stroške; uporabite pooblaščeno uvedbo
in upoštevajte proračun.

V `05-AdvancedTopics`, namestite določene odvisnosti, prijavite se z
`az login`, nato nastavite končno točko in **dejansko ime svoje uvedbe**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

Končna točka mora uporabljati HTTPS in se končati z `/openai/v1/`. `DefaultAzureCredential`
pridobi žeton za storitev Foundry; v argument orodja se ne vstavi ključ API ali žeton za dostop uporabnika.
Dodelite samo zahtevano vlogo za klicanje modela.
Ta proces stdio zaženite iz gostitelja MCP ali pa nastavite gostitelja, da ga zažene.
Ne pošiljajte prostih pozivov, ki vsebujejo poverilnice ali osebne podatke.

Strežnik preveri dolžino vhoda in enumeracijo nalog, posreduje izrecno
uvedbo in omejeno prednastavitev ter zavrne nepopolne ali prazne odgovore
ponudnika. Napake ponudnika se prikažejo kot napake orodja MCP, ne pa kot izmišljen
odgovor. Pred dodajanjem samodejnih ponovnih poskusov za
plačljivo operacijo preverite pravilnik o napakah in ponovnih poskusih.

## Testiranje brez dostopa do oblaka

```powershell
python -m pytest tests\test_providers.py -q
```

Testi vstavijo ponarejenega ponudnika in preverijo dejanske parametre zahteve SDK-ja,
obravnavo nepopolnih odgovorov in posredovanje napak. Ne preizkušajo dejanskega
generiranja v Foundryju, za katero sta potrebna konfigurirana uvedba in poverilnice.
Testi s ponarejenimi podatki ne potrjujejo regionalne razpoložljivosti, podpore modela ali
dejanske avtorizacije.

## Človeški nadzor

Nastavitve generiranja ne pomenijo privolitve, klic modela pa ni brezplačen. Ločite
naslednje tri vidike:

| Vidik | Kje je obravnavan |
| --- | --- |
| **Stroški**: omejite število žetonov, zakasnitev, sočasnost in porabo pri ponudniku | [Skaliranje: omejitve stroškov ponudnika](../mcp-scaling/README.md) in zgornje prednastavitve |
| **Privolitev**: zahtevajte odobritev, preden orodje pošlje sporočila, porabi denar ali spremeni podatke | [Varnostna praksa: ocenite zahtevo orodja](../../02-Security/README.md#practice-assess-a-tool-request) |
| **Manjkajoči vhodni podatek**: strežnik od uporabnika potrebuje neobčutljivo vrednost | [zahteve z več izmenjavami 3.18](../../03-GettingStarted/18-multi-round-trip/README.md) |

3.18 uporabite samo za pridobivanje manjkajočih vhodnih podatkov. Strežnik vrne
`resultType: "input_required"` zahtevo za pridobivanje podatkov, odjemalec pa
ponovi prvotni klic z uporabnikovim odgovorom. Ta odgovor je vhodni podatek, ne
odobritev porabe denarja, in ne gre za MCP Sampling: ta lekcija neposredno kliče
ponudnika modela.
Za operativne dnevnike uporabite stderr ali OpenTelemetry; če vzdržujete beleženje
protokola, upoštevajte raven beleženja, ki jo klicatelj določi za posamezno zahtevo
`io.modelcontextprotocol/logLevel` in brez nje ne ustvarite nobenega dnevnika protokola.

## Vaja

Dodajte preizkušeno prednastavitev za povzemanje z manjšim proračunom izhodnih žetonov. Ocenite
jo na istih vhodnih podatkih kot `explain`, izmerite zakasnitev in kakovost odgovorov ter
zabeležite različico uvedbe. Pojasnite, zakaj sprememba ravni sklepanja ne zagotavlja
pravilnosti ali determinističnosti.

## Opomba o zastareli funkcionalnosti

MCP Sampling je zastarel v različici `2026-07-28`; nove implementacije naj neposredno kličejo
API-je ponudnikov. Med vzdrževanjem združljivosti naj zahteve za sampling
uporabljajo MRTR namesto nenaročenih `sampling/createMessage` klicev. Primeru ne dodajajte
zmožnosti samplinga.

## Preverjanje in povzetek

Ali nastavitev ravni sklepanja na `none` zagotavlja enak odgovor vsakič?
Ne. Uvedba in ponudnik lahko še vedno ustvarita različne odgovore. MCP prenaša
zahtevo za orodje; konfigurirani ponudnik izvaja generiranje in mora uveljavljati
lastne omejitve dostopa in stroškov.

## Viri

- [Zastarele funkcije](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Končna točka Foundry, združljiva z OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## Kaj sledi

**Prejšnje:** [usmerjanje](../mcp-routing/README.md) ·
**Naslednje:** [skaliranje](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->