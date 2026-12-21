# Įmonės autentifikavimas naudojant Python

> Ši pamoka skirta [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

naudotojo delegavimui, „client credentials“ plėtiniui ir Enterprise-Managed
Authorization vietiniame IdP, vietiniame MCP autorizavimo serveryje ir dviejuose
vietiniuose MCP serveriuose. Pirmiausia perskaitykite [pamokos apžvalgą](../../README.md) .

> [!CAUTION]
> Tai mokomieji pavyzdžiai, o ne gamybinis kodas. Jie pasirašo žetonus naudodami
> atmintyje sugeneruotus vienkartinius ES256 raktus, naudoja fiksuotą laikrodį ir nukreipia
> „HTTP“ užklausas per funkcijų iškvietimus. Jie neskelbia JWKS, nekeičia
> raktų, saugiai nesaugo paslapčių ir neatidaro lizdo. Tikroje aplinkoje naudokite savo tapatybės teikėją ir
> MCP SDK OAuth palaikymą.

## Būtinosios sąlygos ir sąranka

Naudokite Python 3.13.17. Šiame kataloge:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

„macOS“ sistemoje/„Linux“ sistemoje aktyvinkite naudodami `source .venv/bin/activate` vietoj to.
Vienintelė fiksuota versija yra MCP SDK 2.3.0. Jis taip pat įdiegia PyJWT ir `cryptography`, kuriuos
pavyzdžiai naudoja žetonams pasirašyti. Norėdami paleisti testus su pytest, taip pat įdiekite
`"pytest>=9.2.0,<10"`. Tinka ir standartinės bibliotekos `unittest` vykdyklė.

## Vykdymas

```powershell
python -W error demo.py
```

Demonstracijoje vykdomi aštuoni scenarijai ir išvedama viena JSON ataskaita. Ataskaitoje niekada
nebūna žetono. Palyginkite ją su
[numatyta išvestimi](../../README.md#expected-output).

Norėdami iš naujo sugeneruoti HTTP transkripcijas faile `../../transcripts`, vykdykite:

```powershell
python -W error demo.py --write-transcripts
```

Testas palygina įrašytas transkripcijas su nauja išvestimi, todėl sugeneruokite jas iš naujo
kaskart, kai pakeičiate pavyzdį.

## Patikra

```powershell
python -W error -m pytest -q
```

Arba, nenaudodami pytest:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

Tikimasi 33 sėkmingų testų. Jiems nereikia tinklo: vienas testas išjungia lizdus ir
vykdo visus scenarijus. Kiekvienas testas baigiamas auditu, kuris patikrina kiekvieną išduotą ar
priimtą žetoną pagal konfigūracijoje nustatytus apribojimus, todėl srautui išplečiant
prieigą, testas, kuriame tas srautas vykdomas, nepraeina. Žr.
[Elgsenos patikra](../../README.md#verify-the-behavior) — testų susiejimą
su kiekvienu kriterijumi.

## Šio katalogo turinys

| Failas | Paskirtis |
| --- | --- |
| `idp.py` | Įmonės IdP. Autentifikuoja naudotojus, tada iškeičia ID žetoną į ID-JAG (RFC 8693) pagal grupės politiką. |
| `authorization_server.py` | MCP autorizavimo serveris su kelią turinčiu išdavėju. Palaiko `authorization_code` su PKCE, `refresh_token`, `client_credentials`ir JWT bearer suteikimą ID-JAG žetonams. Atnaujinimo žetonus atmeta, nebent jie sukonfigūruoti. |
| `resource_server.py` | MCP serverio HTTP sluoksnis. Tikrina `typ`, `iss`, `aud`, aprėptį ir `Mcp-Method` bei `Mcp-Name` antraštes, taip pat pateikia apsaugoto ištekliaus metaduomenis. |
| `discovery.py` | Sukuria metaduomenų URL SEP-2351 nustatyta tvarka ir patikrina metaduomenis `issuer`. |
| `client.py` | Trys klientai: naudotojo delegavimo, paslaugos ir EMA agentas. Taip pat RFC 9207 patikra, plėtinių suderinimas, atsarginė parinktis ir pagal išdavėją susieti kredencialai. |
| `world.py` | Sujungia šalis į vieną atmintyje veikiantį pasaulį, nukreipia užklausas pagal prieglobos vardą ir kelią bei atmeta bet kurį prieglobos vardą, kuris jam nepriklauso. |
| `tokens.py` | Tik mokymui skirti JWT pasirašymo ir tikrinimo pagalbiniai įrankiai. |
| `wire.py` | Nedideli į HTTP panašūs užklausų ir atsakymų tipai. |
| `asgi.py` | ASGI adapteris, leidžiantis MCP SDK OAuth teikėjams iškviesti pavyzdžius tame pačiame procese. |
| `demo.py` | Vykdo scenarijus, išveda ataskaitą ir sugeneruoja transkripcijas. |
| `test_enterprise_auth.py` | Testai. |

## Išbandykite kitokį pavyzdžio nustatymą

`world.build_world()` priima vardinius argumentus, kuriais vienu metu pakeičiamas vienas dalykas.
Pavyzdžiui, išjunkite ID-JAG profilį autorizavimo serverio metaduomenyse
ir nurodykite EMA agentui atsarginį klientą. Šiame kataloge vykdykite:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

Numatoma išvestis:

```text
200 ['fallback:authorization_code']
```

Be `fallback=`, agentas iškelia `ExtensionUnavailable` prieš siųsdamas
bet kokią žetono užklausą. Skaitykite `build_world` faile `world.py` apie kitus nustatymus, tokius kaip
ir `metadata_location`, `issue_refresh_tokens`, `include_iss`, taip pat
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->