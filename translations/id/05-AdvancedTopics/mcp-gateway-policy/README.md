# Kebijakan gateway: otorisasi permintaan yang benar-benar diteruskan oleh gateway

> Pelajaran ini menargetkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Banyak penerapan MCP menempatkan gateway di depan server. Gateway merutekan,
membatasi laju, dan mengotorisasi lalu lintas, sering kali tanpa mengurai JSON. Sejak
2026-07-28, klien HTTP menyalin metode JSON-RPC, nama tool atau resource,
serta argumen tool tertentu ke dalam header HTTP agar gateway dapat melakukan ini
dengan biaya rendah. Header tersebut adalah klaim dari klien, bukan fakta. Dalam lab ini,
Anda membuat gateway yang membuktikan bahwa header cocok dengan isi body, mengautentikasi
token, lalu mengotorisasi berdasarkan token dan body yang diteruskannya, bukan hanya berdasarkan
header.

Bayangkan meja depan gedung perkantoran. Stiker pengunjung Anda bertuliskan "Lantai 3,
bertemu Sam." Petugas keamanan memeriksa apakah stiker cocok dengan pemesanan di
buku tamu, memeriksa kartu identitas Anda, lalu memutuskan berdasarkan pemesanan dan kartu
identitas tersebut. Stiker yang tidak cocok dengan pemesanan membuat Anda kembali ke resepsionis,
dan stiker saja tidak pernah dapat membuka pintu.

## Tujuan pembelajaran

- Periksa `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, dan `Mcp-Param-*`
  terhadap body JSON-RPC, lalu tolak ketidakcocokan dengan HTTP 400 dan `-32020`.
- Anotasikan argumen tool yang bukan rahasia dengan `x-mcp-header`, dan kenali
  anotasi yang dilarang oleh spesifikasi.
- Pisahkan autentikasi (tanda tangan, penerbit, audiens, masa berlaku) dari
  otorisasi (cakupan), dan buktikan bahwa header yang diproyeksikan tidak pernah memberikan akses.
- Kembalikan sebuah `403 insufficient_scope` tantangan, lalu jalankan peningkatan akses bertahap yang dibatasi, yang
  meminta gabungan cakupan dan menangani pengguna yang menolak.
- Teruskan `traceparent`, `tracestate`, dan `baggage` konteks W3C melintasi hop MCP ke
  penyedia hilir, dan singkirkan data sensitif di sepanjang jalan.
- Coba lagi operasi tulis yang responsnya hilang dengan ID permintaan baru dan kunci operasi yang sama,
  agar operasi tulis hanya terjadi sekali.

## Prasyarat

Selesaikan [Sapaan MCP yang dilindungi OAuth](../mcp-oauth2-demo/README.md),
[Merutekan permintaan tool MCP](../mcp-routing/README.md), dan
[Permintaan tanpa status dan handle eksplisit](../../03-GettingStarted/17-stateless-core/README.md).
Contoh otorisasi [CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
memperkenalkan pemeriksaan header dan RFC 9207 yang menjadi dasar lab ini.

| Bahasa | Runtime | SDK yang dipatok versinya | Petunjuk |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solusi Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` dan `@modelcontextprotocol/client` 2.4.0 | [Solusi TypeScript](solution/typescript/README.md) |

Anda tidak memerlukan langganan cloud, penyedia identitas sungguhan, ataupun
kredensial produksi. Semuanya berjalan `127.0.0.1` dengan penerbit lokal yang kunci penandatangannya
sengaja bersifat publik, jadi jangan pernah gunakan kembali. Kebijakan Azure API Management
di akhir pelajaran ini adalah materi pilihan yang belum diuji.

## Alur permintaan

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

Setiap solusi memiliki empat bagian yang sama:

| Bagian | Python | TypeScript | Fungsinya |
| --- | --- | --- | --- |
| Gateway | `gateway.py` | `src/gateway.ts` | Memvalidasi, mengautentikasi, mengotorisasi, mencatat span, dan meneruskan byte persis yang diperiksanya. |
| Server MCP | `server.py` | `src/server.ts` | Mengekspos `get_forecast(region)` dan `book_slot(operation_key, region, slot)`, memeriksa ulang cakupan, dan memanggil penyedia. |
| Klien host | `client.py` | `src/client.ts` | Mencerminkan header, meningkatkan cakupan, meneruskan konteks trace, dan mencoba ulang respons yang hilang dengan aman. |
| Penerbit lab | `tokens.py` | `src/tokens.ts` | Menerbitkan dan memverifikasi token HS256, serta menjalankan simulasi persetujuan dan pertukaran kode. |

## Jalankan lab

Dari [`solution/python`](solution/python/README.md), instal SDK yang versinya dipatok dan
jalankan klien host. Klien ini memulai penyedia, server MCP, dan gateway
pada port loopback bebas.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

Keluaran yang diharapkan:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Keluaran | Yang ditunjukkan |
| --- | --- |
| `tools/list` | Tidak ada tool yang dikecualikan, jadi kedua `x-mcp-header` anotasi tersebut valid. |
| `same_trace` | Span server berbagi ID trace milik host. |
| `provider hop` | Host mengirim `tenant=contoso,user.email=alice@example.com`. Hanya anggota yang diizinkan `tenant` yang mencapai penyedia. |
| `step-up consent` | Token memiliki `forecast:read`. Tantangan `book_slot` meminta `slots:book`, dan klien meminta gabungan keduanya. |
| `book_slot` | Gateway membuang respons pertama setelah pemesanan berhasil dibuat. Percobaan ulang menggunakan ID permintaan baru dan kunci operasi yang sama, sehingga penyimpanan memutar ulang pemesanan itu alih-alih membuat pemesanan kedua. |

Solusi TypeScript hanya berisi pengujian. Dari
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Cocokkan header perutean dengan body

Klien Streamable HTTP mengirim header berikut pada setiap POST. Gateway dapat
membacanya tanpa mengurai JSON, jadi gateway harus terlebih dahulu membuktikan bahwa header itu benar.

| Header | Sumber body | Wajib pada |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Setiap permintaan |
| `Mcp-Method` | `method` | Setiap permintaan |
| `Mcp-Name` | `params.name` | `tools/call` dan `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

Metode yang tidak menyebutkan apa pun, seperti `tools/list` atau `server/discover`, tidak memiliki
`Mcp-Name`, dan gateway menerimanya:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Mulai dari permintaan yang valid, ubah satu hal, dan gateway akan menolaknya
sebelum meneruskan apa pun. Ini adalah kasus negatif yang sama dengan yang
[dikirim contoh keamanan 2.x](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
ke servernya:

| Perubahan pada permintaan yang valid | Hasil | Pengujian Python |
| --- | --- | --- |
| Hapus `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Kirim `Mcp-Method: tools/list` dengan `tools/call` body | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Kirim `tools/call` tanpa `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Kirim `resources/read` dengan `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Hapus `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Kirim `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` dengan `data.supported` | `test_older_protocol_version_rejected_400_32022` |

Permintaan valid `tools/list` di atas, tanpa `Mcp-Name`, adalah
`test_tools_list_without_mcp_name_passes`.

Untuk `resources/read`, `Mcp-Name` membawa URI, misalnya
`Mcp-Name: forecast://regions`. Nilai yang tidak dapat dikirim sebagai ASCII biasa menggunakan
penanda `=?base64?...?=` , lalu gateway mendekodenya sebelum membandingkan.

Gateway menjalankan pemeriksaannya dalam urutan tetap, dan setiap kegagalan menghentikan
permintaan sebelum apa pun diteruskan:

1. Tolak permintaan dari browser `Origin` (403), body non-JSON (415), atau body yang ukurannya melebihi
   64 KB (413).
2. Autentikasi token bearer (401).
3. Urai satu permintaan JSON-RPC (`-32700` atau `-32600`).
4. Tolak header perutean yang berulang, `MCP-Protocol-Version`
   (`-32020`)yang tidak ada, atau versi yang tidak didukung gateway (`-32022`).
5. Periksa `Mcp-Method` dan `Mcp-Name` terhadap body (`-32020`).
6. Cari tool atau metode dalam kebijakan gateway. Apa pun yang tidak tercantum akan
   403 `access_denied`.
7. Periksa setiap header `Mcp-Param-*` terhadap argumen tool (`-32020`).
8. Periksa cakupan (403 `insufficient_scope`).
9. Catat span gateway dan teruskan byte yang telah divalidasi.

Header yang tidak cocok dengan body menghasilkan HTTP 400 dan galat JSON-RPC,
misalnya:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Cerminkan argumen yang bukan rahasia dengan `Mcp-Param-Region`

Server dapat meminta klien menyalin argumen tool ke dalam sebuah `Mcp-Param-{Name}`
header. Wilayah prakiraan bukan rahasia, jadi server Python menganotasinya:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` lalu mengembalikan skema properti ini, dan klien mengirim
`Mcp-Param-Region: north` pada setiap pemanggilan:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

Spesifikasi menyatakan anotasi tidak valid jika nilainya kosong, bukan
token RFC 9110, atau sama dengan anotasi lain tanpa membedakan huruf besar-kecil. Anotasi juga
tidak valid pada `number`, `object`, atau `array` parameter, ataupun properti
yang dicapai melalui `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
atau `$ref`. Klien harus menghapus tool dengan anotasi tidak valid dari daftar tool mereka.
SDK Python melangkah lebih jauh dan menolak mendaftarkan tool tersebut.

> [!IMPORTANT]
> Proksi, penyeimbang beban, dan log dapat melihat nilai header. Jangan pernah menganotasi
> kata sandi, kunci API, token, atau data pribadi. Spesifikasi menyatakan bahwa server
> **SEBAIKNYA TIDAK** melakukan ini.

Gateway juga meneruskan header `Mcp-Param-*` yang tidak dikenalnya, sebagaimana diwajibkan oleh
spesifikasi, tetapi header tersebut tidak pernah mengubah keputusan kebijakan.

## Autentikasi, lalu otorisasi berdasarkan body

Gateway menjalankan dua pemeriksaan terpisah, dan sebuah pengujian mencakup masing-masing kegagalan
secara tersendiri.

**Autentikasi** menjawab "Siapa yang menelepon?" Gateway memverifikasi
tanda tangan, `iss`, `aud`, dan `exp`. Token dari penerbit lain gagal bahkan
jika token tersebut membawa semua cakupan, dan token yang diterbitkan untuk resource lain gagal
karena audiens harus berupa URL gateway ini. Keduanya menghasilkan 401 `invalid_token`.
Permintaan tanpa token menghasilkan 401 tanpa kode galat, serta `scope` dan
`resource_metadata` agar klien tahu harus memulai dari mana:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**Otorisasi** menjawab "Apakah pemanggil ini boleh melakukan apa yang diminta body?" Gateway
membaca nama tool dari body (setelah memastikan header cocok dengannya) dan
mencari cakupan yang diperlukan. `slots:admin` menyiratkan `slots:book`, karena
server harus memperhitungkan hierarki cakupan. Cakupan yang tidak ada menghasilkan satu
tantangan yang mencantumkan semua cakupan yang diperlukan oleh operasi:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Header yang diproyeksikan tidak pernah memberikan otorisasi. Permintaan yang headernya menyebut
`get_forecast` sementara body memanggil `book_slot` gagal dalam pemeriksaan header sebelum
logika cakupan apa pun dijalankan. Identitas pemanggil hanya berasal dari klaim `sub`
token. Gateway mengabaikan `clientInfo` dan hanya meneruskan header yang diizinkan, sehingga header seperti
tidak pernah sampai ke server. `X-User: admin` demikian

Server MCP memvalidasi ulang token yang sama dan memeriksa ulang cakupan, sehingga permintaan
yang melewati gateway pun tetap tidak dapat melakukan lebih dari yang diizinkan tokennya. Saat
server memanggil penyedia, server menggunakan kredensialnya sendiri, bukan token pengguna.

## Tingkatkan akses saat cakupan tidak tersedia

Saat host menerima `403 insufficient_scope`, host akan:

1. Membaca `scope` dari tantangan.
2. Meminta gabungan cakupan yang dimintanya sebelumnya dan cakupan yang ada dalam
   tantangan. Dalam Python, `union_scopes()` dari `mcp.client.auth.utils` melakukan ini.
3. Menjalankan persetujuan. Penerbit lab memanggil callback persetujuan yang dapat diatur oleh pengujian
   untuk menyetujui, menolak, atau hanya memberikan sebagian cakupan.
4. Memvalidasi `iss` dalam respons otorisasi terhadap penerbit yang tercatat
   sebelum menukarkan kode (RFC 9207).
5. Mencoba ulang permintaan awal sekali dengan token baru dan ID permintaan baru.

Klien mengizinkan satu peningkatan akses untuk setiap server dan operasi. Jika pengguna
menolak, klien menampilkan `StepUpDeclined`, mempertahankan token yang ada, dan
tidak meminta persetujuan lagi untuk operasi tersebut. Panggilan yang sebelumnya diizinkan oleh token lama
tetap berfungsi. Jika penerbit hanya memberikan sebagian cakupan, percobaan ulang
gagal lagi dan klien berhenti, bukan mengulang tanpa henti.

> [!NOTE]
> Penerbit lab tidak memiliki pengalihan browser, PKCE, discovery, atau pendaftaran
> klien. Lab ini hanya menampilkan logika persetujuan, gabungan cakupan, `iss`, dan percobaan ulang. Gunakan
> contoh otorisasi [CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
> atau penyedia identitas sungguhan untuk alur kode otorisasi lengkap.

## Meneruskan trace melewati hop MCP

Host menyertakan konteks trace W3C di dalam `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Setiap hop memulai span anak dengan ID trace yang sama dan ID span baru:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Span gateway dan server adalah saudara karena gateway meneruskan
body tanpa perubahan, sehingga `_meta.traceparent` tetap merujuk ke span host. Agar
gateway menjadi induk server, gateway harus menulis ulang body yang baru saja
divalidasinya.

Pada hop penyedia, server mengirim trace dalam header HTTP standar. Server
hanya meneruskannya `tracestate` jika `traceparent` berhasil diurai, dan hanya mempertahankan
kunci baggage yang masuk daftar izin. Server menghapus properti anggota yang dipisahkan titik koma
karena daftar izin kunci tidak mengizinkan properti tersebut. Ini menghapus
`user.email` baik sebagai anggota terpisah maupun sebagai properti pada `tenant`. Nilai
`traceparent` yang malformed tidak menyebabkan panggilan gagal. Server memulai trace baru dan menghapus
`tracestate`, sebagaimana diwajibkan oleh W3C Trace Context.

## Mencoba ulang respons yang hilang tanpa efek samping kedua

Pada 2026-07-28, aliran respons yang rusak menghilangkan permintaan yang sedang berlangsung. Tidak ada
pemutaran ulang `Last-Event-ID` . Klien harus mengirim permintaan lagi dengan
ID permintaan baru, jadi aplikasi Anda harus memastikan percobaan ulang aman.

Gateway uji meneruskan pemanggilan `book_slot` , membiarkan pemesanan tercatat, lalu
mengembalikan aliran peristiwa kosong. Klien tidak menerima respons dan menampilkan
`ResponseLost`. Klien kemudian mengirim argumen yang sama, termasuk
`operation_key`kunci yang sama, dengan ID JSON-RPC baru. Penyimpanan pemesanan menggunakan pemanggil
dan kunci operasi sebagai kunci, sehingga mengembalikan pemesanan pertama dengan `replayed: true`
alih-alih membuat pemesanan lagi. Pengujian yang cocok menunjukkan bahwa kunci baru akan membuat pemesanan
dua kali, dan pengujian lain menunjukkan bahwa penggunaan ulang kunci dengan argumen berbeda akan gagal.

> [!TIP]
> Buat kunci operasi sekali untuk setiap maksud pengguna, sebelum
> percobaan pertama, dan gunakan kembali kunci itu untuk setiap percobaan ulang atas maksud tersebut.

## Persyaratan normatif dan praktik lab

| Aturan | Tingkat | Sumber | Bukti lab |
| --- | --- | --- | --- |
| Kirim `Mcp-Method` pada setiap permintaan dan `Mcp-Name` pada `tools/call`, `resources/read`, serta `prompts/get` | WAJIB | [Header permintaan standar](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Pengujian perutean |
| Tolak header perutean yang tidak ada atau tidak cocok dengan 400 dan `-32020` | WAJIB | [Validasi server](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Pengujian perutean |
| Perantara yang mengandalkan header cerminan menolak versi yang tidak ada atau lebih lama | SEBAIKNYA | [Validasi server](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Pengujian versi |
| Server boleh memberi anotasi pada parameter; klien mencerminkan anotasi tersebut dan menghapus tool dengan anotasi tidak valid | BOLEH / WAJIB | [Header khusus dari parameter tool](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` pengujian |
| Jangan beri anotasi pada parameter sensitif | SEBAIKNYA TIDAK | [Tool: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` adalah satu-satunya nilai beranotasi |
| Validasi nilai header terhadap body; teruskan `Mcp-Param-*` header yang tidak dikenal | WAJIB | [Perilaku server untuk header khusus](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` pengujian |
| Validasi header `Origin` dan tolak nilai yang tidak valid dengan 403 | WAJIB | [Pertimbangan keamanan dan endpoint](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Pengujian Origin |
| Validasi audiens token; kembalikan 401 untuk token yang tidak valid atau kedaluwarsa | WAJIB | [Penanganan token](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Pengujian autentikasi |
| Jangan teruskan token klien ke API hulu | WAJIB TIDAK | [Pertimbangan keamanan](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Pengujian kredensial penyedia |
| Kembalikan 403 dengan `insufficient_scope`, `scope`, dan `resource_metadata`, yang mencantumkan semua cakupan yang diperlukan dalam satu tantangan | SEBAIKNYA | [Kesalahan cakupan tidak memadai saat runtime](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Pengujian cakupan |
| Perhitungkan hierarki cakupan | WAJIB | [Alur otorisasi peningkatan akses](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` pengujian |
| Minta gabungan cakupan, batasi jumlah percobaan ulang, dan catat percobaan | SEBAIKNYA | [Alur otorisasi peningkatan akses](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Pengujian peningkatan akses |
| Validasi `iss` yang ada sebelum menukarkan kode | WAJIB | [Validasi respons otorisasi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | Pengujian RFC 9207 |
| Jika ada, `traceparent`, `tracestate`, dan `baggage` ikuti format W3C | WAJIB | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Pengujian trace |
| Kirim ulang permintaan dari aliran yang rusak dengan ID permintaan baru | WAJIB | [Butir 9 changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Pengujian respons yang hilang |
| Tolak tool yang tidak dikenal, izinkan header yang diteruskan melalui daftar izin, filter baggage, gunakan kunci operasi | Praktik | Lab ini | Semua kelompok pengujian |

## Petakan pemeriksaan ke Azure API Management (opsional)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) menggambarkan pemeriksaan yang sama sebagai kebijakan Azure API
Management, mengikuti
[Konfigurasikan batas APIM](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
Kebijakan ini menggunakan `validate-jwt` untuk autentikasi, mengurai body dengan
`preserveContent: true`, membandingkan `Mcp-Method`, `Mcp-Name`, dan
`Mcp-Param-Region` dengan body, memeriksa cakupan dari token yang divalidasi, lalu
meneruskan permintaan menggunakan `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` merupakan pilihan opsional yang belum diuji. Ini tidak diterapkan atau dijalankan. Uji
> di instans API Management nonproduksi sebelum mengandalkannya. Pengujian
> Python dan TypeScript adalah perilaku acuan.

## Perbedaan SDK yang akan Anda temui

- **Anotasi tidak valid:** Python menampilkan `InvalidSignature` saat Anda mendaftarkan
  tool. TypeScript 2.4.0 mencatat peringatan dan tetap mendaftarkannya, jadi
  pengujian TypeScript memeriksa pemindai anotasi milik gateway.
- **Pemeriksaan perutean:** Python `classify_inbound_request()` memeriksa `Mcp-Name`.
  SDK TypeScript menyimpan pemeriksaan keberadaan dan nama secara internal, jadi
  `src/gateway.ts` melakukannya sendiri.
- **Tantangan token yang hilang:** Kedua gateway lab tidak mengirim kode kesalahan saat
  token tidak ada, sesuai rekomendasi RFC 6750 bagian 3.1. SDK TypeScript memiliki
  sendiri yang `requireBearerAuth` menambahkan `invalid_token`.
- **Topologi:** Python menjalankan gateway, server, dan penyedia sebagai tiga listener
  loopback. TypeScript hanya menjalankan gateway di loopback dan memanggil
  server serta penyedia di dalam proses.

## Verifikasi perilaku

Python memiliki 44 pengujian di `test_gateway.py`, sedangkan TypeScript memiliki 27 pengujian di
`test/gateway.test.ts`. Pengujian ini berjalan luring dan menggunakan port loopback sementara.

| Kriteria | Pengujian Python | Pengujian TypeScript |
| --- | --- | --- |
| Permintaan valid tanpa `Mcp-Name` berhasil | `test_tools_list_without_mcp_name_passes` | "daftar tools/tanpa Mcp-Name berhasil" |
| `Mcp-Name` adalah URI pada `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Tidak diimplementasikan |
| yang tidak ada atau tidak cocok `Mcp-Method` menghasilkan 400 dan `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | "Mcp-Method yang tidak ada ditolak dengan 400 dan -32020", "Mcp-Method yang tidak sesuai dengan body ditolak" |
| yang tidak ada atau tidak cocok `Mcp-Name` ditolak dan tidak diteruskan | `test_missing_mcp_name_on_tools_call_rejected` | "Mcp-Name yang tidak sesuai dengan body ditolak dan tidak diteruskan", "pemanggilan tools/tanpa Mcp-Name ditolak dan tidak diteruskan" |
| Versi protokol diperiksa | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | "versi protokol yang tidak ada menghasilkan -32020 dan versi yang lebih lama menghasilkan -32022" |
| Header berulang, `Origin`, dan GET ditolak | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | "header perutean yang berulang ditolak" |
| Anotasi `Mcp-Param-Region` yang valid dicerminkan dan divalidasi | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | "skema yang tercantum memuat x-mcp-header dan klien SDK mencerminkannya" |
| Anotasi yang tidak valid ditolak | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | "anotasi x-mcp-header yang valid dan tidak valid" |
| Header/yang tidak sesuai dengan body atau tidak ada `Mcp-Param` ditolak | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | "header Region yang tidak sesuai dengan body ditolak dan tidak diteruskan", "header Region yang tidak ada ditolak" |
| Header `Mcp-Param` yang tidak dikenal diteruskan dan tidak memberikan otorisasi | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Tidak diimplementasikan |
| Autentikasi: token, penerbit, audiens, masa berlaku, tanda tangan tidak ada | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | "token yang tidak ada menghasilkan 401 dengan metadata resource dan tanpa kode kesalahan", "token dari penerbit yang salah menghasilkan 401 meskipun semua cakupan tersedia", "token untuk resource lain menghasilkan 401", "token kedaluwarsa menghasilkan 401" |
| Otorisasi: cakupan, dipisahkan dari penerbit | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | "cakupan yang tidak ada menghasilkan 403 insufficient_scope dengan cakupan yang harus diminta" |
| Header proyeksi dan `clientInfo` tidak memberikan otorisasi | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | "header proyeksi tidak memberikan otorisasi: header menyebut tool yang diizinkan, sedangkan body menyebut tool lain", "identitas berasal dari token, bukan clientInfo atau header" |
| Server memeriksa ulang cakupan | `test_server_rechecks_scope_when_gateway_bypassed` | "server memeriksa ulang cakupan saat gateway dilewati" |
| Peningkatan akses: tantangan, persetujuan, gabungan, satu percobaan ulang | `test_step_up_challenge_consent_union_and_single_retry` | "tantangan, persetujuan, gabungan cakupan, dan satu percobaan ulang" |
| Penolakan peningkatan akses mempertahankan akses yang ada dan tidak mengulang tanpa henti | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | "penolakan mempertahankan akses yang ada dan tidak mengulang tanpa henti" |
| Percobaan ulang peningkatan akses dibatasi | `test_step_up_bounded_when_issuer_grants_subset` | "jumlah percobaan ulang dibatasi saat penerbit hanya memberikan sebagian cakupan" |
| RFC 9207 `iss` diperiksa sebelum pertukaran kode | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | "RFC 9207: iss yang salah atau tidak ada menghentikan proses sebelum pertukaran token" |
| ID trace yang sama dan tautan induk yang benar ke penyedia | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | "ID trace sama, ID span baru, tracestate dipertahankan, baggage sensitif dihapus" |
| `tracestate` dipertahankan, baggage sensitif dihapus, token pengguna tidak diteruskan | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | "ID trace sama, ID span baru, tracestate dipertahankan, baggage sensitif dihapus" |
| Nilai `traceparent` yang malformed memulai trace baru | `test_malformed_traceparent_starts_new_trace_not_rejected` | "traceparent yang malformed memulai trace baru alih-alih membuat panggilan gagal" |
| Respons hilang: ID baru, kunci sama, satu efek samping, tanpa `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | "ID permintaan baru, kunci operasi sama, satu pemesanan" |
| Respons yang hilang tanpa percobaan ulang tersisa memunculkan `ResponseLost` | `test_fresh_key_retry_would_double_book` | "Respons yang hilang muncul sebagai ResponseLost ketika percobaan ulang habis" |
| Kunci baru membuat dua pemesanan, dan penggunaan ulang kunci dengan argumen baru gagal | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Tidak di-porting |
| Keluaran demo yang didokumentasikan sesuai | `test_documented_demo_output` | Tidak berlaku |

## Hal yang tidak dicakup lab ini

- Penyedia identitas sungguhan, pengalihan browser, PKCE, penemuan server otorisasi
  , pendaftaran klien, dan token penyegaran.
- SDK dan exporter OpenTelemetry. Lab ini merekam span di memori agar pengujian
  dapat memeriksanya.
- Caching respons di gateway. Periksa setiap hasil terkait `cacheScope` sebelum sebuah
  perantara bersama menyimpannya dalam cache.
- Ekstensi Tasks, pembatasan laju, dan pengelolaan kunci untuk produksi.

## Asal-usul sumber

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, dan
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (menolak nilai yang tidak valid `x-mcp-header` saat pendaftaran) dan
  `src/mcp/client/auth/utils.py` (`union_scopes` dan
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) dan
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- Pola-pola lab ini mengikuti `02-Security/samples/cimd-dcr-auth` di
  repositori ini, tanpa mengubahnya.
- [Transport Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Otorisasi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  dan [catatan perubahan 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), dan
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Kembali ke pelajaran [Topik Lanjutan](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->