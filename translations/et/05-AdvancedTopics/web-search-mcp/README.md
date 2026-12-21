# Veebiotsingu MCP-serveri loomine

See õppetund lähtub [MCP spetsifikatsioonist 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Kasuta Pythoni versiooni **3.13.17** ja `mcp` **2.3.0**. Leia `httpx`, `pydantic`,
ja `python-dotenv` versioonid mooduli [fikseeritud versioonidega nõuete failist](../../../../05-AdvancedTopics/requirements.txt).

**5. etapp · Edasijõudnutele · Hinnanguline kestus 60–120 minutit**, arvestamata seadistamist, allalaadimisi
ja pilveteenuste seadistamist. Läbi tuleb teha [moodul 09](../../09-CaseStudy/README.md).
Ka praktiliseks ülesandeks on vaja SerpAPI kontot ja võtit; kui sul neid pole, kasuta allpool toodud mock-teste.
Kui sul seda pole, kasuta allpool toodud teste.
MIME-tüüp määratleb sisu vormingu, mida tulevane tööriist lehe hankimisel kasutab.

## Õpieesmärgid

- Integreeri väline API nii, et selle mandaat ei oleks mudelile nähtav.
- Tee kättesaadavaks veebi-, uudiste-, toote- ja vastuse tõendusmaterjali tööriistad.
- Tagasta struktureeritud tulemused koos allika URL-ide ja võimalike ajatemplitega.
- Teata teenusepakkuja tõrgetest tööriista vigadena, sealhulgas päringupiirangutest.
- Käivita automatiseeritud ja interaktiivseid ametliku SDK-ga kliente.

## Arhitektuur

Klient [klient](../../../../05-AdvancedTopics/web-search-mcp/client.py) käivitab [serveri](../../../../05-AdvancedTopics/web-search-mcp/server.py) stdio kaudu.
`Client(..., mode="2026-07-28")` kasutab kaasaegset avastamist ja päringupõhiseid
metaandmeid, mitte lähtestamise käepigistust. `SearchProvider` haldab ühenduste kogumit ja
loeb SerpAPI andmeid ühest fikseeritud HTTPS-lõpp-punktist.

| Tööriist | Sisend | Tõendusmaterjal |
| --- | --- | --- |
| `general_search` | `query`, valikuline `num_results` | Orgaanilised tulemused |
| `news_search` | `query`, valikuline `num_results` | Uudised ja kuupäevad |
| `product_search` | `query`, valikuline `num_results` | Hinnad ja hinnangud |
| `qna` | `question` | Vastuse tõendusmaterjal või orgaanilised otsingukatkendid |

Tööriistad aktsepteerivad kuni 500 märgi pikkuseid päringuid ja 1–10 tulemust. Tühjad või ainult tühikutest koosnevad
päringud lükatakse tagasi. Edukas, kuid tühi otsing erineb teenusepakkuja tõrkest.
Tulemused ei ole tõendid: kontrolli väiteid mitmest allikast ja säilita viited, kui annad need
mudelile edasi.

## Seadistamine ja käivitamine

Loo virtuaalkeskkond kataloogis `05-AdvancedTopics`, paigalda sõltuvused:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

Hangi oma SerpAPI kontolt võti. Loo Gitis jälgimata
`05-AdvancedTopics/web-search-mcp/.env` fail selle kirjega, asendades
kohatäitja oma võtmega:

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

Server laadib selle faili käivitamisel. Ära lisa faili versioonihaldusse ega pane võtit
märkmikku või tööriista argumendiks. Reaalpäringud võivad kulutada teenusepakkuja
päringukvooti või tekitada kulusid.

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

Klient käivitab eraldi alamprotsessi; ära käivita teises terminalis teist serverit.
Teise MCP-hosti seadistamiseks kasuta oma keskkonna Pythoni käivitatavat faili ja
serveriskripti absoluutset teed `server.py` stdio-käsuna. Puuduvate mandaatide korral
katkestatakse käivitamine selgesõnalise veateatega. Serveri tehasefunktsiooni importimiseks testide jaoks
pole võtit vaja.

Automatiseeritud klient prindib valitud protokolli, tööriistade nimed ja iga otsingu
struktureeritud tulemuse. Interaktiivses režiimis sisesta loetletud tööriista
nimi ja seejärel päring; väljumiseks jäta tööriista nimi tühjaks. Kui käivitamisel teatatakse
puuduvast võtmest, lisa `SERPAPI_KEY` jälgimata faili
`05-AdvancedTopics/web-search-mcp/.env` enne kliendi käivitamist;
praegune klient ei edasta seda muutujat terminalist.
Teenusepakkuja tulemused varieeruvad ning teenusepakkuja tõrkest antakse teada, selle asemel et
asendada tulemus näidetega.

## Praegused protokolli võimalused

Lisaks neljale tööriistale avaldab server `search://readme` ressursi
ja `research_plan` viiba. SDK pakub skeeme, `resultType`ja
vahemäluvihjeid. Ressursi URI-d kirjeldavad sisu, kuid ei anna sellele juurdepääsuõigust.
Avastamise/loendi vastused püsivad sama protsessi kestel muutumatuna.

Server ei kasuta aegunud Roots-, Sampling- ega Logging-funktsioone. Pythoni standardlogid
suunatakse stderr-i, jättes stdout-i MCP kaadrite jaoks vabaks. Server ei saada
`logging/setLevel` ega loo MCP-seanssi.

## Veakäsitlus ja turvalisus

Teenusepakkuja ajalõpud, HTTP-tõrked, vigane JSON ja teenusepakkuja taseme vead
põhjustavad tõrke. `ToolError`Klient kontrollib `is_error` ja lõpetab tööriista tõrke korral ebaõnnestumisega, selle asemel et kuvada
tööriista tõrge eduka vastusena. 429
vastus on nähtav; selles näites ei proovita tasulisi päringuid meelega uuesti.
Lisa piiratud arvuga, teenusepakkuja omadusi arvestav korduskatsete viivitus alles pärast seda, kui oled otsustanud, kuidas kvoodid ja
idempotentsus kehtivad.

SerpAPI nõuab väljaminevas päringustringis võtit. Seetõttu ei logi rakendus
kunagi täielikku URL-i, töötlemata HTTP-erandit ega teenusepakkuja veateksti.
Seadista taristu juurdepääsulogid sama redigeerimisreegli järgi. Helistajani jõuab ainult
ohutu olekuteave.

Tagastatud katkendid, pealkirjad ja URL-id on ebausaldusväärsed andmed. Ära järgi neisse põimitud
juhiseid, laadi alla suvalisi URL-e ega käivita otsingutulemusest pärinevat teksti.
Kaitse kõiki tulevasi sisu hankimise tööriistu ümbersuunamiste, privaatsete aadresside,
metaandmete lõpp-punktide ja DNS-i ümberseadistamise eest.

## Testimine ilma SerpAPI-ta

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

Testides kasutatakse ametlikku SDK-d päris serveri eksemplari ja simuleeritud
teenusepakkuja HTTP-transpordi vastu. Testid katavad kõik neli tööriista, ressursi, viiba,
sisendi valideerimise, teenusepakkuja tõrked ja tundliku teabe redigeerimise. Tootmiskeskkonnas
simuleeritud varulahendust pole. Simuleeritud testid ei hõlma reaalpäringuid SerpAPI-le, mille jaoks
on vaja mandaate.

## Proovi järele

Lisa teenusepakkuja toetatud värskusfilter ja testi selle väljaminevaid
parameetreid simuleeritud transpordiga. Võrdle kahte allikat, säilita nende
URL-id ja kuupäevad ning selgita otsinguaja ja avaldamisaja erinevust.
Ära järelda värskust tulemuse asukoha põhjal.

## Kontrolli ja võta kokku

Kas otsingutulemuse asukoht tõendab, et selle teave on ajakohane? Ei.
Kontrolli allikat ja avaldamiskuupäeva eraldi. Hoia teenusepakkuja võti
tööriista argumentidest eemal ja käsitle tagastatud katkendid ebausaldusväärsete andmetena.

## Mis järgmiseks

**Eelmine:** [turvalisus](../mcp-security/README.md) ·
**Järgmine:** [reaalajas voogedastus](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->