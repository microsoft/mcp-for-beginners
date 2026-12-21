# Jifunze kuhusu madai ya JWT iliyotiwa saini katika TypeScript

Somo hili linalenga [Vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Zoezi hili la ndani husaini na kuthibitisha Tokeni ya Wavuti ya JSON (JWT) kwa kutumia siri isiyobadilika
ya mafunzo. Halizindui seva ya MCP wala kutekeleza OAuth. Usitumie
siri hiyo au tokeni zilizozalishwa kwa uthibitishaji halisi.

## Utajifunza nini

Saini JWT na ukague madai yanayorejeshwa baada ya uthibitishaji.

## Mahitaji ya awali

Tumia Node.js 26.14.0 LTS na upitie
[somo la uthibitishaji](../../../README.md) kwanza. Kutoka kwenye saraka hii,
sakinisha vitegemezi vilivyofungwa:

```sh
npm ci
```

## Endesha msimbo

```sh
npm run build
```

```sh
npm start
```

Matokeo yana tokeni iliyozalishwa na madai yaliyofafanuliwa. Nyakati za kutolewa na kuisha kwa muda
hutofautiana. Uthibitishaji ukishindwa, angalia hitilafu iliyoonyeshwa na programu; usishiriki
vitambulisho au tokeni halisi unapoomba msaada.

## Dhana

JWT hubeba madai, kama vile mada ya mtumiaji na muda wa kuisha. Sahihi yake husaidia kutambua
mabadiliko ya madai hayo; kusaini tokeni hakutekelezi kuingia kwa OAuth.

## Jipime uelewa wako

Je, unapaswa kutumia siri isiyobadilika ya maabara hii kwa uthibitishaji halisi? Hapana. Ni
thamani ya mafunzo pekee.

## Muhtasari

Mfano huu husaini na kuthibitisha tokeni ya mafunzo kwa kutumia siri ya pamoja.

## Hatua inayofuata

Chunguza [suluhisho la uidhinishaji wa JWT la ndani](../../../solution/typescript/README.md),
linalotumia siri iliyozalishwa na kukagua wigo wa uidhinishaji.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->