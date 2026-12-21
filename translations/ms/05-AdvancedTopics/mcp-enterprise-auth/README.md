# Siapakah yang mengeluarkan token ini, dan untuk siapa?

> Pelajaran ini menyasarkan [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Setiap token akses menjawab dua soalan: siapa yang mengeluarkannya dan untuk siapa token itu. Dalam
makmal ini, anda menjalankan tiga cara mendapatkan token untuk pelayan MCP secara bersebelahan,
menggunakan kelengkapan ujian setempat. Kemudian anda membaca penerbit (`iss`), subjek
(`sub`), dan audien (`aud`), serta melihat pelayan menolak token yang
menjawab salah satu soalan itu dengan salah.

Bayangkan sebuah bangunan pejabat. Lencana **pelawat** ialah pendelegasian pengguna: kaunter penerimaan
mencetaknya untuk seorang tetamu, untuk satu tingkat, selepas tetamu itu mendaftar masuk. Sebuah **van
penghantaran** ialah kelayakan klien: ia membenarkan kenderaan masuk, tetapi tiada orang di sebaliknya,
jadi ia tidak boleh membuka pejabat sesiapa. Lencana **pekerja** yang dikeluarkan oleh ibu pejabat
ialah Enterprise-Managed Authorization (EMA): ibu pejabat menjamin identiti
pekerja itu, dan kaunter penerimaan tempatan menukarkan surat itu kepada lencana tingkat. Tiada sesiapa
menggunakan surat ibu pejabat untuk membuka pintu secara langsung.

Makmal ini merangkumi dua sambungan kebenaran Stable, satu perubahan pada cara klien
menemui metadata, dan pemeriksaan yang menghalang penyalahgunaan token:

- [Enterprise-Managed Authorization](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, Stable)
- [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, Stable)
- [Penemuan pelayan kebenaran](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  untuk penerbit dengan laluan (SEP-2351)
- [Token muat semula](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  yang mungkin tidak dikeluarkan oleh pelayan kebenaran (SEP-2207)
- Pemeriksaan penerbit respons kebenaran
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), dan kelayakan klien
  yang disimpan mengikut penerbit

> [!IMPORTANT]
> Segala-galanya di sini ialah kelengkapan ujian untuk tujuan pembelajaran. Penyedia identiti, pelayan
> kebenaran dan pelayan MCP ialah objek Python yang menandatangani token menggunakan kunci
> ES256 sementara dan jam tetap. Permintaan tidak pernah meninggalkan proses. Jangan salin
> kelengkapan ujian ini ke persekitaran produksi. Sebaliknya, gunakan penyedia identiti dan SDK MCP anda.

## Objektif pembelajaran

- Lukiskan tiga aliran: pendelegasian pengguna dengan kod kebenaran dan PKCE,
  antara mesin (M2M) dengan sambungan kelayakan klien, serta
  pertukaran pengesahan identiti dengan token akses.
- Namakan penerbit, subjek dan audien bagi setiap token dalam setiap aliran, dan
  terangkan sebab token ID, ID-JAG dan token akses mempunyai tiga
  audien yang berbeza.
- Bandingkan identiti perkhidmatan dengan pengguna yang didelegasikan melalui penyedia identiti
  perusahaan (IdP).
- Kesan apabila pelayan kebenaran tidak mengiklankan sambungan, kemudian gunakan
  aliran teras sebagai pilihan sandaran atau gagal dengan baik.
- Bina URL metadata untuk penerbit dengan laluan, mengikut susunan yang diperlukan MCP.
- Kendalikan pelayan kebenaran yang tidak mahu mengeluarkan token muat semula,
  tanpa meminta lebih banyak akses.
- Bezakan tiga pemeriksaan penerbit: penerbit metadata, penerbit respons kebenaran
  dan penerbit token akses.
- Kekalkan kelayakan klien yang dikaitkan dengan penerbit pelayan kebenaran, dan daftar mengikut
  susunan yang disyorkan.

## Prasyarat

Baca bahagian OAuth dalam [Keselamatan MCP](../../02-Security/README.md).
[Pelajaran Entra ID](../mcp-security-entra/README.md) dan
[Demo OAuth 2.0](../mcp-oauth2-demo/README.md) menunjukkan penyewa sebenar dan pelayan kebenaran Spring.
Makmal ini tidak memerlukan kedua-duanya.

| Bahasa | Persekitaran masa jalan | SDK yang dikunci versinya | Arahan |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Penyelesaian Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Tiada; TypeScript `6.0.3` untuk binaan | [Penyelesaian TypeScript](solution/typescript/README.md) |
| HTTP | Mana-mana pemapar Markdown | Tiada | [Transkrip](#run-the-lab) |

Tiada sumber awan, akaun atau akses rangkaian diperlukan. Port TypeScript
menjalankan kontrak teras dengan penerbit setempat yang sama. Ia tidak mengulangi
setiap ujian Python; lihat README-nya.

Peruntukkan masa 60 hingga 90 minit.

## Kenali pihak-pihak yang terlibat

| Pihak | Pengecam | Peranan |
| --- | --- | --- |
| IdP perusahaan | `https://idp.example.com` | Mengesahkan pengguna dan mengeluarkan token ID serta ID-JAG |
| Pelayan kebenaran MCP, penyewa 1 | `https://auth.example.com/tenant1` | Mengeluarkan token akses untuk kedua-dua pelayan MCP. Penerbitnya mempunyai laluan. |
| Pelayan kebenaran MCP, penyewa 2 | `https://auth.example.com/tenant2` | Digunakan hanya apabila pelayan nota berpindah |
| Pelayan MCP A | `https://mcp.example.com/notes` | Alat nota: `list_my_notes`, `create_note`, `index_stats` |
| Pelayan MCP B | `https://mcp.example.com/reports` | Alat laporan: `nightly_summary` |
| Pengguna | `00u-alice` (kewangan), `00u-bob` (jualan) | Dasar perusahaan memberikan akses baca dan tulis kepada kewangan, dan baca sahaja kepada jualan |

Klien-kliennya ialah `notes-desktop` (aplikasi desktop yang digunakan pengguna untuk mendaftar masuk),
`notes-agent` (ejen AI yang dijamin identitinya oleh IdP perusahaan), serta dua perkhidmatan
tanpa pengguna: `notes-indexer` dan `nightly-report-bot`.

## Tiga cara mendapatkan token akses

### Pendelegasian pengguna dengan kod kebenaran dan PKCE

Ini ialah aliran teras MCP. Alice menggunakan aplikasi desktop. Aplikasi itu menghantar pelayarnya
ke pelayan kebenaran MCP dengan cabaran PKCE
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) dan `resource`
parameter ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) yang menamakan
pelayan MCP. Token akses yang diterima adalah tentang Alice dan untuk pelayan itu sahaja.
pelayan itu.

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

Apabila `create_note` memulangkan `403 insufficient_scope`, aplikasi menjalankan aliran
[peningkatan akses](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
dan meminta gabungan perkara yang diminta sebelum ini dengan perkara yang dinamakan oleh cabaran
tersebut (SEP-2350). Lihat [transkrip 01](transcripts/01-user-delegation.md).

### Antara mesin dengan sambungan kelayakan klien

Kerja berjadual pada waktu malam tidak mempunyai pengguna. Kerja itu membuktikan identitinya sendiri dengan pengesahan klien
yang ditandatangani ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) dan menggunakan pemberian
itu `client_credentials` . Tiada pelayar dan tiada skrin persetujuan.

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

Lihat [transkrip 02](transcripts/02-client-credentials.md). Ia juga menunjukkan
`notes-indexer`, perkhidmatan kedua yang mengesahkan diri menggunakan rahsia klien.

### Kebenaran terurus perusahaan

Alice telah mendaftar masuk ke ejen AI melalui IdP syarikatnya, jadi ejen itu
memegang token ID miliknya. Ejen itu meminta IdP menukar token ID tersebut kepada
Pemberian JWT Pengesahan Identiti (ID-JAG) menggunakan pertukaran token
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Kemudian ejen itu mengemukakan
ID-JAG kepada pelayan kebenaran MCP dengan pemberian pembawa JWT. Alice tidak melihat
skrin persetujuan, dan dasar IdP menentukan perkara yang boleh dilakukan oleh ejen itu.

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
terakhirnya menghantar ID-JAG terus ke pelayan MCP, yang menolaknya.

## Baca penerbit dan audien setiap token

### Penerbit dan audien dalam pertukaran ID-JAG

Tiga token, dua penerbit, tiga audien. Setiap token hanya sah pada
lompatan seterusnya. Label-label ini ialah nilai tuntutan sebenar daripada kelengkapan ujian, dan satu ujian
membandingkannya dengan token yang dihantar melalui rangkaian.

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

- Token **ID**'mempunyai audien klien SSO (`notes-agent-sso`). Token itu membuktikan bahawa
  Alice telah mendaftar masuk ke ejen. Token itu tidak berguna di tempat lain.
- Token **ID-JAG**'mempunyai audien berupa penerbit pelayan kebenaran MCP. Spesifikasi EMA
  menyatakan bahawa pertukaran token `audience` "**MESTI** merupakan pengecam penerbit
  Pelayan Kebenaran Sumber", dan `resource`mesti, jika ditetapkan,
  "**MESTI** merupakan Pengecam Sumber Pelayan MCP"
  ([bahagian 4 EMA](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- Token **akses**'mempunyai audien berupa pelayan MCP. Pelayan kebenaran
  "**MESTI**" mengehadkannya "kepada Pelayan MCP yang dikenal pasti oleh tuntutan `resource` tersebut
  dalam ID-JAG" (bahagian 5.1 EMA).

Pelayan MCP hanya menerima `at+jwt` token
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) daripada pelayan kebenarannya sendiri, dengan pelayan itu sebagai audien. Itulah sebabnya pelayan itu tidak pernah menerima
ID-JAG, walaupun Alice ialah subjek bagi kedua-duanya.
an ID-JAG, walaupun Alice ialah subjek bagi kedua-duanya.

### Penerbit dan audien dalam kontrak kelayakan klien

Dalam M2M, klien mengeluarkan pengesahannya sendiri, dan tiada pengguna terlibat.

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

Sambungan kelayakan klien menyatakan bahawa tuntutan `iss` dan `sub` pengesahan itu ialah
ID klien, manakala tuntutan `aud` ialah pengecam penerbit pelayan kebenaran "sebagai
satu-satunya nilai", bukan URL titik akhir token
([OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
Kelengkapan ujian menolak pengesahan yang ditujukan kepada titik akhir token, dan turut
menolak pengesahan yang digunakan semula.

### Setiap token dalam makmal

| Token | Penerbit (`iss`) | Subjek (`sub`) | Audien (`aud`) | Bertindak bagi pihak | Disemak oleh |
| --- | --- | --- | --- | --- | --- |
| Token akses pendelegasian pengguna | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, melalui `notes-desktop` | Pelayan MCP A |
| Pengesahan klien | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Tiada sesiapa. Ia membuktikan identiti klien. | Pelayan kebenaran MCP |
| Token akses kelayakan klien | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | Perkhidmatan itu sendiri | Pelayan MCP B |
| Token ID | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice, yang mendaftar masuk ke ejen | Ejen |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice, melalui `notes-agent` | Pelayan kebenaran MCP |
| Token akses EMA | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, melalui `notes-agent` | Pelayan MCP A |

Token untuk pelayan B akan ditolak oleh pelayan A. Begitu juga token yang mengandungi kedua-dua
pelayan dalam audiensnya, token daripada penyewa 2, token yang menamakan penerbit akar
`https://auth.example.com`dan token yang telah tamat tempoh. Setiap satu akan menerima
`401 invalid_token`.

## Identiti perkhidmatan berbanding pendelegasian pengguna

Kedua-dua sambungan melangkaui pelayar, jadi mudah untuk mengelirukannya. Perbezaannya ialah
siapa yang menjadi subjek token. Di sini, `notes-indexer` menggunakan kelayakan klien dan
`notes-agent` menggunakan EMA pada pelayan nota yang sama.

| Soalan | Kelayakan klien (identiti perkhidmatan) | Kebenaran terurus perusahaan (pendelegasian pengguna) |
| --- | --- | --- |
| Sambungan | `io.modelcontextprotocol/oauth-client-credentials` (Stable) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stable) |
| Siapa yang memulakannya | Kerja berjadual, tanpa kehadiran pengguna | Alice, melalui ejen AI yang digunakannya untuk mendaftar masuk |
| Siapa yang menjamin identiti pemanggil | Klien itu sendiri, dengan rahsia atau pengesahan bertandatangan | IdP perusahaan, dengan ID-JAG tentang Alice |
| Pemberian pada pelayan kebenaran MCP | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Ubah hala pelayar | Tiada | Tiada. Ejen itu tidak pernah melawati titik akhir kebenaran pelayan kebenaran MCP. |
| Token akses `sub` | `notes-indexer`, klien | `00u-alice`, pengguna |
| Token akses `client_id` | `notes-indexer` | `notes-agent` |
| Token akses `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Siapa yang mengehadkan skop | Had yang dibenarkan pelayan kebenaran untuk klien itu (`notes:read`) | Dasar IdP untuk kumpulan pengguna, kemudian pelayan kebenaran |
| `list_my_notes` (bertindak bagi pengguna) | 403 `user_delegation_required` | 200, bertindak bagi `00u-alice` |
| `index_stats` (alat perkhidmatan) | 200, tiada pengguna: perkhidmatan bertindak sebagai dirinya sendiri | 200, bertindak bagi pihak `00u-alice` |
| Token muat semula | Tiada. Minta token baharu dengan bukti kelayakan yang sama. | Tiada. Dapatkan ID-JAG baharu daripada IdP. |

Token kelayakan klien mempunyai `sub` sama dengan `client_id`. Pelayan nota
menganggapnya sebagai "tiada pengguna" dan menolak alat yang bertindak bagi pihak seseorang. Itu ialah dasar
pelayan dalam makmal ini, bukan peraturan daripada sambungan. Pelayan anda menentukan alat yang
boleh dipanggil oleh perkhidmatan. Jangan sekali-kali membenarkan ID klien yang kebetulan sepadan dengan subjek pengguna
bertindak sebagai pengguna itu; pelayan kebenaran dalam makmal ini enggan
mendaftarkan klien sedemikian.

Dasar berfungsi dengan cara yang sama melalui EMA. Bob bekerja dalam jualan, jadi IdP memberinya
`notes:read` sahaja. Apabila `create_note` meminta `notes:write`, ejen meningkatkan tahap kebenaran, IdP masih memberikan akses baca sahaja, lalu ejen berhenti dengan
bukannya mencuba semula.
`403 insufficient_scope` bukannya mencuba semula.

## Rundingkan sambungan dan gunakan sandaran apabila tiada

Sambungan bersifat pilihan: "Sambungan adalah pilihan dan tidak pernah aktif secara lalai"
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Setiap pihak menyatakan perkara yang disokongnya:

- Klien menyenaraikan sambungan dalam setiap
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`permintaan. Transkrip
  menunjukkannya dalam setiap `tools/call`.
- Untuk EMA, klien menyemak metadata pelayan kebenaran MCP bagi
  `urn:ietf:params:oauth:grant-profile:id-jag` dalam
  `authorization_grant_profiles_supported` (seksyen 6 EMA), dan metadata IdP bagi
  metadata bagi `urn:ietf:params:oauth:token-type:id-jag` dalam
  `identity_chaining_requested_token_types_supported`.
- Untuk kelayakan klien, pelayan kebenaran menyenaraikan `client_credentials`
  dalam `grant_types_supported`. Pelayan MCP juga boleh mengiklankan sambungan itu dalam
  keupayaannya `server/discover` , yang disebut oleh sambungan itu sebagai pilihan tetapi
  disyorkan.

Apabila salah satu pihak tidak menyokong sambungan, "pihak yang menyokong perlu
sama ada kembali kepada tingkah laku protokol teras atau menolak permintaan dengan ralat yang
sesuai jika sambungan itu wajib"
([Kemerosotan beransur](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
Makmal menguji kedua-dua hasil:

| Situasi | Tindakan klien | Akses diberikan |
| --- | --- | --- |
| Pelayan kebenaran tidak mengiklankan profil ID-JAG, dan ejen mempunyai sandaran | Menggunakan aliran kod kebenaran teras. Ia tidak pernah memanggil IdP. | Perkara yang sama `notes:read` yang akan dimintanya |
| Perkara yang sama, tetapi ejen memerlukan EMA | Menghasilkan `ExtensionUnavailable` sebelum menghantar sebarang permintaan token | Tiada |
| Pelayan kebenaran tidak menyokong `client_credentials` | Menghasilkan `ExtensionUnavailable`. Tiada bukti kelayakan dihantar. | Tiada |
| Pelayan MCP tidak mengiklankan sambungan kelayakan klien | Masih berfungsi: metadata pelayan kebenaran yang menentukan | `reports:read` sahaja |

Penggunaan sandaran tidak bermakna meminta lebih banyak. Klien sandaran meminta
skop yang dinamakan oleh pelayan MCP, bukannya apa-apa yang mungkin dibenarkan oleh sambungan. Lihat
[transkrip 04](transcripts/04-extension-not-advertised.md).

## Cari metadata penerbit yang mempunyai laluan

Penerbit Tenant 1 mempunyai laluan: `https://auth.example.com/tenant1`. Terdapat dua
cara untuk meletakkan `/.well-known/` nama dalam URL seperti itu:

- **Penyisipan laluan** meletakkan nama terkenal antara hos dengan laluan.
- **Penambahan laluan** menambah nama terkenal selepas laluan.

Bagi URL penerbit yang mempunyai komponen laluan, "klien **MESTI** mencuba titik akhir mengikut
tertib keutamaan berikut"
([Penemuan pelayan kebenaran](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. Metadata pelayan kebenaran OAuth 2.0 dengan penyisipan laluan:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. Penemuan OpenID Connect dengan penyisipan laluan:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. Penemuan OpenID Connect dengan penambahan laluan:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

Bagi penerbit tanpa laluan, seperti IdP, klien mencuba
`/.well-known/oauth-authorization-server` dan kemudian
`/.well-known/openid-configuration` pada akar.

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

Lekapan ujian boleh menyediakan metadata Tenant 1 di mana-mana daripada tiga URL tersebut. Ia juga
menyediakan umpan di akar hos yang menamakan penerbit `https://auth.example.com`
dan menawarkan skop `notes:admin` . Klien berhenti pada `200`pertama, dan tidak pernah
meminta URL akar, serta menolak mana-mana dokumen yang `issuer` tidak sama tepat dengan
penerbit yang dicari. Spesifikasi menyatakan bahawa jika penerbit berbeza,
"klien **MESTI TIDAK** menggunakan metadata itu". MCP Python SDK membina senarai yang sama
, dan ujian membandingkan kedua-duanya. Lihat
[transkrip 05](transcripts/05-pathful-issuer-discovery.md), yang menunjukkan dua
URL pertama memulangkan `404`.

## Jangan bergantung pada token muat semula

Peraturan token [muat semula](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) memberi kebenaran kepada klien, bukan jaminan. Klien "**BOLEH** menambah
`offline_access` pada `scope` parameter" apabila pelayan kebenaran menyenaraikannya
dalam `scopes_supported`, dan ia "**MESTI TIDAK** menganggap token muat semula akan dikeluarkan; AS mengekalkan budi bicara". Pelayan MCP
SEPATUTNYA TIDAK "**menyenaraikan**" dalam metadata sumber terlindung mereka.
`offline_access` dalam metadata sumber terlindung mereka.

Tenant 1 menyenaraikan `offline_access` dan `refresh_token` geran, tetapi dalam
senario ini, ia memilih untuk tidak mengeluarkan token. Ia memberikan `notes:read` dan menggugurkan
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

Klien tidak mencuba semula dengan skop tambahan, dan tidak menghantar permintaan
muat semula yang tiada tokennya. Apabila token akses tamat tempoh, klien memberikan kebenaran sekali lagi
dengan skop yang sama tepat seperti yang dimintanya pada kali pertama. Lihat
[transkrip 06](transcripts/06-refresh-token-declined.md).

Dua peraturan berkaitan terpakai di seluruh makmal:

- Penyegaran tidak pernah meluaskan skop. Permintaan penyegaran yang meminta lebih daripada
  geran asal akan mendapat `invalid_scope`
  ([seksyen 6 RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  token muat semula tidak boleh beralih kepada sumber lain, dan setiap token muat semula yang diputarkan hanya boleh digunakan sekali. Skop tambahan sentiasa bermakna meminta pengguna sekali lagi.
  Skop tambahan sentiasa bermakna meminta pengguna sekali lagi.
- Token akses EMA tidak disertakan dengan token muat semula. Pelayan kebenaran
  "SEPATUTNYA TIDAK memulangkan Token Muat Semula" untuk ID-JAG, dan klien mendapatkan
  ID-JAG baharu apabila token akses tamat tempoh
  ([seksyen 4.4.3 ID-JAG](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Semak tiga penerbit berbeza

"Penerbit" muncul dalam tiga semakan berasingan, dan setiap satunya menghentikan serangan yang berbeza
:

| Semakan | Bandingkan | Dengan | Peraturan | Jika tidak sepadan |
| --- | --- | --- | --- | --- |
| Penerbit metadata | `issuer` dalam dokumen metadata | Penerbit yang digunakan untuk membina URL | [seksyen 3.3 RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Jangan gunakan metadata |
| Penerbit respons kebenaran | `iss` dalam hala semula kembali ke aplikasi anda | Penerbit yang anda hantar pengguna kepadanya | [seksyen 2.4 RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Jangan tebus kod dan jangan paparkan ralat |
| Penerbit token akses | `iss` tuntutan dalam token | Pelayan kebenaran pelayan MCP sendiri | [seksyen 4 RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

Semakan kedua menghentikan serangan kekeliruan, apabila pelayan kebenaran berniat jahat
memperdaya aplikasi anda supaya menghantar kod pelayan lain kepadanya. Klien MCP "**MESTI**
melaksanakan pengesahan dalam Seksyen 2.4 RFC9207 sebelum menghantar
kod kebenaran ke mana-mana titik akhir token", dan membandingkannya menggunakan perbandingan rentetan mudah
, tanpa menyamakan huruf besar-kecil atau menormalkan garis miring di hujung
([Pengesahan respons kebenaran](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` dalam respons | Tindakan klien |
| --- | --- | --- |
| `true` | Ada | Bandingkan dengan penerbit yang direkodkan |
| `true` | Tiada | Tolak respons |
| `false` atau tiada | Ada | Bandingkan dengan penerbit yang direkodkan |
| `false` atau tiada | Tiada | Teruskan |

Ujian makmal menjalankan setiap baris jadual itu terhadap
`validate_authorization_response_iss`MCP Python SDK, dan menyemak bahawa ketidakpadanan menghentikan
klien sebelum sebarang permintaan token. Contoh TypeScript dalam
[keselamatan MCP](../../02-Security/samples/cimd-dcr-auth/README.md) mempunyai semakan yang sama
dalam
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
"ketidakpadanan penerbit mesti menghentikan proses sebelum pertukaran token".

> [!WARNING]
> Subjek token tidak memberitahu anda siapa yang mengeluarkannya. ID-JAG dan token akses
> kedua-duanya berkaitan dengan `00u-alice`. Sentiasa semak `iss`, `aud`, dan `typ`
> bersama-sama, dan percayai hanya penerbit yang anda konfigurasikan.

## Daftar sekali bagi setiap pelayan kebenaran

Klien yang menyokong setiap pilihan "**SEPATUTNYA**" mendaftar mengikut urutan ini
([Pendaftaran klien](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Maklumat klien yang telah didaftarkan terlebih dahulu untuk pelayan kebenaran itu.
2. Dokumen Metadata ID Klien (CIMD), apabila pelayan kebenaran menetapkannya
   `client_id_metadata_document_supported`.
3. Pendaftaran Klien Dinamik (DCR), yang telah ditamatkan dan dikekalkan untuk
   keserasian ke belakang.
4. Tanya pengguna.

Bukti kelayakan adalah milik pelayan kebenaran yang mengeluarkannya. Klien
"**MESTI** mengaitkan bukti kelayakan tersebut dengan pelayan kebenaran khusus
yang mengeluarkannya, dengan kunci berupa `issuer` pengecam pelayan kebenaran itu", dan
"**MESTI TIDAK** menggunakan semula bukti kelayakan klien daripada pelayan kebenaran lain"
(halaman yang sama, Pengikatan Pelayan Kebenaran).

Dalam [transkrip 07](transcripts/07-client-registration.md), pelayan nota
beralih daripada Tenant 1 kepada Tenant 2. Tiga klien desktop menyimpan `notes-desktop`,
yang dikeluarkan oleh Tenant 1, jadi tiada satu pun menghantarnya kepada Tenant 2:

- Klien CIMD menggunakan ID klien HTTPS, yang berfungsi pada mana-mana pelayan kebenaran
  yang menyokong CIMD. Ia tidak pernah memanggil titik akhir pendaftaran.
- Klien DCR yang tidak menyertakan `application_type` ditolak, kerana OIDC
  menganggapnya sebagai `web` dan aplikasi `web` tidak boleh menggunakan URI hala semula gelung balik. Klien DCR
  klien "**MESTI** menyatakan URI yang sesuai `application_type`".
- Klien DCR yang menghantar `application_type: "native"` berjaya, lalu menyimpan
  ID klien baharu di bawah penerbit Tenant 2.

DCR juga tidak boleh mencipta identiti perkhidmatan. Pelayan kebenaran dalam
makmal ini hanya mendaftarkan klien awam dengan geran `authorization_code` dan
`refresh_token` , dan dokumen CIMD tidak boleh memberikan geran itu kepada dirinya sendiri
`client_credentials`.

## Hantar metadata permintaan yang boleh disemak oleh pelayan

Setiap permintaan MCP dalam transkrip membawa `Mcp-Method` dan `Mcp-Name`
pengepala bersama isi JSON-RPC
([HTTP Boleh Strim](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
Pelayan MCP lekapan ujian menyemak token, kemudian menolak permintaan yang pengepalanya
tidak sepadan dengan isi kandungannya dengan HTTP `400` dan ralat JSON-RPC `-32020`, sebelum ia
menjalankan sebarang alat. Klien
juga menghantar versi protokol dan maklumat kliennya dalam `_meta` pada setiap
permintaan, kerana tiada sesi yang mengingatinya.

## Jalankan makmal

Ikuti [penyelesaian Python](solution/python/README.md) untuk membuat persediaan, kemudian jalankan
demo daripada `solution/python`:

```powershell
python -W error demo.py
```

Demo menjalankan lapan senario dan mencetak satu laporan JSON. Transkrip HTTP yang dikomit
menunjukkan permintaan yang sama pada wayar:

| Transkrip | Perkara yang perlu diperhatikan |
| --- | --- |
| [01 Pewakilan pengguna](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` dalam hala semula, peningkatan tahap kebenaran kepada `notes:read notes:write` |
| [02 Kelayakan klien](transcripts/02-client-credentials.md) | Pengesahan klien, `sub` sama dengan `client_id`, `403 user_delegation_required` |
| [03 Kebenaran terurus perusahaan](transcripts/03-enterprise-managed-authorization.md) | Pertukaran token `audience`, geran pembawa JWT, ID-JAG ditolak oleh pelayan MCP |
| [04 Sambungan tidak diiklankan](transcripts/04-extension-not-advertised.md) | Tiada permintaan IdP, gunakan sandaran kepada aliran kod kebenaran |
| [05 Penemuan penerbit yang mempunyai laluan](transcripts/05-pathful-issuer-discovery.md) | Dua `404` jawapan, kemudian metadata pada URL ketiga |
| [06 Token muat semula ditolak](transcripts/06-refresh-token-declined.md) | `offline_access` diminta, `notes:read` diberikan, kebenaran semula |
| [07 Pendaftaran klien](transcripts/07-client-registration.md) | CIMD, permintaan DCR yang ditolak, kemudian `application_type` `native` |

### Output yang dijangka

Laporan ini diringkaskan di sini: beberapa kunci ditinggalkan dan setiap nilai yang ditunjukkan
sepadan tepat dengan demo. Ujian membandingkan blok ini dengan `demo.py`.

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

## Sahkan tingkah laku

Daripada `solution/python`, jalankan:

```powershell
python -W error -m pytest -q
```

Jangkakan 33 ujian lulus. Setiap ujian berakhir dengan audit yang membaca log
permintaan, mengesahkan setiap token yang dikeluarkan atau diterima, dan menyemaknya
berdasarkan had yang ditetapkan dalam konfigurasi: skop yang ditakrifkan oleh setiap pelayan MCP, had setiap
perkhidmatan dan dasar IdP setiap kumpulan. Token muat semula juga disemak
berdasarkan geran asalnya. Jadi tiada ujian boleh lulus jika mana-mana aliran secara senyap
meluaskan akses, dan ujian meta membuktikan bahawa audit mengesan setiap jenis peluasan.

| Kriteria | Ujian |
| --- | --- |
| Penerbit dan khalayak dalam rajah pertukaran ID-JAG sepadan dengan token sebenar | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Penerbit dan khalayak dalam rajah kontrak kelayakan klien sepadan dengan token sebenar | `test_c1_client_credentials_contract_issuers_and_audiences` |
| Jadual identiti perkhidmatan berbanding delegasi pengguna sepadan dengan lekapan ujian | `test_c2_service_identity_versus_user_delegation_table` |
| Metadata setempat sahaja, dengan soket dilumpuhkan | `test_c3_all_metadata_comes_from_local_fixtures` |
| Penerbit dengan laluan: penyisipan, kemudian penambahan, mengikut tertib SEP-2351 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| Pelayan kebenaran menolak token muat semula, dan klien membuat kebenaran semula dengan skop yang sama | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Delegasi pengguna dengan PKCE dan `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Tiga khalayak yang berbeza, dan pelayan MCP tidak pernah menerima ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Token dengan khalayak yang salah ditolak | `test_wrong_audience_token_rejected` |
| Sandaran apabila EMA tidak diiklankan | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Kelayakan klien tidak disokong | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` ketidakpadanan ditolak sebelum permintaan token | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Tiga semakan penerbit yang berbeza | `test_three_issuer_checks_are_distinct` |
| Token muat semula tidak pernah meluaskan skop | `test_refresh_never_broadens_scope` |
| EMA memperbaharui dengan ID-JAG baharu, bukan token muat semula | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| Pelayan kebenaran menolak ID-JAG yang tidak sah: `aud`, `resource`, `client_id`, `typ`, atau kunci tandatangan yang salah, telah tamat tempoh, tiada subjek, atau skop yang melangkaui ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| IdP menguatkuasakan dasar kumpulan dan peraturan khalayak semasa pertukaran token | `test_idp_enforces_policy_on_token_exchange` |
| Kelayakan klien kekal dalam had setiap perkhidmatan | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Kedua-dua titik akhir token menolak berbilang kaedah pengesahan klien dengan HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` dan `Mcp-Name` mesti sepadan dengan isi kandungan | `test_mcp_request_headers_must_match_body` |
| Kelayakan dikunci mengikut penerbit | `test_credentials_keyed_by_issuer_after_server_moves` |
| Tertib pendaftaran, CIMD dan DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| Pembekal SDK Python MCP berfungsi dengan lekapan ujian | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| Audit mengesan peluasan | `test_audit_detects_each_kind_of_broadening` |
| Transkrip dan README ini sepadan dengan lekapan ujian | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

Port [TypeScript](solution/typescript/README.md) menjalankan ujian dengan
audit yang sama. Daripada `solution/typescript`, jalankan `npm ci`, `npm run build`, dan
`npm test`. Semua ini meliputi tiga khalayak, penolakan khalayak yang salah,
sandaran dan kegagalannya yang bersih, `iss` ketidakpadanan
RFC 9207, token muat semula yang ditolak, penemuan penerbit dengan laluan dan kelayakan yang dikunci mengikut penerbit.

## Cubanya dengan tenant sebenar

Untuk mengulangi makmal ini dengan pembekal identiti sebenar, semak metadata
yang diterbitkannya dahulu. Cari `authorization_grant_profiles_supported` pada pelayan kebenaran
MCP dan `identity_chaining_requested_token_types_supported`
pada IdP. Jika salah satunya tiada, pembekal itu tidak menyokong EMA dan klien anda
patut menggunakan sandaran seperti dalam transkrip 04. Kemudian bandingkan token yang dinyahkod
dengan jadual dalam [Setiap token dalam makmal](#every-token-in-the-lab).

> [!NOTE]
> Makmal ini belum dijalankan dengan Microsoft Entra ID, Okta atau mana-mana
> IdP hos yang lain. Sama ada pembekal tertentu mengeluarkan ID-JAG, dan dengan tuntutan yang mana, adalah
> **BELUM DISAHKAN** di sini. Pelajaran [Entra ID](../mcp-security-entra/README.md)
> menunjukkan persediaan delegasi pengguna yang berfungsi dengan tenant sebenar.

## Perkara yang tidak disahkan oleh makmal ini

Perkara berikut berada di luar skop ujian yang dijalankan, dan setiap satunya ditandakan **BELUM DISAHKAN**:

- Tingkah laku pembekal identiti sebenar, termasuk Microsoft Entra ID dan Okta.
- Rangkaian dan TLS sebenar. Semua permintaan ialah panggilan fungsi dalam proses.
- Bahagian makmal Python yang tidak diulangi oleh port TypeScript, seperti
  ujian pembekal SDK serta pendaftaran CIMD dan DCR. README-nya menyenaraikannya.
- Pemeriksaan lint Markdown dan pemaparan Mermaid bagi README ini.
- Pematuhan penuh pelayan MCP. Pelayan lekapan ujian hanya menjawab `tools/call` sahaja.
  Objek capabilities-nya ialah objek yang akan dibawa oleh hasil `server/discover` ,
  tetapi ia tidak menyediakan kaedah `server/discover` .
- Pernyataan SAML atau token muat semula IdP sebagai subjek pertukaran token.
- Pengurusan kunci pengeluaran. Lekapan ujian menjana kunci sementara semasa permulaan.

## Hubung kait dengan pelajaran lain

- [Keselamatan MCP](../../02-Security/README.md) memperkenalkan OAuth untuk MCP dan mempunyai
  sampel CIMD dan DCR TypeScript.
- [Entra ID](../mcp-security-entra/README.md) mengeluarkan token akses Entra generik
  untuk delegasi pengguna. Ia tidak menunjukkan pertukaran ID-JAG.
- [Demo OAuth 2.0](../mcp-oauth2-demo/README.md) menjalankan pelayan kebenaran Spring
  dengan `client_credentials`. Ia mendahului kontrak sambungan
  kelayakan klien, seperti khalayak tuntutan klien.

## Asal usul sumber

Disemak pada 2026-12-03 berdasarkan halaman terbitan di bawah. Kedua-dua sambungan
kebenaran disenaraikan sebagai **Stabil** dalam
[gambaran keseluruhan sambungan](https://modelcontextprotocol.io/extensions/overview).

### Sumber normatif

| Topik | Sumber | Status |
| --- | --- | --- |
| EMA: pertukaran token `audience` dan `resource` (MESTI), khalayak token akses (MESTI), penemuan melalui `authorization_grant_profiles_supported` | [Gambaran keseluruhan EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [Spesifikasi EMA 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) seksyen 4, 5.1, 6 | SEP-990, Stabil |
| Format ID-JAG, `typ` `oauth-id-jag+jwt`, tiada token muat semula (SEPATUTNYA TIDAK), metadata IdP | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) seksyen 4.4.1, 4.4.3, 7 | Draf Internet IETF |
| Kelayakan klien: tuntutan `iss`, `sub`, dan `aud` (penerbit sahaja), keupayaan klien dalam `_meta`, pengiklanan pilihan oleh pelayan | [Kelayakan Klien OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [spesifikasi 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, Stabil |
| Sambungan adalah pilihan ikut serta; gunakan sandaran atau tolak jika tidak disokong | [Gambaran keseluruhan sambungan](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Semasa |
| Tertib penemuan penerbit dengan laluan (MESTI), penerbit metadata yang tepat (MESTI) | [Penemuan pelayan kebenaran](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (BOLEH), tiada token muat semula yang diandaikan (MESTI TIDAK), bukan dalam metadata sumber (SEPATUTNYA TIDAK) | [Token muat semula](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| Permintaan peningkatan tahap meminta gabungan skop | [Aliran kebenaran peningkatan tahap](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Pengesahan `iss` respons kebenaran (MESTI), tiada penyeragaman (MESTI TIDAK) | [Pengesahan respons kebenaran](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Tertib pendaftaran (SEPATUTNYA), `application_type` (MESTI), kelayakan dikunci mengikut penerbit (MESTI) | [Pendaftaran klien](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR tidak digunakan lagi |
| Token muat semula tidak boleh meluaskan skop | [RFC 6749 seksyen 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| URL metadata dan penerbit sepadan | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) seksyen 3.1 dan 3.3 | RFC |
| Token akses `typ` `at+jwt` dan `iss` dan `aud` semakan | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) seksyen 4 | RFC |
| Pertukaran token, geran pembawa JWT dan tuntutan klien, PKCE, penunjuk sumber, metadata sumber terlindung | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Amalan makmal, bukan spesifikasi

- Ralat `user_delegation_required` serta peraturan yang melarang token perkhidmatan daripada
  memanggil alat pengguna ialah dasar pelayan makmal ini.
- Dasar kumpulan IdP, had skop bagi setiap perkhidmatan dan pilihan
  pelayan kebenaran untuk menggugurkan `offline_access` ialah tetapan lekapan ujian.
- Membuat kebenaran semula dengan skop yang sama selepas token muat semula ditolak ialah amalan
  selamat yang berpandukan MESTI TIDAK di atas. Spesifikasi tidak
  menetapkan tindakan seterusnya yang perlu diambil oleh klien.
- Menolak ID klien yang sepadan dengan subjek pengguna, menolak tuntutan yang digunakan semula
  dan mengehadkan tempoh hayat tuntutan kepada 300 saat ialah pilihan
  pengukuhan keselamatan.
- `X-Fixture-User` digunakan sebagai pengganti sesi pelayar. Pelayan kebenaran sebenar
  menggunakan kuki dan halaman log masuk.

Kembali ke [Topik lanjutan](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->