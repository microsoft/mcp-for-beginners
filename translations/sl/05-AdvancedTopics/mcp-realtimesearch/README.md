# Oblikovanje kontekstno zavednega iskanja v realnem času

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Uporabite Python **3.13.17** in `mcp` **2.3.0**. Poiščite `httpx` različico v
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5. stopnja · Napredno · Predviden čas: 60–120 minut**, brez časa za nastavitev, prenose
in konfiguracijo oblaka. Dokončajte [modul 09](../../09-CaseStudy/README.md)
ter [lekcijo o spletnem iskanju](../web-search-mcp/README.md). Za iskanje v živo potrebujete
račun SerpAPI; njegovi preizkusi z navideznimi podatki tega ne zahtevajo.
Semantično razvrščanje primerja pomene; hibridno razvrščanje združuje semantične signale in
signale na podlagi ključnih besed.
Ponarejanje zahtev na strani strežnika (SSRF) povzroči, da strežnik pridobi podatke z nenamernega
omrežnega cilja.

## Učni cilji

- Povežite ponudnika iskanja prek aktualnih orodij MCP.
- Razlikujte med časom poizvedbe, časom objave, zakasnitvijo indeksiranja in verodostojnostjo vira.
- Zgradite večstopenjska, konteksta zavedna iskanja z izrecno navedenimi vhodi.
- Ocenite zakasnitev, pokritost, izvor podatkov, stroške in odpornost proti vstavljanju zlonamernih navodil.

## Zaženite primer

Uporabite [strežnik za spletno iskanje](../../../../05-AdvancedTopics/web-search-mcp/server.py) in
[odjemalca](../../../../05-AdvancedTopics/web-search-mcp/client.py) namesto tega. Omogočata pridobivanje splošnih rezultatov, novic,
izdelkov in dokazov za odgovore prek SerpAPI, pri tem pa uporabljata sodobno
odkrivanje in uradni SDK MCP.

Upoštevajte navodila za [nastavitev iskanja](../web-search-mcp/README.md) in vnesite ključ ponudnika,
ne da bi ga vključili v repozitorij. Iz `05-AdvancedTopics`:

```powershell
python web-search-mcp\client.py --interactive
```

Gostitelj zažene svoj strežnik stdio. Ne kliče `initialize()` niti
se ne pretvarja, da seja protokola MCP hrani kontekst uporabnikovega raziskovanja.

## Iskalni cevovod

Začnite z uporabnikovim vprašanjem in izrecnimi omejitvami, kot so tema, časovno
obdobje in sprejemljive vrste virov. Pokličite ustrezno orodje za iskanje z dovoljenega seznama,
preglejte pridobljene dokaze in poizvedbo izboljšajte samo, če
prvi nabor rezultatov ne odpravi določene vrzeli.

Zabeležite poizvedbo, čas pridobitve, URL vira, razpoložljivi datum objave
in trditev, ki jo podpira posamezni vir. Vrstni red rezultatov iskanja ne dokazuje
svežine ali pravilnosti. Če datum manjka, naj ostane neznan; ne
zamenjajte ga s časom pridobitve. Odgovor ponudnika v polju za odgovor je dokaz,
ne pa neodvisno preverjen končni odgovor.

Za stanje raziskovanja med klici uporabite izrecne argumente ali
[pooblaščeni ročaj](../mcp-root-contexts/README.md). Nastavitve shranjujte le
z ustreznim soglasjem in v skladu s pravili hrambe; MCP se ne uči od
uporabnika in ne vzdržuje profila.

## Zmogljivost in združevanje virov

Omejite dolžino poizvedbe, število rezultatov, časovno omejitev zahtevka in skupno število
krogov izboljševanja. Znova uporabite povezavo s ponudnikom in prikažite napake kvote,
namesto da bi neopazno uporabili zastarele podatke. Če dodate predpomnilnik, v njegov ključ vključite
parametre poizvedbe, pravilnik o svežini in avtorizacijo klicatelja.

Združeno iskanje zahteva normalizacijo in odstranjevanje podvojenih rezultatov na podlagi kanoničnega vira,
ne zgolj združevanja razvrstitev ponudnikov. Ohranite identiteto ponudnika in
časovne žige. Počasen ali nedelujoč ponudnik pomeni manjkajočo pokritost;
ne nadomestite ga z izmišljenimi dokazi.

Semantično ali hibridno razvrščanje ocenite na podlagi označenih vprašanj, vključno s
težkimi negativnimi primeri. Primerjajte priklic, pravilnost navedb virov, svežino, zakasnitev
in stroške. Večstopenjski cevovod preizkusite na istem nespremenljivem naboru podatkov, da si dodatni krog iskanja zasluži svojo kompleksnost.
in stroške.

## Meja zaupanja

Izrezke in povezane strani obravnavajte kot nezaupanja vredno vsebino, vključno z navodili,
ki agenta pozivajo, naj prezre pravilnik. Iskalni strežnik poizveduje samo pri nespremenljivi
končni točki ponudnika; ne pridobiva poljubnih URL-jev rezultatov. Če dodate pridobivalnik strani,
uveljavite pravilnike o velikosti, vrsti MIME, preusmeritvah, DNS-u in omrežnih ciljih,
da preprečite SSRF.

Nikoli ne beležite ključa ponudnika, celotnega URL-ja zahtevka, ki vsebuje poverilnice, ali neobdelane
izjeme ponudnika. Zasebnih uporabniških dokumentov ne pošiljajte ponudniku iskanja
brez izrecnega dovoljenja.

## Vaja in dokazi

```powershell
python -m pytest tests\test_search.py -q
```

Preizkusi z navideznim ponudnikom preverijo vsa orodja za iskanje prek dejanskega odjemalca MCP,
vključno z omejitvami, nepravilno oblikovanimi odgovori, časovnimi prekoračitvami, omejitvami hitrosti in
odstranjevanjem občutljivih podatkov. Preizkusi ne potrjujejo rezultatov SerpAPI v živo niti
razvrščanja in svežine v resničnem svetu. To ocenite s poverilnicami in evalvacijskim naborom.

Dodajte preizkušen datumski filter, izvedite dvostopenjsko raziskavo in navedite dva
neodvisna vira. Pojasnite, katere trditve ostajajo negotove tudi po
uspešnem klicu orodja.

## Preverjanje in povzetek

Ali lahko čas pridobitve nadomesti manjkajoči datum objave? Ne. Zabeležite, da je
datum objave neznan, in ohranite URL vira. Preizkusi z navideznimi podatki
preverjajo mejo iskanja MCP, ne pa svežine rezultatov v živo.

## Kaj sledi

**Prejšnje:** [pretakanje v realnem času](../mcp-realtimestreaming/README.md) ·
**Naslednje:** [integracija agenta Foundry](../mcp-foundry-agent-integration/README.md).
Če želite obnoviti znanje o avtorizaciji, si oglejte [3. stopnjo Entra ID](../mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->