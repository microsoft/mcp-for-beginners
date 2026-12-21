# Labor 4: GitHubi ja VS Code'i töövoo automatiseerimine

Loo MCP-tööriistad, mis kloonivad selgesõnaliselt volitatud GitHubi hoidla ja avavad
saadud kausta VS Code'is MCP SDK abil **2.3.0**.
See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Tase:** Kesktase. **Aeg:** 45–90 minutit, seadistust, allalaadimisi
ja pilve ettevalmistamist arvestamata.

## Õpieesmärgid

- Erista mudeli kavatsused operaatori antud volitusest.
- Piira failisüsteemi ja protsesside juurdepääsu enne tööriistade lisamist agendile.
- Tagasta tüübistatud tulemused ja selgesõnalised käitusvead.
- Testi kõrvalmõjudega tööriistu päris MCP marsruutide kaudu isoleeritud testandmetega.
- Erista kohalikku õppekoodi autentitud tootmisteenusest.

## Eeltingimused

Lõpeta [laborid 1–3](../README.md#learning-path)Installi CPython **3.13.17**
ja Git. Redaktori tegelikuks käivitamiseks on vaja ka VS Code'i või VS Code'i
Insidersi ja operaatori selgesõnalist heakskiitu. Silumiseks kasutatakse valikulist debugpy-d
**1.8.22** ja [Inspectorit **2.18.0**](../inspector/README.md).
Testide jaoks pole mudeli tellimust vaja.

## Kujunda tööriistad

Loe [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py). See pakub
`git_clone_repo` ja `open_in_vscode`; kopeeritud ilmatööriist on eemaldatud.
Tööriistad tagastavad Pydanticu mudeleid, et kliendid saaksid masinloetava väljundi.

Operaator (serverit käitav isik) seadistab spetsiaalse olemasoleva
`MCP_WORKSPACE`. Lubatud loend on selgesõnaline lubatud väärtuste kogum.
Iga taotletud kaust peab asuma pärast range lahendamist selle sees. Kloonimiseks on lisaks
vaja täpset HTTPS-i GitHubi URL-i asukohas `MCP_ALLOWED_REPOSITORIES`.
Olemasolevad sihtkohad lükatakse tagasi. Git-protsess ei rekursseeru alamoodulitesse
ning sellel on piiratud ajalimiit. Shelli ei kasutata.

Projekti avamine on eraldi kõrvalmõju. Nõua `MCP_ALLOW_EDITOR=1`
ja usaldatud natiivset käivitatavat faili asukohas `MCP_VSCODE_EXE` või
`MCP_VSCODE_INSIDERS_EXE`. Tööriistad ei muuda mudeli antud teed
shellikäsuks ega tugine Windowsi failiseostele.

Märgend, näiteks `destructiveHint: false` on kirjeldav metaandmestik, mitte
volitusluba. Autenditud juurutus vajab endiselt kasutajapõhiseid
õigusi ja kinnitustoimingut enne kloonimist või redaktori käivitamist.

## Käivita näidis

Järgi [näidise täpseid seadistusjuhiseid ja käske](code/github_mcp_server/README.md).
Vaikimisi töötab avastamine, kuid mõlemad tööriistad keelduvad kõrvalmõjusid tekitamast. Hoia see
vaikeseade Inspectoris skeemide ja veatulemuste uurimise ajal.
Proovi `git_clone_repo` HTTPS-i GitHubi URL-i ja uue suhtelise kaustaga
ilma lubatud loendit seadistamata. Oota veateadet, et hoidla pole
asukohas `MCP_ALLOWED_REPOSITORIES`; kloonimine ei tohiks alata.

Desktop Agent Builderi või Copiloti agendirežiimi jaoks lisa käsitsi kohalik
Streamable HTTP lõpp-punkt või seadista stdio-protsess. Kasuta ainult sellist hosti
versiooni, mis toetab sihtprotokolli, ja kinnita ainult ettenähtud tööriistad.
Vali oma kontol saadaval olev mudel; ära sõltu vanast töötoast pärit
mudelinimest.

Pärast seda, kui operaator on tööruumi, hoidlate lubatud loendi ja redaktori seadistanud,
võib näiteks kasutada järgmist viipa:

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

Tööriistaviibad ei asenda hosti jõustatud kinnitust. Ära anna
mandaate ega käivita seda viipa päris hoidlaga automatiseeritud
valideerimise ajal.

## Testi väliseid muudatusi tegemata

Alates [mooduli juure valideerimiskeskkonnast](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Git-test loob ja kloonib ajutise kohaliku hoidla. See asendab ainult
GitHubi kaugallika, nii et tegelik Git ja failisüsteemi käitumine toimuvad
testkeskkonnas. Redaktori test salvestab täpse natiivse protsessikutse
rakendust avamata. Korduva sihtkoha, vigase URL-i, teest väljumise,
õiguste ja ajalimiidi juhtumid tagastavad MCP kaudu selgesõnalised vead.

Need testid ei tõesta päris GitHubi klooni ega töölaua graafilise kasutajaliidese toimimist. Käivita sellised
kontrollid ainult eraldi loaga selleks mõeldud kaustas. Vaata
[tootmiskeskkonna piire](../README.md#connect-and-deploy-safely) enne juurutamist
mis tahes protsessi käivitavat teenust.

## Kontrolli ja tõrkeotsing

Miks ei piisa näidisviibast volituseks? Mudel saab tööriista kasutamist taotleda,
kuid server jõustab tööruumi, URL-ide lubatud loendi ja redaktori
valiku; tootmishost vajab lisaks kasutajapõhist kinnitust. Kui kutse
pärast heakskiitu tagasi lükatakse, kontrolli täpset URL-i, olemasolevat tööruumi ja
suhtelist kausta, kasutades [näidise juhiseid](code/github_mcp_server/README.md#troubleshooting).

## Töötoa tulemused

Oled harjutanud mudeli valimist, kaasaegset tööriistade avastamist, brauseri automatiseerimist,
tüübistatud ilmateenuseid ja volitusi arvestavaid töövootööriistu.
Eelmine: [Labor 3: Ilmaserveri loomine ja silumine](../lab3/README.md).
Jätka
[mooduliga 11](../../11-MCPServerHandsOnLabs/README.md)või tutvu uuesti
[mooduli 10 ülevaatega](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->