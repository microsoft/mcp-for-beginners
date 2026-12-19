# Lab 4: Otomatisha mtiririko wa kazi wa GitHub na VS Code

Unda zana za MCP zinazounda nakala ya hazina ya GitHub iliyoidhinishwa waziwazi na kufungua
folda inayotokana katika VS Code kwa kutumia MCP SDK **2.3.0**.
Somo hili linalenga [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Kiwango:** Cha kati. **Muda:** dakika 45–90, bila kujumuisha usanidi, upakuaji,
na utoaji wa rasilimali za wingu.

## Malengo ya kujifunza

- Tenganisha nia ya modeli na idhini ya mwendeshaji.
- Zuia ufikiaji wa mfumo wa faili na michakato kabla ya kuongeza zana kwenye wakala.
- Rejesha matokeo yenye aina maalum na makosa ya utekelezaji yaliyo wazi.
- Jaribu zana zenye athari za upande kupitia njia halisi za MCP kwa kutumia mazingira ya majaribio yaliyotengwa.
- Tofautisha msimbo wa mafunzo ya ndani na huduma ya uzalishaji iliyothibitishwa.

## Masharti ya awali

Kamilisha [Labs 1-3](../README.md#learning-path). Sakinisha CPython **3.13.17**
na Git. Ili kufungua kihariri, pia unahitaji VS Code au VS Code
Insiders na idhini ya wazi ya mwendeshaji. Utatuzi hutumia debugpy ya hiari
**1.8.22** na [Inspector **2.18.0**](../inspector/README.md).
Usajili wa modeli hauhitajiki kwa majaribio.

## Buni zana

Soma [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py). Inatoa
`git_clone_repo` na `open_in_vscode`; zana ya hali ya hewa iliyonakiliwa imeondolewa.
Zana hizo hurejesha modeli za Pydantic ili wateja wapokee matokeo yanayosomeka na mashine.

Mwendeshaji (mtu anayeendesha seva) huseti eneo maalum lililopo
`MCP_WORKSPACE`. Orodha ya kuruhusiwa ni seti iliyo wazi ya thamani zinazoruhusiwa.
Kila folda inayoombwa lazima ipatikane ndani yake baada ya kutatua njia kikamilifu. Kuunda nakala pia
kunahitaji URL halisi ya HTTPS ya GitHub katika `MCP_ALLOWED_REPOSITORIES`.
Malengo yaliyopo hukataliwa. Mchakato wa Git hauingii kwenye moduli ndogo za Git kwa kujirudia
na una muda wa kusubiri wenye kikomo. Hakuna shell inayotumika.

Kufungua mradi ni athari tofauti ya upande. Lazima kuwe na `MCP_ALLOW_EDITOR=1`
na programu asilia inayoaminika inayoweza kutekelezwa katika `MCP_VSCODE_EXE` au
`MCP_VSCODE_INSIDERS_EXE`. Zana hizi hazibadilishi njia iliyotolewa na modeli kuwa
amri ya shell wala hazitegemei uhusishaji wa faili wa Windows.

Dokezo kama vile `destructiveHint: false` ni maelezo ya ziada, si
ruhusa ya idhini. Usambazaji uliothibitishwa bado unahitaji ruhusa kwa kila mtumiaji
na mchakato wa uthibitishaji kabla ya kuunda nakala au kuzindua kihariri.

## Endesha mfano

Fuata [usanidi na amri halisi za mfano](code/github_mcp_server/README.md).
Kwa chaguomsingi, ugunduzi hufanya kazi lakini zana zote mbili hukataa athari za upande. Dumisha chaguomsingi hiyo
unapochunguza miundo ya data na matokeo ya hitilafu katika Inspector.
Jaribu `git_clone_repo` kwa URL ya HTTPS ya GitHub na folda mpya ya njia husiani
bila kusanidi orodha ya kuruhusiwa. Tarajia hitilafu inayosema kuwa hazina haipo
ndani ya `MCP_ALLOWED_REPOSITORIES`; uundaji wa nakala haupaswi kuanza.

Kwa Agent Builder ya kompyuta ya mezani au hali ya wakala wa Copilot, ongeza wewe mwenyewe
mwisho wa ndani wa Streamable HTTP, au sanidi mchakato wa stdio. Tumia toleo la
mwenyeji linalotumia itifaki lengwa pekee na uidhinishe zana zinazokusudiwa tu.
Chagua modeli inayopatikana katika akaunti yako; usitegemee jina la modeli kutoka
warsha ya zamani.

Baada ya mwendeshaji kusanidi nafasi ya kazi, orodha ya hazina zinazoruhusiwa, na kihariri,
mfano wa kidokezo ni:

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

Vidokezo vya zana havichukui nafasi ya uthibitishaji unaotekelezwa na mwenyeji. Usitoe
vitambulisho wala kutekeleza kidokezo hiki dhidi ya hazina halisi wakati wa uthibitishaji
wa kiotomatiki.

## Jaribu bila kufanya mabadiliko ya nje

Kutoka kwenye [mazingira ya uthibitishaji ya mzizi wa moduli](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Jaribio la Git huunda na kunakili hazina ya muda ya ndani. Hubadilisha chanzo cha mbali cha GitHub pekee, kwa hiyo
tabia halisi ya Git na mfumo wa faili hutekelezwa ndani ya
mazingira ya majaribio. Jaribio la kihariri hunasa mwito halisi wa mchakato wa asili
bila kufungua programu. Kesi za lengo lililorudiwa, URL batili, njia inayotoka nje ya eneo,
ruhusa, na muda wa kusubiri hurejesha hitilafu zilizo wazi kupitia MCP.

Majaribio haya hayathibitishi kuwa nakala halisi ya GitHub au kiolesura cha picha cha kompyuta ya mezani vinafanya kazi. Tekeleza ukaguzi huo
kwa ruhusa tofauti pekee, katika saraka maalum. Tazama
[mipaka ya uzalishaji](../README.md#connect-and-deploy-safely) kabla ya kusambaza
huduma yoyote inayozindua mchakato.

## Kagua na utatue matatizo

Kwa nini kidokezo cha mfano hakitoshi kuwa idhini? Modeli inaweza kuomba
zana, lakini seva hutekeleza mipaka ya nafasi ya kazi, orodha ya URL zinazoruhusiwa, na swichi ya kihariri;
mwenyeji wa uzalishaji pia anahitaji uthibitishaji mahususi wa mtumiaji. Ikiwa mwito
unakataa baada ya idhini, angalia URL halisi, nafasi ya kazi iliyopo, na
folda ya njia husiani kwa kutumia [maelekezo ya mfano](code/github_mcp_server/README.md#troubleshooting).

## Matokeo ya warsha

Umejizoeza kuchagua modeli, kugundua zana za kisasa, kuendesha otomatiki kwenye kivinjari,
uwezo wa hali ya hewa wenye aina maalum, na zana za mtiririko wa kazi zinazozingatia idhini.
Iliyotangulia: [Lab 3: Unda na utatue seva ya hali ya hewa](../lab3/README.md).
Endelea hadi
[Moduli ya 11](../../11-MCPServerHandsOnLabs/README.md), au pitia tena
[muhtasari wa Moduli ya 10](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->