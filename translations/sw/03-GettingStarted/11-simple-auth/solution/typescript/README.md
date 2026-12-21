# Uidhinishaji wa JWT wa ndani

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Endesha seva ya ndani inayokagua tokeni ya kufundishia iliyotiwa saini na wigo wake.

## Utajifunza nini

Tengeneza tokeni, ita zana iliyolindwa, na uchunguze wigo uliokataliwa.

## Mahitaji ya awali

Tumia Node.js 26.14.0 LTS. Zoezi hili la ndani la HS256 linafundisha uthibitishaji wa tokeni na
ukaguzi wa wigo, si OAuth ya uzalishaji. Usiifichue hadharani wala kutumia tena tokeni zake za
kufundishia.
Pitia [somo la uthibitishaji](../../README.md) kwanza.

## Sanidi na uendeshe

Kutoka kwenye saraka hii, sakinisha vitegemezi na ujenge:

```sh
npm ci
npm run build
```

Tengeneza siri ya kutia saini katika PowerShell, kisha tokeni ya muda mfupi:

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

Jenereta huhifadhi tokeni kwenye faili `.env.token` bila
kuichapisha au kubadilisha `.env`. Kutengeneza tokeni nyingine hubadilisha `.env.token`.
Usishiriki tokeni wala kuwasilisha faili kwenye hazina ya msimbo. Zuia ufikiaji wa faili kwa kutumia
ruhusa za mfumo wako wa uendeshaji. Tokeni huisha muda wake baada ya saa moja.
Kwenye mifumo ya POSIX, jenereta huweka ruhusa za mmiliki pekee kabla ya kuandika,
hata inapobadilisha faili iliyopo. Kwenye Windows, sanidi ACL ya faili mwenyewe; biti za
hali za POSIX hazitoi ulinzi wa ACL za Windows.
Katika terminali ya pili kwenye saraka hii, endesha `npm run client`. Mteja husoma
tokeni hii na kubandika `2026-07-28`;
seva hukagua HS256, muda wa kuisha, mtoaji, hadhira, mtumiaji na `User.Read` wigo
katika kila ombi. Weka `JWT_SECRET` hiyo hiyo unapowasha upya seva.

Seva hufunga kwa `127.0.0.1:8000/mcp`, hukataa Host isiyoaminika/na thamani za Origin,
na haihifadhi miunganisho ya vipindi. `process-files` hupokea orodha ya faili zake
waziwazi badala ya kuhifadhi hali fiche ya kila kipindi. Mteja
huripoti `Files processed: 3`: mfano huu huhesabu majina yaliyotolewa; hausomi
faili hizo. Katika `src/server.ts`, badilisha wigo unaohitajika kutoka `User.Read`
kuwa `User.Write`, jenga upya na uwashe upya ili kuona `403`. Rejesha wigo wa awali
na ujenge upya ukimaliza.

## Dhana muhimu

Tokeni ya Wavuti ya JSON (JWT) ina madai kama vile mtoaji na hadhira yake.
HS256 hutia saini tokeni kwa kutumia siri inayoshirikiwa; wigo hutambulisha ruhusa.
Zoezi hili la ndani si seva ya uidhinishaji ya OAuth.

## Utatuzi wa matatizo

Ikiwa mteja au hati ya kukagua tokeni itaripoti `Run npm run generate first`,
endesha `npm run generate` kutoka kwenye saraka hii ili kuunda `.env.token`, kisha jaribu tena.

Ikiwa mteja atapokea `401`, tengeneza tokeni mpya kwa kutumia ile ile `JWT_SECRET`
inayotumiwa na seva inayoendesha. Hakikisha seva inaendesha ikiwa muunganisho
umekataliwa.

## Endesha majaribio ya urejeshaji

Endesha `npm test` kutoka kwenye saraka hii kwa majaribio ya urejeshaji wa utengenezaji wa tokeni na faili ya
tokeni. Seti ya pamoja ya majaribio ya JavaScript pia huendesha majaribio haya.
Jaribio la ruhusa za POSIX hurukwa kwenye Windows na halithibitishi ACL za Windows.

## Jipime uelewa wako

Je, sahihi halali pekee inaruhusu ufikiaji? Hapana. Seva hii pia hukagua
madai ya tokeni na wigo unaohitajika.

## Muhtasari

Seva hukagua sahihi ya tokeni, madai yake na wigo unaohitajika.

## Hatua inayofuata

Endelea kwenye [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->