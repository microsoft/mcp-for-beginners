# Marsruudi MCP tööriistapäringud

See õppetund lähtub [MCP spetsifikatsioonist 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Kasutage Pythonit **3.13.17** ja `mcp` **2.3.0** mooduli
[requirements](../../../../05-AdvancedTopics/requirements.txt).

**5. etapp · edasijõudnuile · hinnanguliselt 60–120 minutit**, arvestamata seadistamist, allalaadimisi
ja pilvekeskkonna ettevalmistamist. Läbige [moodul 09](../../09-CaseStudy/README.md)
ja valmistage ette [kohalik testkeskkond](../README.md#run-and-validate).
Marsruutimine valib sihtkoha, mis päringut töötleb.
Tagasisurve aeglustab uut tööd või lükkab selle tagasi, kui teenus saavutab oma võimsuse ülempiiri.
Idempotentset toimingut saab korrata ilma lisamõjuta.

## Õpieesmärgid

- Rakendage sisupõhist marsruutimist teadaolevatesse teenustesse.
- Eristage rakenduse marsruutimist HTTP-meetodi/nime järgi marsruutimisest.
- Kavandage koormuse tasakaalustamine tähtaegade, tervisekontrollide ja tagasisurve abil.
- Rakendage autoriseerimine enne taustteenuse valimist.

## Käivitage näide

See [täiustatud server](../../../../05-AdvancedTopics/samples/advanced_server.py) avab
`route_query` tööriista ametliku MCP SDK kaudu. Selle teemade loend valib
ühe kahest teadaolevast taustteenusest `weather` või `security`, ning tagastab nii teksti kui ka
allika identifikaatori. Toetamata sihtkohad ei läbi skeemi valideerimist.

Käivitage `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Klient kuvab protokolli avastamise ja näidisdokumendid; see ei
kutsu `route_query`. Test kutsub seda tööriista argumentidega `security` ja kontrollib, et
tulemuse `source` on `security`; samuti kontrollib see, et suvaline URL lükatakse
tagasi. Oodake pytesti läbitud/ja ebaõnnestunud testide kokkuvõtet. Kui `mcp` ei saa importida,
aktiveerige keskkond [mooduli seadistamise juhistes](../README.md#run-and-validate).

Sild [Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
näitab, kuidas mudel valib selle tööriista; lubatud tööriistad on selgesõnaliselt loetletud ja host peab enne kutse täitmist
selle heaks kiitma. Mudel ei saa esitada suvalist
sihtkoha URL-i ega muuta lubatud tööriistu.

## Marsruutimise kihid

| Kiht | Vastutus |
| --- | --- |
| MCP HTTP-transport | Ühilda `Mcp-Method`/`Mcp-Name` toiminguga |
| Rakenduse poliitika | Kontrolli identiteeti, õigusi, sisendeid ja sihtkohti |
| Sisupõhine marsruuter | Vali taotletud teema jaoks sobiv taustteenus |
| Koormuse tasakaalustaja | Vali autoriseeritud taustteenuse seest terve koopia |
| Teenusepakkuja klient | Piira päringuid; kasuta teenusepõhiseid mandaate |

Marsruutimise päised ei tõenda identiteeti. Ära kasuta mudeli loodud päiseid
poliitikast möödahiilimiseks. Teema või dokumendi nimi valib konteksti, mitte õigusi.

## Skaaleeri otsust turvaliselt

Kasuta selgesõnalisi marsruutimisreegleid enne mudelipõhise klassifikaatori kasutuselevõttu.
Mõõda klassifikaatori vigu, latentsust ja maksumust märgendatud päringute põhjal. Kui
klassifikaator ei suuda kindlalt valida, tagasta selgesõnaline teade toetamata päringu kohta
või palu täpsustust
[mitme edasi-tagasi vooruga päringuga (MRTR)](../mcp-protocol-features/README.md).
MRTR-i puhul küsib server sisendit ja klient proovib vastusega uuesti.
Ära saada tundlikke andmeid märkamatult teisele teenusepakkujale.

Kasuta autoriseeritud taustteenuse sees koormuse tasakaalustamiseks mõõdetud järjekorra sügavust, latentsust ja teenuse terviseseisundit.
Piira samaaegsete päringute arvu ja korduskatseid; väliseid
kõrvalmõjusid põhjustav tööriistakutse peab enne tõrkesiiret olema idempotentne. Kaitselülitid peavad teatama
kättesaamatust teenusest, mitte tagastama väljamõeldud tulemusi.

MCP ei taga enam seotuse jaoks protokolliseanssi. Paiguta vajalik
kõnedevaheline olek autoriseeritud ühisesse taustteenusesse ja edasta
[serveri väljastatud tunnus](../mcp-root-contexts/README.md). Avastamine ja tööriistade
kataloogid ei tohi ühenduste lõikes erineda.

## Harjutus

Lisa kolmas lubatud teema ning testi selle marsruuti ja suvalise URL-i
tagasilükkamist. Kavanda kahe koopiaga taustteenus ning määra selle tähtaeg,
samaaegsuse ülempiir, tervisepoliitika ja korduskatsete reeglid. Kohalik näide ei
mõõda koormust ega testi hajussüsteemi tõrkesiiret; katseta neid oma
juurutuses, enne kui neile toetuma hakkad.

## Kontrolli ja korda

Kas mudel saab selles näites valida suvalise taustteenuse URL-i? Ei. Tööriist
võtab vastu ainult `weather` ja `security` teemasid. Marsruutimine valib
sihtkoha pärast poliitikakontrolle; marsruudi valimine ise ei ole autoriseerimine.

## Mis järgmiseks

**Eelmine:** [selgesõnaline kontekst](../mcp-root-contexts/README.md) ·
**Järgmine:** [kutsu mudel otse](../mcp-sampling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->