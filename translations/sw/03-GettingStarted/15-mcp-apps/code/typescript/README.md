# Endesha mfano wa MCP App

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Endesha seva ya MCP ya ndani inayotoa violia vya programu wasilianifu kwa
host inayooana.

## Utajifunza

Anzisha seva, unganisha host, na ukague matokeo ya zana na kiolesura chake.

## Mahitaji ya awali

Kamilisha [somo la MCP Apps](../../README.md), tumia Node.js 26.14.0 LTS, na
anza kwa nakala kamili ya hazina. Utahitaji VS Code yenye Copilot au
host ya msingi iliyojumuishwa na kivinjari.

## Sakinisha

1. Nenda kwenye *my-app* folda
1. Endesha `npm ci` ili kusakinisha vitegemezi vilivyofungwa vya frontend na backend.

Jenga matamko ya backend na UI ya frontend kabla ya kuanzisha seva:

```sh
npm run build
```

Ujenzi hukagua aina za backend na kuandika kifurushi cha UI kwenye `dist/mcp-app.html`.
Matokeo yaliyotengenezwa hayajumuishwi kwenye commit. Endesha `npm test` ili kujenga upya na kujaribu
seva bila host inayoweza kuonyesha UI.

## Endesha backend

`npm start` huendesha michakato miwili: Vite hujenga upya UI ya programu (`mcp-app.html`)
kunapotokea mabadiliko, na `tsx` huendesha seva (`main.ts`). Hati hii hufanya kazi pia kwenye
Windows.

Programu hii ina sehemu mbili, sehemu ya backend na sehemu ya host.

Anzisha backend kwa kuita:

```sh
npm start
```

Hii huanzisha backend kwenye `http://127.0.0.1:3001/mcp`. Inaweka wazi `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`, na programu
zana inayoitwa `ping` (si mbinu ya ping ya itifaki iliyoondolewa). Zote isipokuwa `ping`
huunganisha kwenye rasilimali ya UI (`ui://...`) ambayo host huonyesha.

Mfano huu hutumia loopback pekee na huruhusu asili za kivinjari `http://127.0.0.1:8080`
na `http://localhost:8080`. Usifanye port iliyoforwardiwa iwe ya umma. Utekelezaji wa mbali
unahitaji mipangilio dhahiri ya Host inayoaminika/na Origin, HTTPS, pamoja na
uthibitishaji; utekelezaji haujajumuishwa katika zoezi hili la ndani.

## Chaguo la 1: Jaribu programu katika Visual Studio Code

Backend ikiwa inaendelea, chagua **Copilot** kama lengwa la kipindi cha VS Code.
Endesha **MCP: Add Server**, chagua **HTTP**, na uweke
`http://127.0.0.1:3001/mcp`. Ipe seva jina, chagua **Global** >
**Copilot Global**, na ukague maombi yoyote ya kuthibitisha uaminifu.

Mwambie Copilot itumie zana ya `get-faq` seva na ukague matokeo ya zana.
Host inayoweza kutumia MCP Apps inaweza kuonyesha kiolesura husika, kama katika
mfano huu wa awali wa VS Code:

![Kiolesura cha Maswali Yanayoulizwa Mara kwa Mara kinachoonyesha jibu kuhusu dhamana na sehemu ya kuuliza swali.](../../../../../../translated_images/sw/vscode-ui.f2771dcfce25ca0f.webp)

## Chaguo la 2: Jaribu programu kwa kutumia host

Somo hili linajumuisha nakala ya host ya msingi kutoka
<https://github.com/modelcontextprotocol/ext-apps> katika
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
Inasakinishwa na kujengwa kivyake, kwa hivyo huhitaji kuiga hazina ya upstream
Hazina hiyo ina host zaidi ikiwa ungependa kujaribu mingine.

Acha backend kutoka hatua iliyotangulia ikiendelea kufanya kazi, kisha kwenye terminal tofauti:

1. Nenda kwenye *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. Sakinisha vitegemezi:

    ```sh
    npm ci
    ```

1. Jenga na uanzishe host:

    ```sh
    npm start
    ```

    Hii huhudumia host kwenye `http://localhost:8080` (na sandbox yake kwenye port
    8081). Ifungue kwenye kivinjari chako; inaunganisha kwenye backend kwenye
    `http://127.0.0.1:3001/mcp`. Host huonyesha kiteuzi cha seva na zana:

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/sw/mcp-app.50dd20a779bea32f.webp)

Host iliyojumuishwa imeweka `2026-07-28` na haijaribu tena kwa kutumia usafiri wa SSE wa zamani
Tumia Node.js 26.14.0 LTS na host ya MCP Apps inayotumia toleo hili la
itifaki.

## Jaribu programu

Jaribu programu kwa njia ifuatayo:

- Chagua **kitufe cha Call Tool** ikiwa imechaguliwa. Alama ya muda iliyorudishwa `get-time` hutofautiana:
  huonyesha alama ya muda na kiashirio cha kupakia kwa kiolesura.

    ![Kagua matokeo ya zana na kiolesura kilichoonyeshwa kabla ya kuendelea.](../../../../../../translated_images/sw/tool-result.cfec4814ce8e0146.webp)

Utatuzi wa matatizo

## Ikiwa host haiwezi kuunganisha, hakikisha backend bado inaendelea kwenye

. Ikiwa kiolesura hakionekani, thibitisha kwamba
`http://127.0.0.1:3001/mcp`host yako inatumia MCP Apps na ukague matokeo ya zana.
Jipime uelewa

## Je, mfano wa programu ya ndani unatoa uthibitishaji wa uzalishaji? Hapana. Inafungamana na

loopback na inahitaji vidhibiti vya ziada kabla ya utekelezaji wa mbali.
Muhtasari

## Host ya MCP Apps inaweza kuonyesha rasilimali ya UI inayohusishwa na zana.

Nini kinafuata

## Kagua

host ya msingi [ili ujifunze](../../ext-apps/examples/basic-host/README.md) jinsi inavyoonyesha violia vya programu.
Endelea na hatua inayofuata.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->