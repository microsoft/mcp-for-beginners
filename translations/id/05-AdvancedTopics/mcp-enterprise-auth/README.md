# Siapa yang menerbitkan token ini, dan untuk siapa?

> Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Setiap token akses menjawab dua pertanyaan: siapa yang menerbitkannya, dan untuk siapa token itu. Di
lab ini, Anda menjalankan tiga cara mendapatkan token untuk server MCP secara berdampingan,
terhadap fixture lokal. Lalu Anda membaca penerbit (`iss`), subjek
(`sub`), dan audiens (`aud`), serta menyaksikan server menolak token yang
menjawab salah satu pertanyaan itu dengan keliru.

Bayangkan gedung perkantoran. Sebuah **lencana pengunjung** merupakan delegasi pengguna: resepsionis
mencetaknya untuk satu tamu, untuk satu lantai, setelah tamu masuk. Sebuah **van pengiriman
izin masuk** adalah kredensial klien: izin ini memungkinkan kendaraan masuk, tetapi tidak ada orang di balik
nya, jadi izin itu tidak dapat membuka kantor siapa pun. Sebuah **lencana karyawan** yang diterbitkan oleh kantor pusat
adalah Otorisasi yang Dikelola Perusahaan (EMA): kantor pusat menjamin
karyawan tersebut, dan resepsionis setempat menukar surat itu dengan lencana lantai. Tidak seorang pun
menggunakan surat kantor pusat untuk membuka pintu secara langsung.

Lab ini mencakup dua ekstensi otorisasi Stabil, satu perubahan pada cara klien
menemukan metadata, dan pemeriksaan yang mencegah penyalahgunaan token:

- [Otorisasi yang Dikelola Perusahaan](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, Stabil)
- [Kredensial Klien OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, Stabil)
- [Penemuan server otorisasi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  untuk penerbit yang memiliki jalur (SEP-2351)
- [Token penyegaran](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  yang mungkin tidak diterbitkan oleh server otorisasi (SEP-2207)
- Pemeriksaan penerbit respons otorisasi
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), dan kredensial klien
  yang disimpan per penerbit

> [!IMPORTANT]
> Semua yang ada di sini adalah fixture untuk pembelajaran. Penyedia identitas, server
> otorisasi, dan server MCP merupakan objek Python yang menandatangani token menggunakan kunci
> ES256 sekali pakai dan jam tetap. Permintaan tidak pernah meninggalkan proses. Jangan salin
> fixture ini ke produksi. Gunakan penyedia identitas dan MCP SDK Anda sebagai gantinya.

## Tujuan pembelajaran

- Gambarkan ketiga alur: delegasi pengguna dengan kode otorisasi dan PKCE,
  antarmesin (M2M) dengan ekstensi kredensial klien, serta
  pertukaran pernyataan identitas menjadi token akses.
- Sebutkan penerbit, subjek, dan audiens setiap token dalam tiap alur, lalu
  jelaskan mengapa token ID, ID-JAG, dan token akses memiliki tiga audiens
  yang berbeda.
- Bandingkan identitas layanan dengan pengguna yang didelegasikan melalui penyedia identitas
  perusahaan (IdP).
- Deteksi saat server otorisasi tidak mengiklankan suatu ekstensi, lalu kembali
  ke alur inti atau gagal dengan baik.
- Susun URL metadata untuk penerbit yang memiliki jalur, dalam urutan yang diwajibkan MCP.
- Tangani server otorisasi yang tidak menerbitkan token penyegaran,
  tanpa meminta akses tambahan.
- Bedakan ketiga pemeriksaan penerbit: penerbit metadata, penerbit respons
  otorisasi, dan penerbit token akses.
- Simpan kredensial klien berdasarkan penerbit server otorisasi, dan lakukan pendaftaran dalam
  urutan yang disarankan.

## Prasyarat

Baca bagian OAuth di [keamanan MCP](../../02-Security/README.md).
[Pelajaran Entra ID](../mcp-security-entra/README.md) dan
[demo OAuth 2.0](../mcp-oauth2-demo/README.md) menampilkan tenant nyata dan server
otorisasi Spring. Lab ini tidak memerlukan keduanya.

| Bahasa | Runtime | SDK yang dipatok versinya | Instruksi |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solusi Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Tidak ada; TypeScript `6.0.3` untuk build | [Solusi TypeScript](solution/typescript/README.md) |
| HTTP | Penampil Markdown apa pun | Tidak ada | [Transkrip](#run-the-lab) |

Tidak diperlukan sumber daya cloud, akun, atau akses jaringan. Port TypeScript
menjalankan kontrak inti dengan penerbit lokal yang sama. Port ini tidak mengulangi
setiap pengujian Python; lihat README-nya.

Alokasikan waktu 60 hingga 90 menit.

## Kenali para pihak

| Pihak | Pengidentifikasi | Peran |
| --- | --- | --- |
| IdP Perusahaan | `https://idp.example.com` | Memasukkan pengguna dan menerbitkan token ID serta ID-JAG |
| Server otorisasi MCP, tenant 1 | `https://auth.example.com/tenant1` | Menerbitkan token akses untuk kedua server MCP. Penerbitnya memiliki jalur. |
| Server otorisasi MCP, tenant 2 | `https://auth.example.com/tenant2` | Hanya digunakan saat server catatan dipindahkan |
| Server MCP A | `https://mcp.example.com/notes` | Alat catatan: `list_my_notes`, `create_note`, `index_stats` |
| Server MCP B | `https://mcp.example.com/reports` | Alat laporan: `nightly_summary` |
| Pengguna | `00u-alice` (keuangan), `00u-bob` (penjualan) | Kebijakan perusahaan memberikan hak baca dan tulis kepada bagian keuangan, dan hanya baca kepada bagian penjualan |

Klien-kliennya adalah `notes-desktop` (aplikasi desktop yang digunakan pengguna untuk masuk),
`notes-agent` (agen AI yang dijamin oleh IdP perusahaan), serta dua layanan
tanpa pengguna: `notes-indexer` dan `nightly-report-bot`.

## Tiga cara mendapatkan token akses

### Delegasi pengguna dengan kode otorisasi dan PKCE

Ini adalah alur inti MCP. Alice menggunakan aplikasi desktop. Aplikasi tersebut mengarahkan perambannya
ke server otorisasi MCP dengan tantangan PKCE
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) dan sebuah `resource`
parameter ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) yang menyebutkan
server MCP. Token akses yang diterima berkaitan dengan Alice dan ditujukan untuk server tersebut saja.
server.

```mermaid
sequenceDiagram
    autonumber
    participant U as Alice in a browser
    participant C as notes-desktop
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    C->>RS: tools/call list_my_notes, no token
    RS-->>C: 401 with resource_metadata URL
    C->>RS: GET protected resource metadata (RFC 9728)
    RS-->>C: authorization_servers, scopes_supported
    C->>AS: GET authorization server metadata (SEP-2351 order)
    C->>U: Open /authorize with code_challenge (S256)<br/>and resource=https://mcp.example.com/notes
    U->>AS: Sign in and consent
    AS-->>C: Redirect with code and iss=https://auth.example.com/tenant1
    Note over C: Check iss (RFC 9207) before<br/>sending the code anywhere
    C->>AS: POST /token with code, code_verifier, resource
    AS-->>C: Access token, sub 00u-alice, aud the notes server
    C->>RS: tools/call list_my_notes with Bearer token
    RS-->>C: 200, acting for 00u-alice via notes-desktop
```

Ketika `create_note` mengembalikan `403 insufficient_scope`, aplikasi menjalankan alur
[peningkatan akses](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
dan meminta gabungan dari apa yang dimintanya sebelumnya dan apa yang disebutkan
oleh tantangan tersebut (SEP-2350). Lihat [transkrip 01](transcripts/01-user-delegation.md).

### Antarmesin dengan ekstensi kredensial klien

Tugas terjadwal tidak memiliki pengguna. Tugas itu membuktikan identitasnya sendiri dengan pernyataan klien bertanda tangan
pernyataan ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) dan menggunakan
grant `client_credentials` . Tidak ada peramban dan tidak ada layar persetujuan.

```mermaid
sequenceDiagram
    autonumber
    participant B as nightly-report-bot
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/reports
    B->>RS: tools/call nightly_summary, no token
    RS-->>B: 401 with resource_metadata URL
    B->>RS: GET protected resource metadata (RFC 9728)
    B->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>B: grant_types_supported includes client_credentials
    Note over B: Sign a client assertion<br/>iss and sub = nightly-report-bot<br/>aud = the authorization server issuer
    B->>AS: POST /token, grant_type=client_credentials<br/>client_assertion, resource, scope=reports:read
    AS-->>B: Access token, sub nightly-report-bot, no refresh token
    B->>RS: tools/call nightly_summary with Bearer token
    RS-->>B: 200, acting for nobody
```

Lihat [transkrip 02](transcripts/02-client-credentials.md). Transkrip ini juga menampilkan
`notes-indexer`, layanan kedua yang mengautentikasi dengan rahasia klien.

### Otorisasi yang dikelola perusahaan

Alice sudah masuk ke agen AI melalui IdP perusahaannya, jadi agen itu
memegang token ID-nya. Agen meminta IdP menukar token ID tersebut menjadi
Hibah JWT Pernyataan Identitas (ID-JAG) menggunakan pertukaran token
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Kemudian agen menyajikan
ID-JAG ke server otorisasi MCP dengan grant pembawa JWT. Alice tidak melihat
layar persetujuan, dan kebijakan IdP menentukan tindakan yang boleh dilakukan agen.

```mermaid
sequenceDiagram
    autonumber
    participant A as notes-agent
    participant IdP as Enterprise IdP<br/>https://idp.example.com
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    Note over A,IdP: Alice signed in to the agent with SSO.<br/>The agent holds her ID token.
    A->>RS: tools/call list_my_notes, no token
    RS-->>A: 401 with resource_metadata URL
    A->>RS: GET protected resource metadata (RFC 9728)
    A->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>A: authorization_grant_profiles_supported includes id-jag
    A->>IdP: POST /token, token exchange (RFC 8693)<br/>subject_token = ID token<br/>audience = https://auth.example.com/tenant1<br/>resource = https://mcp.example.com/notes
    Note over IdP: Enterprise policy: may Alice use<br/>this agent with this server and scope?
    IdP-->>A: ID-JAG, typ oauth-id-jag+jwt
    A->>AS: POST /token, grant_type=jwt-bearer<br/>assertion = ID-JAG
    Note over AS: Check signature, iss, aud,<br/>client_id, resource, expiry
    AS-->>A: Access token, aud the notes server, no refresh token
    A->>RS: tools/call list_my_notes with Bearer token
    RS-->>A: 200, acting for 00u-alice via notes-agent
```

Lihat [transkrip 03](transcripts/03-enterprise-managed-authorization.md). Permintaan
terakhir mengirim ID-JAG langsung ke server MCP, yang menolaknya.

## Baca penerbit dan audiens setiap token

### Penerbit dan audiens dalam pertukaran ID-JAG

Tiga token, dua penerbit, tiga audiens. Setiap token hanya berlaku di
hop berikutnya. Label-label tersebut adalah nilai klaim nyata dari fixture, dan suatu pengujian
membandingkannya dengan token yang dikirim.

```mermaid
flowchart LR
    idp(["Enterprise IdP<br/>https://idp.example.com"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/notes"])
    idt["ID token<br/>typ: jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: notes-agent-sso"]
    jag["ID-JAG<br/>typ: oauth-id-jag+jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: https://auth.example.com/tenant1<br/>resource: https://mcp.example.com/notes"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: 00u-alice<br/>aud: https://mcp.example.com/notes"]
    idp -->|"issues at SSO"| idt
    idt -->|"subject_token in token exchange at the IdP"| jag
    jag -->|"assertion in the JWT bearer grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
    jag -.->|"sent directly: 401 invalid_token"| rs
```

- Token **ID**'memiliki audiens berupa klien SSO (`notes-agent-sso`). Token ini membuktikan bahwa
  Alice masuk ke agen. Token ini tidak berguna di tempat lain.
- Token **ID-JAG**'memiliki audiens berupa penerbit server otorisasi MCP. Spesifikasi EMA
  menyatakan bahwa pertukaran token `audience` "**WAJIB** menggunakan pengenal
  penerbit Resource Authorization Server", dan `resource`, jika ditetapkan,
  "**WAJIB** menggunakan Resource Identifier MCP Server"
  ([bagian EMA 4](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- Token **akses**'memiliki audiens berupa server MCP. Server otorisasi
  "**WAJIB**" membatasinya "ke MCP Server yang diidentifikasi oleh klaim `resource` di
  ID-JAG" (bagian EMA 5.1).

Server MCP hanya menerima `at+jwt` token
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) dari server
otorisasinya sendiri, dengan server itu sebagai audiens. Karena itulah server tersebut tidak pernah menerima
ID-JAG, meskipun Alice adalah subjek keduanya.

### Penerbit dan audiens dalam kontrak kredensial klien

Dalam M2M, klien menerbitkan pernyataannya sendiri, dan sama sekali tidak ada pengguna.

```mermaid
flowchart LR
    bot(["Service client<br/>nightly-report-bot"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/reports"])
    ca["Client assertion<br/>typ: client-authentication+jwt<br/>iss: nightly-report-bot<br/>sub: nightly-report-bot<br/>aud: https://auth.example.com/tenant1"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: nightly-report-bot<br/>aud: https://mcp.example.com/reports"]
    bot -->|"signs with its own key"| ca
    ca -->|"client_assertion in the client_credentials grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
```

Ekstensi kredensial klien menyatakan bahwa klaim pernyataan berupa `iss` dan `sub` adalah
ID klien, sedangkan `aud` merupakan pengenal penerbit server otorisasi "sebagai
satu-satunya nilai", bukan URL endpoint token
([Kredensial Klien OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
Fixture menolak pernyataan yang ditujukan ke endpoint token, dan juga
menolak pernyataan yang diputar ulang.

### Setiap token di lab

| Token | Penerbit (`iss`) | Subjek (`sub`) | Audiens (`aud`) | Bertindak untuk | Diperiksa oleh |
| --- | --- | --- | --- | --- | --- |
| Token akses delegasi pengguna | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, melalui `notes-desktop` | Server MCP A |
| Pernyataan klien | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Tidak seorang pun. Pernyataan ini membuktikan identitas klien. | Server otorisasi MCP |
| Token akses kredensial klien | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | Layanan itu sendiri | Server MCP B |
| Token ID | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice, saat masuk ke agen | Agen |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice, melalui `notes-agent` | Server otorisasi MCP |
| Token akses EMA | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, melalui `notes-agent` | Server MCP A |

Token untuk server B ditolak di server A, begitu pula token yang mencantumkan kedua
server sebagai audiensnya, token dari tenant 2, token yang menyebut penerbit akar
`https://auth.example.com`, dan token yang kedaluwarsa. Masing-masing menerima
`401 invalid_token`.

## Identitas layanan versus delegasi pengguna

Kedua ekstensi melewati peramban, jadi mudah tertukar. Perbedaannya adalah
siapa yang menjadi subjek token. Di sini, `notes-indexer` menggunakan kredensial klien dan
`notes-agent` menggunakan EMA pada server catatan yang sama.

| Pertanyaan | Kredensial klien (identitas layanan) | Otorisasi yang dikelola perusahaan (delegasi pengguna) |
| --- | --- | --- |
| Ekstensi | `io.modelcontextprotocol/oauth-client-credentials` (Stabil) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stabil) |
| Siapa yang memulainya | Tugas terjadwal, tanpa kehadiran pengguna | Alice, melalui agen AI yang telah ia gunakan untuk masuk |
| Siapa yang menjamin pemanggil | Klien itu sendiri, dengan rahasia atau pernyataan bertanda tangan | IdP perusahaan, dengan ID-JAG tentang Alice |
| Grant di server otorisasi MCP | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Pengalihan peramban | Tidak ada | Tidak ada. Agen tidak pernah mengunjungi endpoint otorisasi server otorisasi MCP. |
| Token akses `sub` | `notes-indexer`, klien | `00u-alice`, pengguna |
| Token akses `client_id` | `notes-indexer` | `notes-agent` |
| Token akses `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Siapa yang membatasi cakupan | Jatah server otorisasi untuk klien tersebut (`notes:read`) | Kebijakan IdP untuk grup pengguna, lalu server otorisasi |
| `list_my_notes` (bertindak untuk pengguna) | 403 `user_delegation_required` | 200, bertindak untuk `00u-alice` |
| `index_stats` (alat layanan) | 200, tanpa pengguna: layanan bertindak sebagai dirinya sendiri | 200, bertindak atas nama `00u-alice` |
| Token refresh | Tidak ada. Minta token baru dengan kredensial yang sama. | Tidak ada. Dapatkan ID-JAG baru dari IdP. |

Token kredensial klien memiliki `sub` sama dengan `client_id`. Server notes
menganggapnya sebagai "tanpa pengguna" dan menolak alat yang bertindak atas nama pengguna. Itu adalah
kebijakan server di lab ini, bukan aturan dari ekstensi. Server Anda yang menentukan alat mana
yang boleh dipanggil layanan. Jangan pernah membiarkan ID klien yang kebetulan cocok dengan
subjek pengguna bertindak sebagai pengguna tersebut; server otorisasi di lab ini menolak untuk
mendaftarkan klien semacam itu.

Kebijakan berlaku dengan cara yang sama melalui EMA. Bob bekerja di bagian penjualan, jadi IdP hanya memberinya
`notes:read` saja. Ketika `create_note` meminta `notes:write`, agen melakukan
peningkatan hak akses, IdP tetap menetapkan akses baca saja, dan agen berhenti dengan
`403 insufficient_scope` alih-alih mencoba lagi.

## Negosiasikan ekstensi, dan gunakan fallback jika ekstensi tidak tersedia

Ekstensi bersifat opt-in: "Ekstensi bersifat opt-in dan tidak pernah aktif secara default"
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Kedua pihak menyatakan dukungan masing-masing:

- Klien mencantumkan ekstensi dalam setiap permintaan di
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`.
  transkrip menampilkannya di setiap `tools/call`.
- Untuk EMA, klien memeriksa metadata server otorisasi MCP untuk
  `urn:ietf:params:oauth:grant-profile:id-jag` di
  `authorization_grant_profiles_supported` (bagian 6 EMA), dan metadata IdP untuk
  di `urn:ietf:params:oauth:token-type:id-jag` di
  `identity_chaining_requested_token_types_supported`.
- Untuk kredensial klien, server otorisasi mencantumkan `client_credentials`
  di `grant_types_supported`. Server MCP juga dapat mengiklankan ekstensi dalam
  kapabilitasnya `server/discover` , yang menurut ekstensi bersifat opsional tetapi
  direkomendasikan.

Jika salah satu pihak tidak mendukung ekstensi, "pihak yang mendukung perlu
menggunakan perilaku protokol inti sebagai fallback atau menolak permintaan dengan
kesalahan yang sesuai jika ekstensi tersebut wajib"
([Degradasi yang mulus](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
Lab ini menguji kedua kemungkinan:

| Situasi | Tindakan klien | Akses diberikan |
| --- | --- | --- |
| Server otorisasi tidak mengiklankan profil ID-JAG, dan agen memiliki fallback | Menggunakan alur kode otorisasi inti. Tidak pernah memanggil IdP. | Sama `notes:read` dengan yang akan dimintanya untuk |
| Sama, tetapi agen mewajibkan EMA | Menghasilkan `ExtensionUnavailable` sebelum mengirim permintaan token apa pun | Tidak ada |
| Server otorisasi tidak mendukung `client_credentials` | Menghasilkan `ExtensionUnavailable`. Tidak ada kredensial yang dikirim. | Tidak ada |
| Server MCP tidak mengiklankan ekstensi kredensial klien | Tetap berfungsi: metadata server otorisasi yang menentukan | `reports:read` saja |

Menggunakan fallback tidak pernah berarti meminta lebih banyak. Klien fallback meminta
cakupan yang disebutkan server MCP, bukan apa pun yang mungkin diizinkan ekstensi. Lihat
[transkrip 04](transcripts/04-extension-not-advertised.md).

## Temukan metadata penerbit yang memiliki path

Penerbit tenant 1 memiliki path: `https://auth.example.com/tenant1`. Ada dua
cara untuk menempatkan sebuah `/.well-known/` nama ke dalam URL seperti itu:

- **Penyisipan path** menempatkan nama well-known di antara host dan path.
- **Penambahan path** menambahkan nama well-known setelah path.

Untuk URL penerbit yang memiliki komponen path, "klien **WAJIB** mencoba endpoint dalam
urutan prioritas berikut"
([Penemuan server otorisasi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. Metadata server otorisasi OAuth 2.0 dengan penyisipan path:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. Penemuan OpenID Connect dengan penyisipan path:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. Penemuan OpenID Connect dengan penambahan path:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

Untuk penerbit tanpa path, seperti IdP, klien mencoba
`/.well-known/oauth-authorization-server` lalu
`/.well-known/openid-configuration` di root.

```python
def authorization_server_metadata_urls(issuer: str) -> list[str]:
    origin, path = _split_issuer(issuer)
    if not path:
        return [origin + OAUTH_SUFFIX, origin + OIDC_SUFFIX]
    return [
        origin + OAUTH_SUFFIX + path,
        origin + OIDC_SUFFIX + path,
        origin + path + OIDC_SUFFIX,
    ]
```

Fixture dapat menyajikan metadata tenant 1 di ketiga URL tersebut. Fixture juga
menyajikan decoy di root host yang menyebut penerbit `https://auth.example.com`
dan menawarkan cakupan `notes:admin` . Klien berhenti pada `200`yang pertama, tidak pernah
meminta URL root, dan menolak dokumen apa pun yang nilai `issuer` tidak sama persis dengan
penerbit yang dicari. Spesifikasi menyatakan bahwa jika penerbit berbeda,
"klien **TIDAK BOLEH** menggunakan metadata tersebut". MCP Python SDK membuat daftar yang sama
, dan sebuah pengujian membandingkan keduanya. Lihat
[transkrip 05](transcripts/05-pathful-issuer-discovery.md), saat dua URL pertama
mengembalikan `404`.

## Jangan mengandalkan token refresh

Aturan [token refresh](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) memberi klien izin, bukan janji. Klien "**BOLEH** menambahkan
`offline_access` ke parameter `scope` " ketika server otorisasi mencantumkan
di dalam `scopes_supported`, dan klien "**TIDAK BOLEH** berasumsi bahwa token refresh akan
diterbitkan; AS tetap memiliki keleluasaan". Server MCP "**SEBAIKNYA TIDAK**" mencantumkan
`offline_access` di metadata sumber daya yang dilindungi.

Tenant 1 mencantumkan `offline_access` dan grant `refresh_token` , tetapi dalam
skenario ini, tenant tersebut memilih untuk tidak menerbitkannya. Tenant memberikan `notes:read` dan menghilangkan
`offline_access`.

```mermaid
flowchart TD
    ask["Request notes:read offline_access"] --> got{"Refresh token in the response?"}
    got -->|"No: granted notes:read only"| use["Use the access token until it expires"]
    use --> again["Authorize again with the same scopes"]
    got -->|"Yes"| refresh["Refresh with the same or fewer scopes"]
    again --> ok["Same access as before, never more"]
    refresh --> ok
```

Klien tidak mencoba lagi dengan cakupan tambahan, dan tidak mengirim permintaan refresh
tanpa memiliki token yang diperlukan. Saat token akses kedaluwarsa, klien melakukan otorisasi lagi
dengan cakupan yang persis sama seperti permintaan pertama. Lihat
[transkrip 06](transcripts/06-refresh-token-declined.md).

Dua aturan terkait berlaku di seluruh lab:

- Refresh tidak pernah memperluas cakupan. Permintaan refresh yang meminta cakupan lebih besar daripada
  grant awal akan menerima `invalid_scope`
  ([RFC 6749 bagian 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  token refresh tidak dapat berpindah ke sumber daya lain, dan setiap token refresh yang dirotasi
  hanya dapat digunakan sekali. Cakupan yang lebih luas selalu berarti meminta pengguna lagi.
- Token akses EMA tidak disertai token refresh. Server otorisasi
  "SEBAIKNYA TIDAK mengembalikan Refresh Token" untuk ID-JAG, dan klien mendapatkan
  ID-JAG baru saat token akses kedaluwarsa
  ([ID-JAG bagian 4.4.3](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Periksa tiga penerbit yang berbeda

"Penerbit" muncul dalam tiga pemeriksaan terpisah, dan masing-masing menghentikan serangan yang berbeda
:

| Pemeriksaan | Bandingkan | Dengan | Aturan | Jika tidak cocok |
| --- | --- | --- | --- | --- |
| Penerbit metadata | `issuer` di dokumen metadata | Penerbit yang digunakan untuk menyusun URL | [RFC 8414 bagian 3.3](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Jangan gunakan metadata |
| Penerbit respons otorisasi | `iss` pada pengalihan kembali ke aplikasi Anda | Penerbit tujuan pengiriman pengguna | [RFC 9207 bagian 2.4](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Jangan tukarkan kode, dan jangan tampilkan kesalahan |
| Penerbit token akses | `iss` klaim di dalam token | Server otorisasi milik server MCP | [RFC 9068 bagian 4](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

Pemeriksaan kedua menghentikan serangan kebingungan, ketika server otorisasi berbahaya
menipu aplikasi Anda agar mengirim kode milik server lain kepadanya. Klien MCP "**WAJIB**
menerapkan validasi dalam RFC9207 Bagian 2.4 sebelum mengirimkan
kode otorisasi ke endpoint token mana pun", dan membandingkannya dengan perbandingan string sederhana
, tanpa menyamakan huruf besar-kecil atau menormalkan garis miring di akhir
([Validasi respons otorisasi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` di dalam respons | Tindakan klien |
| --- | --- | --- |
| `true` | Ada | Bandingkan dengan penerbit yang tercatat |
| `true` | Tidak ada | Tolak respons |
| `false` atau tidak ada | Ada | Bandingkan dengan penerbit yang tercatat |
| `false` atau tidak ada | Tidak ada | Lanjutkan |

Pengujian lab menjalankan setiap baris tabel tersebut terhadap
`validate_authorization_response_iss`MCP Python SDK, dan memeriksa bahwa ketidakcocokan menghentikan
klien sebelum permintaan token apa pun. Contoh TypeScript di
[Keamanan MCP](../../02-Security/samples/cimd-dcr-auth/README.md) memiliki pemeriksaan yang
sama di
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
"ketidakcocokan penerbit harus menghentikan proses sebelum pertukaran token".

> [!WARNING]
> Subjek token tidak memberi tahu siapa penerbitnya. ID-JAG dan token akses
> sama-sama berkaitan dengan `00u-alice`. Selalu periksa `iss`, `aud`, dan `typ`
> secara bersamaan, serta percayai hanya penerbit yang Anda konfigurasi.

## Daftarkan sekali untuk setiap server otorisasi

Klien yang mendukung semua opsi "**SEBAIKNYA**" mendaftar dengan urutan ini
([Pendaftaran klien](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Informasi klien yang telah didaftarkan sebelumnya untuk server otorisasi tersebut.
2. Dokumen Metadata ID Klien (CIMD), jika server otorisasi menetapkan
   `client_id_metadata_document_supported`.
3. Pendaftaran Klien Dinamis (DCR), yang sudah usang dan dipertahankan demi
   kompatibilitas mundur.
4. Tanyakan kepada pengguna.

Kredensial terkait dengan server otorisasi yang menerbitkannya. Klien
"**WAJIB** mengaitkan kredensial tersebut dengan server otorisasi tertentu
yang menerbitkannya, dengan menggunakan `issuer` pengenal server otorisasi sebagai kunci", dan
"**TIDAK BOLEH** menggunakan ulang kredensial klien dari server otorisasi yang berbeda"
(halaman yang sama, Pengikatan Server Otorisasi).

Dalam [transkrip 07](transcripts/07-client-registration.md), server notes
berpindah dari tenant 1 ke tenant 2. Tiga klien desktop memiliki `notes-desktop`,
yang diterbitkan tenant 1, jadi tidak ada yang mengirimkannya ke tenant 2:

- Klien CIMD menggunakan ID klien HTTPS-nya, yang berfungsi di server otorisasi mana pun
  yang mendukung CIMD. Klien tidak pernah memanggil endpoint pendaftaran.
- Klien DCR yang tidak menyertakan `application_type` ditolak, karena OIDC
  menganggapnya sebagai `web` dan aplikasi `web` tidak dapat menggunakan URI pengalihan loopback. Klien DCR
  klien "**WAJIB** menentukan URI pengalihan yang sesuai `application_type`".
- Klien DCR yang mengirim `application_type: "native"` berhasil, dan menyimpan
  ID klien baru di bawah penerbit tenant 2.

DCR juga tidak dapat membuat identitas layanan. Server otorisasi di
lab ini hanya mendaftarkan klien publik dengan grant `authorization_code` dan
`refresh_token` , dan dokumen CIMD tidak dapat menetapkan dirinya sendiri
`client_credentials`.

## Kirim metadata permintaan yang dapat diperiksa server

Setiap permintaan MCP dalam transkrip menyertakan `Mcp-Method` dan `Mcp-Name`
header bersama isi JSON-RPC
([HTTP yang Dapat Dialirkan](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
Server MCP fixture memeriksa token, lalu menolak permintaan yang header-nya
tidak sesuai dengan isinya dengan HTTP `400` dan kesalahan JSON-RPC `-32020`, sebelum
menjalankan alat apa pun. Klien
juga mengirim versi protokol dan info kliennya dalam `_meta` pada setiap
permintaan, karena tidak ada sesi yang menyimpannya.

## Jalankan lab

Ikuti [solusi Python](solution/python/README.md) untuk menyiapkan, lalu jalankan
demo dari `solution/python`:

```powershell
python -W error demo.py
```

Demo menjalankan delapan skenario dan mencetak satu laporan JSON. Transkrip HTTP
yang disertakan memperlihatkan permintaan yang sama di jaringan:

| Transkrip | Hal yang perlu diperhatikan |
| --- | --- |
| [01 Delegasi pengguna](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` pada pengalihan, peningkatan hak akses ke `notes:read notes:write` |
| [02 Kredensial klien](transcripts/02-client-credentials.md) | Pernyataan klien, `sub` sama dengan `client_id`, `403 user_delegation_required` |
| [03 Otorisasi yang dikelola perusahaan](transcripts/03-enterprise-managed-authorization.md) | Pertukaran token `audience`, grant JWT bearer, ID-JAG ditolak oleh server MCP |
| [04 Ekstensi tidak diiklankan](transcripts/04-extension-not-advertised.md) | Tidak ada permintaan ke IdP, fallback ke alur kode otorisasi |
| [05 Penemuan penerbit dengan path](transcripts/05-pathful-issuer-discovery.md) | Dua `404` respons, lalu metadata di URL ketiga |
| [Token refresh ditolak](transcripts/06-refresh-token-declined.md) | `offline_access` diminta, `notes:read` diberikan, otorisasi ulang |
| [Pendaftaran klien](transcripts/07-client-registration.md) | CIMD, permintaan DCR yang ditolak, lalu `application_type` `native` |

### Output yang diharapkan

Laporan diringkas di sini: beberapa kunci tidak disertakan, dan setiap nilai yang ditampilkan
sama persis dengan demo. Sebuah pengujian memeriksa blok ini terhadap `demo.py`.

```json
{
  "user_delegation": {
    "steps": ["authorize:pre-registered", "step-up", "authorize:pre-registered"],
    "granted_scopes": ["notes:read", "notes:write"],
    "create_note": {"status": 200, "acting_for": "00u-alice", "via_client": "notes-desktop"}
  },
  "client_credentials": {
    "reports_server_extensions": ["io.modelcontextprotocol/oauth-client-credentials"],
    "nightly_summary": {"status": 200, "acting_for": null, "via_client": "nightly-report-bot", "audience": "https://mcp.example.com/reports"},
    "list_my_notes": {"status": 403, "error": "user_delegation_required"},
    "refresh_tokens_issued": 0
  },
  "enterprise_managed": {
    "steps": ["token-exchange", "jwt-bearer"],
    "audiences": {
      "id_token": "notes-agent-sso",
      "id_jag": "https://auth.example.com/tenant1",
      "access_token": "https://mcp.example.com/notes"
    },
    "id_jag_presented_to_mcp_server": {"status": 401, "error": "invalid_token"},
    "refresh_tokens_issued": 0
  },
  "enterprise_policy": {
    "alice_scopes": ["notes:read", "notes:write"],
    "bob_create_note": {"status": 403, "error": "insufficient_scope"},
    "bob_scopes": ["notes:read"]
  },
  "extension_not_advertised": {
    "steps": ["fallback:authorization_code"],
    "fallback_steps": ["authorize:pre-registered"],
    "idp_requests": 0
  },
  "pathful_discovery": {
    "metadata_requests": [
      {"url": "https://auth.example.com/.well-known/oauth-authorization-server/tenant1", "status": 404},
      {"url": "https://auth.example.com/.well-known/openid-configuration/tenant1", "status": 404},
      {"url": "https://auth.example.com/tenant1/.well-known/openid-configuration", "status": 200}
    ],
    "root_decoy_requested": false
  },
  "refresh_declined": {
    "requested_scopes": ["notes:read offline_access", "notes:read offline_access"],
    "granted_scopes": ["notes:read", "notes:read"],
    "refresh_token_issued": false,
    "refresh_requests": 0,
    "steps": ["authorize:pre-registered", "reauthorize", "authorize:pre-registered"]
  },
  "client_registration": {
    "cimd": {"steps": ["authorize:cimd"], "client_id": "https://client.example.com/oauth/client-metadata.json"},
    "dcr_native": {"steps": ["authorize:dcr"]},
    "credentials_by_issuer": {
      "https://auth.example.com/tenant1": "notes-desktop (pre-registered)",
      "https://auth.example.com/tenant2": "tenant2-dcr-1 (dcr)"
    },
    "registration_requests": 2
  }
}
```

## Verifikasi perilaku

Dari `solution/python`, jalankan:

```powershell
python -W error -m pytest -q
```

Harapkan 33 pengujian berhasil. Setiap pengujian diakhiri dengan audit yang membaca
log permintaan, memverifikasi setiap token yang diterbitkan atau diterima, lalu mencocokkannya dengan
batas yang diambil dari konfigurasi: cakupan yang ditetapkan setiap server MCP, batas setiap
layanan, dan kebijakan IdP setiap grup. Refresh juga diperiksa
berdasarkan grant asalnya. Jadi, tidak ada pengujian yang bisa berhasil sementara suatu alur diam-diam
memperluas akses, dan meta-pengujian membuktikan audit mendeteksi setiap jenis perluasan.

| Kriteria | Pengujian |
| --- | --- |
| Issuer dan audience dalam diagram pertukaran ID-JAG cocok dengan token nyata | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Issuer dan audience dalam diagram kontrak client credentials cocok dengan token nyata | `test_c1_client_credentials_contract_issuers_and_audiences` |
| Tabel identitas layanan versus delegasi pengguna cocok dengan fixture | `test_c2_service_identity_versus_user_delegation_table` |
| Hanya metadata lokal, dengan soket dinonaktifkan | `test_c3_all_metadata_comes_from_local_fixtures` |
| Issuer dengan jalur: penyisipan, lalu penambahan, sesuai urutan SEP-2351 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| Server otorisasi menolak token refresh, lalu klien melakukan otorisasi ulang dengan cakupan yang sama | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Delegasi pengguna dengan PKCE dan `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Tiga audience yang berbeda, dan server MCP tidak pernah menerima ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Token dengan audience yang salah ditolak | `test_wrong_audience_token_rejected` |
| Fallback ketika EMA tidak diiklankan | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Client credentials tidak didukung | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` ketidakcocokan ditolak sebelum permintaan token | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Tiga pemeriksaan issuer yang berbeda | `test_three_issuer_checks_are_distinct` |
| Refresh tidak pernah memperluas cakupan | `test_refresh_never_broadens_scope` |
| EMA memperbarui dengan ID-JAG baru, bukan token refresh | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| Server otorisasi menolak ID-JAG yang tidak valid: `aud`, `resource`, `client_id`, `typ`, atau kunci penandatanganan yang salah, kedaluwarsa, tanpa subject, atau cakupan yang melampaui ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| IdP menerapkan kebijakan grup dan aturan audience saat pertukaran token | `test_idp_enforces_policy_on_token_exchange` |
| Client credentials tetap dalam batas setiap layanan | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Kedua endpoint token menolak beberapa metode autentikasi klien dengan HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` dan `Mcp-Name` harus cocok dengan isi permintaan | `test_mcp_request_headers_must_match_body` |
| Kredensial dikunci berdasarkan issuer | `test_credentials_keyed_by_issuer_after_server_moves` |
| Urutan pendaftaran, CIMD, dan DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| Provider SDK Python MCP berfungsi dengan fixture | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| Audit mendeteksi perluasan | `test_audit_detects_each_kind_of_broadening` |
| Transkrip dan README ini cocok dengan fixture | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

Port [TypeScript](solution/typescript/README.md) menjalankan pengujian dengan
audit yang sama. Dari `solution/typescript`, jalankan `npm ci`, `npm run build`, dan
`npm test`. Cakupannya meliputi ketiga audience, penolakan audience yang salah,
fallback dan kegagalannya yang semestinya, ketidakcocokan `iss` RFC 9207, token refresh yang
ditolak, discovery dengan jalur, dan kredensial yang dikunci berdasarkan issuer.

## Coba dengan tenant nyata

Untuk mengulangi lab ini dengan provider identitas sungguhan, periksa metadata yang dipublikasikannya
terlebih dahulu. Cari `authorization_grant_profiles_supported` di server otorisasi MCP
dan `identity_chaining_requested_token_types_supported`
di IdP. Jika salah satunya tidak ada, provider tersebut tidak mendukung EMA dan
klien Anda harus menggunakan fallback seperti dalam transkrip 04. Kemudian bandingkan token yang didekode
dengan tabel di [Setiap token di lab](#every-token-in-the-lab).

> [!NOTE]
> Lab ini belum pernah dijalankan dengan Microsoft Entra ID, Okta, atau IdP terkelola lainnya.
> Apakah provider tertentu menerbitkan ID-JAG, dan dengan klaim apa,
> **BELUM DIVERIFIKASI** di sini. Pelajaran [Entra ID](../mcp-security-entra/README.md)
> menunjukkan penyiapan delegasi pengguna yang berfungsi dengan tenant nyata.

## Hal yang tidak diverifikasi oleh lab ini

Hal-hal ini berada di luar cakupan pengujian, dan masing-masing ditandai **BELUM DIVERIFIKASI**:

- Perilaku provider identitas sungguhan, termasuk Microsoft Entra ID dan Okta.
- Jaringan dan TLS sungguhan. Semua permintaan berupa pemanggilan fungsi dalam proses.
- Bagian lab Python yang tidak diulang oleh port TypeScript, seperti
  pengujian provider SDK serta pendaftaran CIMD dan DCR. README-nya mencantumkan semuanya.
- Linting Markdown dan perenderan Mermaid untuk README ini.
- Kesesuaian server MCP secara menyeluruh. Server fixture hanya menjawab `tools/call` saja.
  Objek capabilities-nya adalah objek yang akan dibawa oleh hasil `server/discover` ,
  tetapi server tersebut tidak menyediakan metode `server/discover` .
- Pernyataan SAML atau token refresh IdP sebagai subjek pertukaran token.
- Pengelolaan kunci produksi. Fixture membuat kunci sementara saat startup.

## Kaitannya dengan pelajaran lain

- [Keamanan MCP](../../02-Security/README.md) memperkenalkan OAuth untuk MCP dan menyertakan
  contoh CIMD dan DCR TypeScript.
- [Entra ID](../mcp-security-entra/README.md) menerbitkan token akses Entra generik
  untuk delegasi pengguna. Pelajaran itu tidak menunjukkan pertukaran ID-JAG.
- [Demo OAuth 2.0](../mcp-oauth2-demo/README.md) menjalankan server otorisasi Spring
  dengan `client_credentials`. Demo tersebut dibuat sebelum kontrak ekstensi
  client credentials, seperti audience client assertion.

## Asal-usul sumber

Diperiksa pada 2026-12-03 berdasarkan halaman terbitan di bawah. Kedua ekstensi otorisasi
tercantum sebagai **Stabil** dalam
[ikhtisar ekstensi](https://modelcontextprotocol.io/extensions/overview).

### Sumber normatif

| Topik | Sumber | Status |
| --- | --- | --- |
| EMA: pertukaran token `audience` dan `resource` (WAJIB), audience token akses (WAJIB), discovery melalui `authorization_grant_profiles_supported` | [Ikhtisar EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [Spesifikasi EMA 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) bagian 4, 5.1, 6 | SEP-990, Stabil |
| Format ID-JAG, `typ` `oauth-id-jag+jwt`, tanpa token refresh (SEBAIKNYA TIDAK), metadata IdP | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) bagian 4.4.1, 4.4.3, 7 | Draf Internet IETF |
| Client credentials: assertion `iss`, `sub`, dan `aud` (hanya issuer), kemampuan klien dalam `_meta`, pengumuman server opsional | [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [spesifikasi 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, Stabil |
| Ekstensi bersifat opt-in; gunakan fallback atau tolak jika tidak didukung | [Ikhtisar ekstensi](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Saat ini |
| Urutan discovery issuer dengan jalur (WAJIB), issuer metadata harus persis sama (WAJIB) | [Discovery server otorisasi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (BOLEH), jangan mengasumsikan adanya token refresh (TIDAK BOLEH), bukan dalam metadata resource (SEBAIKNYA TIDAK) | [Token refresh](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| Permintaan step-up meminta gabungan cakupan | [Alur otorisasi step-up](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Respons otorisasi `iss` validasi (WAJIB), tanpa normalisasi (TIDAK BOLEH) | [Validasi respons otorisasi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Urutan pendaftaran (SEBAIKNYA), `application_type` (WAJIB), kredensial dikunci berdasarkan issuer (WAJIB) | [Pendaftaran klien](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR tidak lagi digunakan |
| Refresh tidak boleh memperluas cakupan | [RFC 6749 bagian 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| URL metadata dan issuer harus cocok | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) bagian 3.1 dan 3.3 | RFC |
| Token akses `typ` `at+jwt` dan `iss` dan `aud` pemeriksaan | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) bagian 4 | RFC |
| Pertukaran token, grant JWT bearer dan client assertion, PKCE, indikator resource, metadata resource terlindungi | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Praktik lab, bukan spesifikasi

- Kesalahan `user_delegation_required` dan aturan bahwa token layanan tidak dapat
  memanggil alat pengguna merupakan kebijakan server lab ini.
- Kebijakan grup IdP, batas cakupan per layanan, dan
  pilihan server otorisasi untuk menghapus `offline_access` merupakan pengaturan fixture.
- Melakukan otorisasi ulang dengan cakupan yang sama setelah token refresh ditolak adalah praktik aman
  yang mengikuti ketentuan WAJIB TIDAK di atas. Spesifikasi tidak
  menentukan tindakan klien selanjutnya.
- Menolak ID klien yang cocok dengan subject pengguna, menolak assertion yang diputar ulang,
  dan membatasi masa berlaku assertion hingga 300 detik merupakan pilihan
  penguatan keamanan.
- `X-Fixture-User` berfungsi sebagai pengganti sesi browser. Server otorisasi nyata
  menggunakan cookie dan halaman masuk.

Kembali ke [Topik lanjutan](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->