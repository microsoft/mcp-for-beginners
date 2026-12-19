# Uthibitishaji wa ndani kwa tokeni ya bearer

Somo hili linahusu [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Endesha seva ya ndani iliyolindwa kwa kitambulisho cha bearer.

## Utajifunza nini

Tuma tokeni ya mafunzo pamoja na ombi na uone tokeni batili ikikataliwa.

## Mahitaji ya awali

Tumia Node.js 26.14.0 LTS. Hiki ni kitambulisho cha mafunzo cha ndani, si seva ya OAuth
ya uidhinishaji au muundo wa uthibitishaji wa uzalishaji. Usambazaji wa mbali
unahitaji HTTPS na mtiririko wa uidhinishaji uliobainishwa kwenye specification.
Pitia [somo la uthibitishaji](../../../README.md) kwanza.

## Sanidi na uendeshe

Kutoka kwenye saraka hii, sakinisha vitegemezi na ujenge sampuli:

```sh
npm ci
npm run build
```

Kwenye PowerShell, tengeneza tokeni ya mafunzo nasibu na uanzishe seva:

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

Nakili tokeni inayoonyeshwa na uiweke kwa faragha; usiiwasilishe kwenye hifadhi ya msimbo au kushiriki matokeo ya terminali.
Kwenye terminali ya pili ya PowerShell katika saraka hii, weka
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` na uendeshe
`npm run client`.
Mteja aliyofungwa hugundua seva na kuita `get-current-time`.
Matokeo yanaorodhesha zana hiyo na kujumuisha muda wa sasa wa UTC; muda hutofautiana.
Seva husikiliza kwenye anwani ya `127.0.0.1:8000`, hukagua Host na Origin, na kuthibitisha
kitambulisho cha bearer katika kila ombi. Haiundi kipindi cha MCP.

Badilisha thamani ya mazingira ya mteja ili kuthibitisha `401 Unauthorized`. Vitambulisho vinapokosekana
au vikiwa havina kiambishi awali cha `Bearer` hukatalia pia.

## Dhana muhimu

Kitambulisho cha bearer humpa yeyote anayekiwasilisha ufikiaji. Kiweke kwa faragha.
Sampuli hii hulinganisha tokeni ya ndani; haitoi wala kuthibitisha tokeni za OAuth.

## Utatuzi wa matatizo

Ikiwa mteja hawezi kuunganisha, hakikisha seva bado inaendeshwa, na kwamba terminali zote mbili
zinatumia tokeni ileile, na kwamba porti ya 8000 haitumiwi na mchakato mwingine.

## Jipime

Je, tokeni ya mafunzo ni utekelezaji wa OAuth wa uzalishaji? Hapana. Mfano huu
unatumia kitambulisho cha bearer cha ndani na hautekelezi seva ya uidhinishaji.

## Muhtasari

Mteja hutuma tokeni ya mafunzo ya ndani pamoja na kila ombi kwa seva.

## Hatua inayofuata

Endelea na [suluhisho la uthibitishaji](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->