# Polisi get laluan: beri kebenaran kepada permintaan yang benar-benar diteruskan oleh get laluan

> Pelajaran ini menyasarkan [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Banyak penggunaan MCP meletakkan get laluan di hadapan pelayan. Get laluan menghalakan trafik,
mengehadkan kadar dan membenarkan trafik, selalunya tanpa menghuraikan JSON. Sejak
2026-07-28, klien HTTP menyalin kaedah JSON-RPC, nama alat atau sumber,
serta argumen alat terpilih ke dalam pengepala HTTP supaya get laluan dapat melakukannya
dengan mudah. Pengepala itu ialah dakwaan yang dibuat oleh klien, bukannya fakta. Dalam makmal ini,
anda membina get laluan yang membuktikan pengepala sepadan dengan isi, mengesahkan
token, kemudian memberikan kebenaran berdasarkan token dan isi yang diteruskannya, bukan
berdasarkan pengepala semata-mata.

Bayangkan kaunter hadapan bangunan pejabat. Pelekat pelawat anda tertera "Tingkat 3,
bertemu dengan Sam." Pengawal menyemak bahawa pelekat itu sepadan dengan tempahan dalam
log pelawat, menyemak kad pengenalan anda, kemudian membuat keputusan berdasarkan tempahan dan kad
pengenalan itu. Pelekat yang tidak sepadan dengan tempahan akan menghantar anda kembali ke kaunter,
dan pelekat sahaja tidak akan membuka pintu.

## Objektif pembelajaran

- Semak `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`dan `Mcp-Param-*`
  dengan isi JSON-RPC, dan tolak ketidakpadanan dengan HTTP 400 dan `-32020`.
- Anotasi argumen alat yang bukan rahsia dengan `x-mcp-header`, dan kenal pasti
  anotasi yang dilarang oleh spesifikasi.
- Asingkan pengesahan (tandatangan, penerbit, khalayak, tarikh luput) daripada
  pemberian kebenaran (skop), dan buktikan bahawa pengepala yang dipetakan tidak pernah memberikan akses.
- Pulangkan `403 insufficient_scope` cabaran, kemudian jalankan peningkatan tahap akses yang terhad, yang
  meminta gabungan skop dan mengendalikan pengguna yang enggan.
- Bawa `traceparent`, `tracestate`dan `baggage` W3C merentasi lompatan MCP ke
  pembekal hiliran, dan gugurkan maklumat sensitif sepanjang perjalanan.
- Cuba semula operasi tulis yang responsnya hilang dengan ID permintaan baharu dan kunci operasi yang sama,
  supaya operasi tulis itu hanya berlaku sekali.

## Prasyarat

Lengkapkan [Salam MCP yang dilindungi OAuth](../mcp-oauth2-demo/README.md),
[Halakan permintaan alat MCP](../mcp-routing/README.md), dan
[Permintaan tanpa keadaan dan pemegang eksplisit](../../03-GettingStarted/17-stateless-core/README.md).
Contoh kebenaran [CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
memperkenalkan pengepala dan semakan RFC 9207 yang menjadi asas makmal ini.

| Bahasa | Persekitaran masa jalan | SDK yang dipinkan | Arahan |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Penyelesaian Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` serta `@modelcontextprotocol/client` 2.4.0 | [Penyelesaian TypeScript](solution/typescript/README.md) |

Anda tidak memerlukan langganan awan, penyedia identiti sebenar atau
kelayakan produksi. Semuanya berjalan pada `127.0.0.1` dengan penerbit setempat yang kunci tandatangannya sengaja didedahkan kepada umum, jadi jangan gunakannya semula. Polisi Azure API Management
di penghujung pelajaran ini ialah pilihan tambahan yang belum diuji.
Pilihan tambahan ini belum diuji.

## Aliran permintaan

```mermaid
sequenceDiagram
    participant H as Host client
    participant A as Lab issuer
    participant G as Gateway
    participant S as MCP server
    participant P as Provider stub
    H->>G: tools/call get_forecast + Mcp-Method, Mcp-Name, Mcp-Param-Region, bearer token
    Note over G: 1. Authenticate the token<br/>2. Check headers against the body<br/>3. Authorize from token scopes and body
    G->>S: The same bytes, allowlisted headers only
    Note over S: Re-validate the token and re-check the scope
    S->>P: GET /forecast with the server's own credential, child traceparent, tracestate, allowlisted baggage
    P-->>S: Forecast
    S-->>H: Result (through the gateway)
    H->>G: tools/call book_slot with a forecast:read token
    G-->>H: 403 insufficient_scope, scope="slots:book"
    H->>A: Consent to forecast:read slots:book (the union)
    A-->>H: Code and iss, then a new token
    H->>G: Retry once with the new token and a new request ID
```

Setiap penyelesaian mempunyai empat bahagian yang sama:

| Bahagian | Python | TypeScript | Fungsinya |
| --- | --- | --- | --- |
| Get laluan | `gateway.py` | `src/gateway.ts` | Mengesahkan, mengesahkan identiti, memberikan kebenaran, merekodkan rentang dan meneruskan bait tepat yang disemaknya. |
| Pelayan MCP | `server.py` | `src/server.ts` | Mendedahkan `get_forecast(region)` dan `book_slot(operation_key, region, slot)`, menyemak semula skop dan memanggil pembekal. |
| Klien hos | `client.py` | `src/client.ts` | Mencerminkan pengepala, meningkatkan skop, menyebarkan konteks jejak dan mencuba semula respons yang hilang dengan selamat. |
| Penerbit makmal | `tokens.py` | `src/tokens.ts` | Mengeluarkan dan mengesahkan token HS256, serta menjalankan persetujuan olok-olok dan pertukaran kod. |

## Jalankan makmal

Daripada [`solution/python`](solution/python/README.md), pasang SDK yang dipinkan dan
jalankan klien hos. Ia memulakan pembekal, pelayan MCP dan get laluan
pada port gelung balik percuma.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

Output yang dijangka:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Output | Perkara yang ditunjukkan |
| --- | --- |
| `tools/list` | Tiada alat yang dikecualikan, jadi kedua-dua `x-mcp-header` anotasi adalah sah. |
| `same_trace` | Rentang pelayan berkongsi ID jejak hos. |
| `provider hop` | Hos menghantar `tenant=contoso,user.email=alice@example.com`. Hanya ahli yang `tenant` dibenarkan sampai kepada pembekal. |
| `step-up consent` | Token mempunyai `forecast:read`. `book_slot` Cabaran meminta `slots:book`, dan klien meminta gabungan kedua-duanya. |
| `book_slot` | Get laluan menggugurkan respons pertama selepas tempahan dibuat. Percubaan semula menggunakan ID permintaan baharu dan kunci operasi yang sama, jadi stor mengulangi tempahan itu dan bukannya membuat tempahan kedua. |

Penyelesaian TypeScript hanya mempunyai ujian. Daripada
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Semak pengepala penghalaan berbanding isi

Klien Streamable HTTP menghantar pengepala ini pada setiap POST. Get laluan boleh
membacanya tanpa menghuraikan JSON, jadi ia mesti terlebih dahulu membuktikan bahawa pengepala itu benar.

| Pengepala | Sumber isi | Wajib pada |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Setiap permintaan |
| `Mcp-Method` | `method` | Setiap permintaan |
| `Mcp-Name` | `params.name` | `tools/call` dan `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

Kaedah yang tidak menyatakan apa-apa, seperti `tools/list` atau `server/discover`, tidak mempunyai
`Mcp-Name`, lalu get laluan menerimanya:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Mulakan dengan permintaan yang sah dan ubah satu perkara; get laluan akan menolaknya
sebelum meneruskan apa-apa. Ini ialah kes negatif yang sama seperti yang
[dihantar oleh contoh keselamatan 2.x](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
kepada pelayannya:

| Perubahan pada permintaan yang sah | Hasil | Ujian Python |
| --- | --- | --- |
| Buang `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Hantar `Mcp-Method: tools/list` dengan `tools/call` isi | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Hantar `tools/call` tanpa `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Hantar `resources/read` dengan `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Buang `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Hantar `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` dengan `data.supported` | `test_older_protocol_version_rejected_400_32022` |

Permintaan sah `tools/list` di atas, tanpa `Mcp-Name`, ialah
`test_tools_list_without_mcp_name_passes`.

Untuk `resources/read`, `Mcp-Name` membawa URI, contohnya
`Mcp-Name: forecast://regions`. Nilai yang tidak boleh dihantar sebagai ASCII biasa menggunakan
penanda `=?base64?...?=` , dan get laluan menyahkodkannya sebelum membuat perbandingan.

Get laluan menjalankan semakannya mengikut susunan tetap, dan setiap kegagalan menghentikan
permintaan sebelum apa-apa diteruskan:

1. Tolak pelayar `Origin` (403), isi bukan JSON (415), atau isi yang melebihi
   64 KB (413).
2. Sahkan token pembawa (401).
3. Huraikan satu permintaan JSON-RPC (`-32700` atau `-32600`).
4. Tolak pengepala penghalaan berulang, `MCP-Protocol-Version`
   (`-32020`)yang tiada, atau versi yang tidak disokong oleh get laluan (`-32022`).
5. Semak `Mcp-Method` dan `Mcp-Name` berdasarkan isi (`-32020`).
6. Cari alat atau kaedah dalam polisi get laluan. Apa-apa yang tidak disenaraikan akan
   403 `access_denied`.
7. Semak setiap pengepala `Mcp-Param-*` berdasarkan argumen alat (`-32020`).
8. Semak skop (403 `insufficient_scope`).
9. Rekodkan rentang get laluan dan teruskan bait yang telah disahkan.

Pengepala yang tidak sepadan dengan isi akan mendapat HTTP 400 dan ralat JSON-RPC,
contohnya:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Cerminkan argumen bukan rahsia dengan `Mcp-Param-Region`

Pelayan boleh meminta klien menyalin argumen alat ke dalam `Mcp-Param-{Name}`
pengepala. Wilayah ramalan bukan rahsia, jadi pelayan Python menganotasinya:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` kemudian memulangkan skema sifat ini, dan klien menghantar
`Mcp-Param-Region: north` pada setiap panggilan:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

Spesifikasi menganggap anotasi tidak sah jika nilainya kosong, bukan
token RFC 9110, atau berulang dengan anotasi lain tanpa mengira huruf besar atau kecil. Anotasi itu
juga tidak sah pada `number`, `object`, atau parameter `array` , atau pada sifat
yang dicapai melalui `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
atau `$ref`. Klien mesti menggugurkan alat dengan anotasi tidak sah daripada
senarai alat mereka. SDK Python bertindak lebih tegas dan enggan mendaftarkan alat tersebut.

> [!IMPORTANT]
> Proksi, pengimbang beban dan log boleh melihat nilai pengepala. Jangan sekali-kali menganotasi
> kata laluan, kunci API, token atau data peribadi. Spesifikasi menyatakan pelayan
> **SEPATUTNYA TIDAK** berbuat demikian.

Get laluan juga meneruskan pengepala `Mcp-Param-*` yang tidak dikenalinya, seperti yang dikehendaki oleh
spesifikasi, tetapi pengepala itu tidak pernah mengubah keputusan polisi.

## Sahkan identiti, kemudian berikan kebenaran berdasarkan isi

Get laluan menjalankan dua semakan berasingan, dan ujian meliputi setiap kegagalan secara
berasingan.

**Pengesahan identiti** menjawab soalan "Siapa yang membuat panggilan?" Get laluan mengesahkan
tandatangan, `iss`, `aud`dan `exp`. Token daripada penerbit lain gagal walaupun
token itu membawa setiap skop, dan token yang dikeluarkan untuk sumber lain gagal
kerana khalayak mestilah URL get laluan ini. Kedua-duanya mendapat 401 `invalid_token`.
Permintaan tanpa token mendapat 401 tanpa kod ralat, berserta `scope` dan
`resource_metadata` supaya klien tahu tempat untuk bermula:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**Pemberian kebenaran** menjawab soalan "Bolehkah pemanggil ini melakukan perkara yang diminta oleh isi?" Get laluan
membaca nama alat daripada isi (selepas mengesahkan bahawa pengepala sepadan dengannya) dan
mencari skop yang diperlukan. `slots:admin` membayangkan `slots:book`, kerana
pelayan mesti mengambil kira hierarki skop. Skop yang tiada akan menghasilkan satu
cabaran yang menyenaraikan setiap skop yang diperlukan oleh operasi:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Pengepala yang dipetakan tidak pernah memberikan kebenaran. Permintaan yang pengepalanya menyatakan
`get_forecast` sedangkan isi memanggil `book_slot` gagal dalam semakan pengepala sebelum
sebarang logik skop dijalankan. Identiti pemanggil hanya datang daripada tuntutan `sub`
token. Get laluan mengabaikan `clientInfo` dan hanya meneruskan pengepala yang dibenarkan
, jadi pengepala seperti `X-User: admin` tidak pernah sampai kepada pelayan.

Pelayan MCP mengesahkan semula token yang sama dan menyemak semula skop, jadi permintaan
yang memintas get laluan tetap tidak dapat melakukan lebih daripada yang dibenarkan oleh tokennya. Apabila
pelayan memanggil pembekal, ia menggunakan kelayakannya sendiri, bukan token pengguna.

## Tingkatkan akses apabila skop tiada

Apabila hos mendapat `403 insufficient_scope`, ia akan:

1. Membaca `scope` daripada cabaran.
2. Meminta gabungan skop yang dimintanya sebelum ini dengan skop yang dicabar.
   Dalam Python, `union_scopes()` daripada `mcp.client.auth.utils` melakukan perkara ini.
3. Menjalankan persetujuan. Penerbit makmal memanggil panggil balik persetujuan yang boleh ditetapkan oleh ujian
   untuk meluluskan, menolak atau memberikan hanya sebahagian skop.
4. Mengesahkan `iss` dalam respons kebenaran terhadap penerbit yang direkodkan
   sebelum ia menebus kod (RFC 9207).
5. Cuba semula permintaan asal sekali dengan token baharu dan ID permintaan baharu.

Klien membenarkan satu peningkatan kebenaran bagi setiap pelayan dan operasi. Jika pengguna
menolak, klien menimbulkan `StepUpDeclined`, mengekalkan token sedia ada dan
tidak meminta lagi untuk operasi itu. Panggilan yang telah dibenarkan oleh token lama
terus berfungsi. Jika penerbit hanya memberikan sebahagian skop, percubaan semula
gagal sekali lagi dan klien berhenti tanpa mengulangi cubaan.

> [!NOTE]
> Penerbit makmal ini tidak mempunyai pengalihan penyemak imbas, PKCE, penemuan atau pendaftaran klien.
> Ia hanya menunjukkan logik persetujuan, gabungan `iss`dan percubaan semula. Gunakan
> contoh kebenaran [CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
> atau pembekal identiti sebenar untuk aliran kod kebenaran yang lengkap.

## Kekalkan jejak merentasi lompatan MCP

Hos meletakkan konteks jejak W3C dalam `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Setiap lompatan memulakan span anak dengan ID jejak yang sama dan ID span baharu:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Span gerbang dan pelayan ialah adik-beradik kerana gerbang memajukan
isi tanpa perubahan, jadi `_meta.traceparent` masih merujuk span hos. Untuk menjadikan
gerbang sebagai induk pelayan, gerbang perlu menulis semula isi yang baru sahaja
disahkannya.

Pada lompatan pembekal, pelayan menghantar jejak dalam pengepala HTTP standard. Ia
memajukan `tracestate` hanya apabila `traceparent` diuraikan, dan hanya mengekalkan kunci bagasi yang dibenarkan
Ia membuang sifat ahli yang dipisahkan dengan koma bertitik
kerana senarai kebenaran kunci tidak membenarkan sifat tersebut. Ini menggugurkan
`user.email` kedua-duanya sebagai ahli berasingan dan sebagai sifat pada `tenant`. Medan
`traceparent` yang cacat format tidak menyebabkan panggilan gagal. Pelayan memulakan jejak baharu dan menggugurkan
`tracestate`, seperti yang dikehendaki oleh W3C Trace Context.

## Cuba semula respons yang hilang tanpa kesan sampingan kedua

Pada 2026-07-28, strim respons yang rosak menyebabkan permintaan yang sedang berlangsung hilang. Tiada
main semula `Last-Event-ID` Klien mesti menghantar permintaan itu sekali lagi dengan
ID permintaan, jadi aplikasi anda mesti memastikan percubaan semula selamat.

Gerbang ujian memajukan panggilan `book_slot` , membenarkan tempahan dibuat, lalu
mengembalikan strim peristiwa kosong. Klien tidak menerima respons lalu menimbulkan
`ResponseLost`. Kemudian ia menghantar hujah yang sama, termasuk
`operation_key`, menggunakan ID JSON-RPC baharu. Stor tempahan menggunakan pemanggil
dan kunci operasi sebagai kunci, jadi ia mengembalikan tempahan pertama dengan `replayed: true`
dan bukannya membuat tempahan sekali lagi. Ujian sepadan menunjukkan bahawa kunci baharu akan membuat tempahan
dua kali, manakala ujian lain menunjukkan penggunaan semula kunci dengan hujah berbeza akan gagal.

> [!TIP]
> Jana kunci operasi sekali bagi setiap niat pengguna, sebelum percubaan
> pertama, dan gunakan semula kunci itu bagi setiap percubaan semula untuk niat tersebut.

## Keperluan normatif dan amalan makmal

| Peraturan | Tahap | Sumber | Bukti makmal |
| --- | --- | --- | --- |
| Hantar `Mcp-Method` pada setiap permintaan dan `Mcp-Name` pada `tools/call`, `resources/read`, serta `prompts/get` | WAJIB | [Pengepala permintaan standard](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Ujian penghalaan |
| Tolak pengepala penghalaan yang tiada atau tidak sepadan dengan kod 400 dan `-32020` | MESTI | [Pengesahan pelayan](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Ujian penghalaan |
| Perantara yang bergantung pada pengepala cerminan menolak versi yang tiada atau lebih lama | SEPATUTNYA | [Pengesahan pelayan](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Ujian versi |
| Pelayan boleh menganotasi parameter; klien mencerminkannya dan menggugurkan alat dengan anotasi tidak sah | BOLEH / MESTI | [Pengepala tersuai daripada parameter alat](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` ujian |
| Jangan anotasikan parameter sensitif | TIDAK SEPATUTNYA | [Alat: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` ialah satu-satunya nilai yang dianotasi |
| Sahkan nilai pengepala terhadap isi; majukan pengepala yang tidak dikenali `Mcp-Param-*` pengepala | MESTI | [Tingkah laku pelayan untuk pengepala tersuai](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` ujian |
| Sahkan pengepala `Origin` dan tolak nilai yang tidak sah dengan kod 403 | MESTI | [Pertimbangan keselamatan dan titik akhir](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Ujian Origin |
| Sahkan audiens token; pulangkan kod 401 untuk token yang tidak sah atau telah tamat tempoh | MESTI | [Pengendalian token](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Ujian pengesahan |
| Jangan hantarkan token klien kepada API huluan | TIDAK BOLEH | [Pertimbangan keselamatan](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Ujian kelayakan pembekal |
| Pulangkan kod 403 dengan `insufficient_scope`, `scope`dan `resource_metadata`, dengan menyenaraikan semua skop yang diperlukan dalam satu cabaran | SEPATUTNYA | [Ralat skop tidak mencukupi semasa masa jalan](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Ujian skop |
| Ambil kira hierarki skop | MESTI | [Aliran kebenaran tambahan](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` ujian |
| Minta gabungan skop, cuba semula paling banyak beberapa kali dan jejak percubaan | SEPATUTNYA | [Aliran kebenaran tambahan](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Ujian kebenaran tambahan |
| Sahkan `iss` yang hadir sebelum menebus kod | MESTI | [Pengesahan respons kebenaran](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | Ujian RFC 9207 |
| Apabila hadir, `traceparent`, `tracestate`dan `baggage` mengikut format W3C | MESTI | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Ujian jejak |
| Keluarkan semula permintaan daripada strim yang rosak dengan ID permintaan baharu | MESTI | [Item 9 changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Ujian respons yang digugurkan |
| Tolak alat yang tidak diketahui, benarkan pengepala yang dimajukan, tapis bagasi, gunakan kunci operasi | Amalan | Makmal ini | Semua kumpulan ujian |

## Petakan semakan kepada Azure API Management (pilihan)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) menggambarkan semakan yang sama sebagai dasar Azure API
Management, mengikut
[Konfigurasikan sempadan APIM](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
Ia menggunakan `validate-jwt` untuk pengesahan, menghuraikan isi dengan
`preserveContent: true`, membandingkan `Mcp-Method`, `Mcp-Name`dan
`Mcp-Param-Region` dengan isi, menyemak skop daripada token yang disahkan dan
memajukan permintaan dengan `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` ialah pilihan elektif yang belum diuji. Ia tidak digunakan atau dijalankan. Uji
> dalam tika API Management bukan pengeluaran sebelum bergantung padanya. Ujian
> Python dan TypeScript ialah tingkah laku rujukan.

## Perbezaan SDK yang akan anda perhatikan

- **Anotasi tidak sah:** Python menimbulkan `InvalidSignature` apabila anda mendaftarkan
  alat itu. TypeScript 2.4.0 merekodkan amaran dan tetap mendaftarkannya, jadi
  ujian TypeScript menyemak pengimbas anotasi gerbang itu sendiri.
- **Semakan penghalaan:** Python `classify_inbound_request()` menyemak `Mcp-Name`.
  SDK TypeScript mengekalkan semakan kehadiran dan nama secara dalaman, jadi
  `src/gateway.ts` melaksanakannya sendiri.
- **Cabaran token tiada:** Kedua-dua gerbang makmal tidak menghantar kod ralat apabila
  token tiada, seperti yang disarankan oleh seksyen 3.1 RFC 6750. SDK TypeScript
  itu sendiri `requireBearerAuth` menambah `invalid_token`.
- **Topologi:** Python menjalankan gerbang, pelayan dan pembekal sebagai tiga pendengar
  gelung balik. TypeScript hanya menjalankan gerbang pada gelung balik dan memanggil
  pelayan serta pembekal dalam proses.

## Sahkan tingkah laku

Python mempunyai 44 ujian dalam `test_gateway.py`, manakala TypeScript mempunyai 27 ujian dalam
`test/gateway.test.ts`. Ujian ini luar talian dan menggunakan port gelung balik sementara.

| Kriteria | Ujian Python | Ujian TypeScript |
| --- | --- | --- |
| Permintaan sah tanpa `Mcp-Name` berjaya | `test_tools_list_without_mcp_name_passes` | "senarai tools/tanpa Mcp-Name berjaya" |
| `Mcp-Name` ialah URI pada `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Belum dipindahkan |
| Yang tiada atau tidak sepadan `Mcp-Method` menghasilkan kod 400 dan `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | "Mcp-Method yang tiada ditolak dengan kod 400 dan -32020", "Mcp-Method yang tidak sepadan dengan isi ditolak" |
| Yang tiada atau tidak sepadan `Mcp-Name` ditolak dan tidak dimajukan | `test_missing_mcp_name_on_tools_call_rejected` | "Mcp-Name yang tidak sepadan dengan isi ditolak dan tidak dimajukan", "panggilan tools/tanpa Mcp-Name ditolak dan tidak dimajukan" |
| Versi protokol disemak | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | "versi protokol yang tiada menghasilkan -32020 dan versi yang lebih lama menghasilkan -32022" |
| Pengepala berulang, `Origin`, dan GET ditolak | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | "pengepala penghalaan berulang ditolak" |
| Anotasi `Mcp-Param-Region` yang sah dicerminkan dan disahkan | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | "skema yang disenaraikan membawa x-mcp-header dan klien SDK mencerminkannya" |
| Anotasi tidak sah ditolak | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | "anotasi x-mcp-header yang sah dan tidak sah" |
| Ketidakpadanan pengepala/isi atau pengepala yang tiada `Mcp-Param` ditolak | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | "pengepala Region yang tidak sepadan dengan isi ditolak dan tidak dimajukan", "pengepala Region yang tiada ditolak" |
| Pengepala `Mcp-Param` yang tidak dikenali dimajukan dan tidak memberikan sebarang kebenaran | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Belum dipindahkan |
| Pengesahan: token, penerbit, audiens, tamat tempoh atau tandatangan tiada | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | "token yang tiada mendapat kod 401 dengan metadata sumber dan tiada kod ralat", "token daripada penerbit yang salah mendapat kod 401 walaupun mempunyai setiap skop", "token untuk sumber lain mendapat kod 401", "token yang telah tamat tempoh mendapat kod 401" |
| Kebenaran: skop, diasingkan daripada penerbit | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | "skop yang tiada mendapat kod 403 insufficient_scope dengan skop yang perlu diminta" |
| Pengepala yang diproyeksikan dan `clientInfo` tidak memberikan kebenaran | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | "pengepala yang diproyeksikan tidak memberikan kebenaran: pengepala menyatakan satu alat yang dibenarkan, isi menyatakan alat lain", "identiti ditentukan daripada token, bukan clientInfo atau pengepala" |
| Pelayan menyemak semula skop | `test_server_rechecks_scope_when_gateway_bypassed` | "pelayan menyemak semula skop apabila gerbang dipintas" |
| Kebenaran tambahan: cabaran, persetujuan, gabungan, satu percubaan semula | `test_step_up_challenge_consent_union_and_single_retry` | "cabaran, persetujuan, gabungan skop dan satu percubaan semula" |
| Penolakan kebenaran tambahan mengekalkan akses sedia ada dan tidak mengulangi cubaan | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | "penolakan mengekalkan akses sedia ada dan tidak mengulangi cubaan" |
| Percubaan semula kebenaran tambahan dihadkan | `test_step_up_bounded_when_issuer_grants_subset` | "percubaan semula dihadkan apabila penerbit hanya memberikan sebahagian skop" |
| RFC 9207 `iss` disemak sebelum pertukaran kod | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | "RFC 9207: iss yang salah atau tiada menghentikan proses sebelum pertukaran token" |
| ID jejak yang sama dan pautan induk yang betul kepada pembekal | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | "ID jejak yang sama, ID span baharu, tracestate dikekalkan, bagasi sensitif digugurkan" |
| `tracestate` dikekalkan, bagasi sensitif digugurkan, token pengguna tidak dimajukan | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | "ID jejak yang sama, ID span baharu, tracestate dikekalkan, bagasi sensitif digugurkan" |
| Medan `traceparent` yang cacat format memulakan jejak baharu | `test_malformed_traceparent_starts_new_trace_not_rejected` | "traceparent yang cacat format memulakan jejak baharu dan bukannya menyebabkan panggilan gagal" |
| Respons digugurkan: ID baharu, kunci sama, satu kesan sampingan, tiada `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | "ID permintaan baharu, kunci operasi sama, satu tempahan" |
| Respons yang hilang tanpa percubaan semula yang tinggal menghasilkan `ResponseLost` | `test_fresh_key_retry_would_double_book` | "respons yang hilang dipaparkan sebagai ResponseLost apabila percubaan semula habis" |
| Kunci baharu menyebabkan tempahan dibuat dua kali, manakala kunci yang digunakan semula dengan argumen baharu gagal | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Belum dipindahkan |
| Output demo yang didokumenkan sepadan | `test_documented_demo_output` | Tidak berkenaan |

## Perkara yang tidak diliputi oleh makmal ini

- Penyedia identiti sebenar, ubah hala pelayar, PKCE, pelayan keizinan
  penemuan, pendaftaran klien dan token penyegaran.
- SDK dan pengeksport OpenTelemetry. Makmal ini merekodkan span dalam memori supaya ujian
  boleh membuat penegasan terhadapnya.
- Penyimpanan cache respons di get laluan. Semak setiap hasil `cacheScope` sebelum
  cache perantara bersama menyimpannya.
- Sambungan Tasks, pengehad kadar dan pengurusan kunci untuk produksi.

## Asal-usul sumber

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, dan
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (menolak yang tidak sah `x-mcp-header` semasa pendaftaran) dan
  `src/mcp/client/auth/utils.py` (`union_scopes` dan
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) dan
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- Corak makmal ini mengikuti `02-Security/samples/cimd-dcr-auth` dalam
  repositori ini, tanpa mengubahnya.
- [Pengangkutan HTTP boleh strim](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Keizinan](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  dan [log perubahan 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), dan
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Kembali ke pelajaran [Topik Lanjutan](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->