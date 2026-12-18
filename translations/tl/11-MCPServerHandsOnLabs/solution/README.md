# Solusyon sa retail database at retrieval

Saklaw ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gamitin ang **CPython 3.13.17**, **mcp 2.3.0**, at opsyonal na **Inspector 2.18.0**.
Ito ang pinagsasaluhang runnable app para sa
[lahat ng 13 lab ng module 11](../README.md). Magsimula sa
[panimula](../00-Introduction/README.md), pagkatapos ay gamitin ang gabay na ito para sa pag-setup.
Tumatagal nang 45–90 minuto ang bawat lab, hindi kasama ang pag-setup, mga download, at paglalaan ng mga resource.

## Ang bubuuin mo

Nagbibigay ang app ng mga read-only na tool para sa kalusugan, schema, buod ng benta, semantikong/hybrid na paghahanap,
at mga rekomendasyon. Ginagamit ng server ang opisyal na `MCPServer` router.
Tahasan na nagsasagawa ng discovery ang mga client gamit ang `mode="2026-07-28"`. Kapag walang piniling tindahan,
gumagamit ito ng kahilingang may maraming round trip (MRTR): humihingi ng input ang server at ang client
umuulit ng kahilingan gamit ang tugon. Sinusuri ng mga test ang mga resultang nakumpleto at nangangailangan ng input
sa aktuwal na stdio wire.

Gumagamit sa production ng PostgreSQL/pgvector at Azure OpenAI sa Microsoft Foundry.
Sa pamamagitan ng constructor injection, pinapalitan lang ng mga test ang mga panlabas na boundary na iyon.
Walang mock switch para sa production, pekeng vector fallback, tool para sa arbitraryong SQL,
o HTTP listener na walang authentication.

## Patakbuhin nang walang mga panlabas na serbisyo

Mula sa root ng repository sa PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Tiyaking ipinapakita ng Python ang `3.13.17`. Sa macOS/at Linux, palitan ito ng
`.venv/bin/python` at ng katumbas na syntax para sa shell.

Kasama sa mga requirement para sa test ang mga requirement para sa runtime. Naka-pin ang lahat ng direktang bersyon para sa runtime sa
requirements.txt [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt). Nag-i-install din ang mga requirement para sa test
ng PostgreSQL parser para sa mga pagsusuri sa syntax ng SQL. Hindi kailangan ang pag-login sa cloud,
database, Docker daemon, bayad na serbisyo, o desktop host.

Kapag wala ang `TEST_DATABASE_URL` , magpapakita ito ng isang malinaw na skip para sa live database. Ang
matagumpay na offline run ay walang bagsak na test; hindi beripikado ng skip ang RLS.
Ang mga offline fake ay code na para lang sa test, nasa `tests/fakes.py` at
`tests/stdio_server.py`; huwag patakbuhin ang mga iyon bilang server mo sa production.

## I-configure ang totoong app

Suriin ang [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example). Maaari mo itong kopyahin sa lokal mong kapaligiran kung makatutulong, pero tandaan na
hindi awtomatikong nilo-load ng Python ang `.env` . Ibigay ang mga value sa pamamagitan ng shell mo
o host. Huwag kailanman i-commit ang mga connection string o token na may laman na value.

| Setting | Kahulugan |
| --- | --- |
| `DATABASE_URL` | Limitadong asyncpg PostgreSQL DSN na protektado ng password; hindi ito pang-login ng provisioning/na superuser |
| `ALLOWED_STORES` | Mga ID ng tindahan na pinaghihiwalay ng kuwit at pinili ng pinagkakatiwalaang lokal na operator, halimbawa `seattle` |
| `AZURE_OPENAI_ENDPOINT` | Opsyonal hanggang sa paghahanap/ingestion: HTTPS resource endpoint na walang project path |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | Pangalan ng aktuwal at katugmang embedding deployment mo |
| `EMBEDDING_DIMENSIONS` | `1536`, na tumutugma sa schema at adapter |
| `INGEST_DATABASE_URL` | DSN para sa ingestion na operator lang ang gagamit; huwag itong ibigay sa MCP host |
| `TEST_DATABASE_URL` | Database na puwedeng itapon, may opsyonal na seeded data, at gumagamit ng limitadong runtime login |

Isa itong **hangganan ng tiwala para sa lokal na stdio**. Huwag tumanggap ng `ALLOWED_STORES` mula sa
mga tumatawag sa tool, metadata ng client, o mga HTTP header na hindi beripikado. Para sa remote/na paggamit ng maraming user,
kumpletuhin ang [karagdagang disenyo ng awtorisasyon](../02-Security/README.md)
bago maglantad ng listener.

## Maglaan ng PostgreSQL

Gumamit ng bagong nakalaang database na puwedeng itapon, na may available na pgvector at angkop na
password,/TLS,/at configuration ng network. Bilang operator ng provisioning, ilapat ang
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) nang isang beses, pagkatapos ay [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
Sundin ang [lab para sa database](../04-Database/README.md) para sa mga hakbang sa role/at password.

Gumagawa ang schema ng role na SELECT-only `mcp_reader` at ipinapatupad ang RLS sa lahat ng tenant
table. Bigyan ang app ng hiwalay na login na hindi owner at nagmamana ng role na ito. Huwag kailanman
bigyan ito ng pribilehiyong superuser, `BYPASSRLS`, pahintulot sa pagsulat, o pahintulot na gumawa ng arbitraryong schema.
Tinatanggihan ng startup ang mga role na halatang makalalampas sa mga proteksiyon; kailangan pa ring/suriin ng operator ang pagmamay-ari at
beripikahin ito sa aktuwal na kapaligiran.

Sintetiko ang seeded data at alam ang mga kabuuan: ang kita sa mga rain jacket sa Seattle ay
`"160.00"` para sa dalawang yunit; ang kita sa mga garden glove sa Redmond ay `"36.00"` para sa tatlong yunit.
Walang embedding na ginagawa-gawa sa seed script.

## Patakbuhin gamit ang mga totoong dependency

Kapag ibinigay ang `DATABASE_URL` at `ALLOWED_STORES=seattle` , patakbuhin ang:

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

Ilagay ang buong runtime DSN sa prompt na nagtatago ng inilalagay mo, halimbawa
`postgresql://zava_app:<password>@<host>:5432/zava_lab` gamit ang aktuwal mong
password at host. I-encode sa porsiyento ang mga nakareserbang character sa password,
gaya ng hinihingi ng mga PostgreSQL connection URI. Huwag mag-paste ng mga kredensyal sa sinusubaybayang
file o issue.
Mababasa ng prosesong ito at ng mga child process nito ang nagawang environment variable;
gumamit ng pinagkakatiwalaang terminal at burahin ito kapag tapos ka na, gamit ang
`Remove-Item Env:DATABASE_URL`.

Ginagamit ng client ang Python ng kapaligirang ito para ilunsad ang `server.py`, tahasang
magsagawa ng discovery, at humiling ng ulat ng benta sa Seattle. Ang host command para sa
server mismo ay `python server.py` gamit ang virtual environment na ito.
Naghihintay ito ng input sa MCP stdio; hindi ito URL ng browser.

Search at ingestion lang ang nangangailangan ng configuration ng Foundry. Gamitin ang
[lab para sa paghahanap](../07-Semantic-Search/README.md) upang bigyan ng access ang hiwalay na identity ng provider, gumawa ng totoong vector gamit ang
, at ihambing ang mga resulta ng `python ingest.py`at
semantikong paghahanap/hybrid na paghahanap/at rekomendasyon. Kapag nagpalit ng modelo, kailangan ng katugmang
muling ingestion sa halip na paghaluin ang mga vector space.

## Beripikahin ang isolation sa totoong PostgreSQL

Itakda ang `TEST_DATABASE_URL` sa limitadong runtime login para sa database na nakalaan at mayroon nang seed data. Pagkatapos, patakbuhin mula sa
ang `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

Una, itakda ang `DATABASE_URL` gamit ang prompt na nagtatago ng inilalagay mo sa itaas. Kailangan ng live test ng
pahintulot na i-access ang dalawang tindahan na may seed data, kaya gamitin ang limitadong database login
mula sa lab 04, hindi ang login para sa provisioning. Burahin ang dalawang environment variable kapag
natapos mo na ang mga live exercise.

Hindi naglalaan ang test ng database,/nag-aalis ng database, gumagawa ng role, o nagde-deploy ng kahit ano.
Sinusuri nito ang aktuwal na pagtanggi ng RLS kapag walang context, ang dalawang tindahan sa muling ginamit na koneksiyon,
mga sabayang operasyon, paglilinis matapos ang rollback, at pagtanggi sa mga write. Kung wala ang DSN,
ini-skip ng pytest ang mga pagsusuring ito; hindi napapatunayan ng mga mock ang aktuwal na gawi ng RLS.

## Ang natutuhan mo

Maaaring ituro ng iisang magkakaugnay na app ang protocol routing, ligtas na pag-access sa database, retrieval,
at mga hangganang operasyonal nang hindi inuulit ang mga snippet na hindi kumpleto.
Bumalik sa [mapa ng aralin](../README.md) o simulan ang
[panimula](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->