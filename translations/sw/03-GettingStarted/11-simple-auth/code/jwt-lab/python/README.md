# Jifunze madai ya JWT yaliyotiwa saini

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Saini na uthibitishe tokeni ya mafunzo ya ndani bila kuwasha seva ya MCP.

## Unachojifunza

Tambua madai ya kawaida ya JWT na ueleze saini huthibitisha nini.

## Mahitaji ya awali

Tumia CPython **3.13.17** na **PyJWT[crypto]==2.15.1**.
Sampuli za MCP zinazozunguka zinatumia **mcp==2.3.0**; sharti hili la awali la maabara
haliendeshi endpoint ya MCP.

## Sanidi na uendeshe

Kutoka kwenye saraka hii:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

Kwenye macOS au Linux, washa mazingira kwa kutumia `source .venv/bin/activate`.
Programu huzalisha ufunguo wa RSA wa muda mfupi, husaini JWT ya RS256 ya dakika tano,
na huthibitisha saini, mtoaji, hadhira na muda wa kuisha kabla ya kuchapisha madai.
Ufunguo na tokeni haziandikwi kwenye diski.

Matokeo ni kamusi ya Python iliyo na `iss` (mtoaji), `aud` (iliyokusudiwa
hadhira), `sub` (mada), `client_id`, `scope`, `iat` (wakati wa kutolewa), na
`exp` (muda wa kuisha). Nyakati hubadilika kila unapoendesha.

## Unachojifunza

Tokeni za Wavuti za JSON (JWT) hubeba madai: kauli kama vile nani aliyetoa tokeni na
tokeni imekusudiwa kwa nani. RS256 ni algoriti ya saini inayotumia ufunguo wa faragha
kusaini na ufunguo wa umma kuthibitisha. JWKS ni seti iliyochapishwa ya funguo za umma ambazo
kithibitishaji kinaweza kutumia kukagua saini.

Kusaini JWT huonyesha uadilifu, si kuingia kwa OAuth au seva ya uidhinishaji.
Ufunguo unaozalishwa na sampuli ni kwa ajili ya kujifunza tu; usitumie maabara hii
kutengeneza tokeni za seva iliyolindwa.
Seva ya [MCP ya msingi](../../basic/python/README.md) badala yake huamini JWKS ya
mtoaji wa nje na huhitaji tokeni ya ufikiaji iliyofungwa kwa rasilimali.

Endesha [majaribio ya Python yaliyoshirikiwa](../../../../tests/python/README.md) kutoka kwenye
mzizi wa hazina kwa ajili ya maabara na hali za kushindwa za kithibitishaji halisi cha HTTP.
Kuingia kwa maingiliano na PKCE havijatekelezwa katika maabara hii.

Rejea: [Matumizi ya PyJWT](https://pyjwt.readthedocs.io/en/stable/usage.html).

## Utatuzi wa matatizo

Ikiwa Python haiwezi kuleta `jwt` au `cryptography`, washa mazingira pepe
kisha endesha tena `python -m pip install -r requirements.txt` kutoka kwenye saraka hii.

## Kagua uelewa wako

Je, kusaini JWT kunatekeleza kuingia kwa OAuth? Hapana. Kusaini huonyesha uadilifu;
kuingia na uidhinishaji huhitaji mbinu za ziada.

## Muhtasari

Saini ya JWT hulinda madai dhidi ya marekebisho yasiyotambuliwa; haitekelezi
kuingia.

## Kinachofuata

Endelea na [seva ya MCP ya msingi](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->