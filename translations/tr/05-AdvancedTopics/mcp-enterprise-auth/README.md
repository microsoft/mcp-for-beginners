# Bu belirteci kim verdi ve belirteç kimin için?

> Bu ders şu sürümü hedefler: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Her erişim belirteci iki soruyu yanıtlar: belirteci kim verdi ve belirteç kimin için?
Bu laboratuvarda, bir MCP sunucusu için belirteç almanın üç yolunu yan yana, yerel test düzenekleri üzerinde çalıştıracaksınız.
Ardından her belirtecin verenini (`iss`), konusunu
(`sub`)ve hedef kitlesini (`aud`)inceleyecek, sunucuların bu sorulardan birine yanlış yanıt veren belirteçleri reddettiğini göreceksiniz.
Bunu bir ofis binası gibi düşünün.

Bir **ziyaretçi kartı** kullanıcı yetkilendirmesidir: resepsiyon
misafir oturum açtıktan sonra tek bir misafir ve tek bir kat için kart basar. Bir **teslimat
aracı geçiş kartı** istemci kimlik bilgileriyle yetkilendirmedir: bir aracın içeri girmesini sağlar ama aracı kullanan bir kişi yoktur,
bu nedenle hiç kimsenin ofisini açamaz. Bir **çalışan kartı** merkez
ofis tarafından verilen, Kurumsal Tarafından Yönetilen Yetkilendirmedir (EMA): merkez ofis
çalışanın kimliğini doğrular, yerel resepsiyon da bu mektubu bir kat kartıyla değiştirir. Hiç kimse
bir kapıyı doğrudan açmak için merkez ofisin mektubunu kullanmaz.

Laboratuvarda iki Kararlı yetkilendirme uzantısı, istemcilerin meta verileri bulma biçiminde bir değişiklik
ve belirteçlerin kötüye kullanılmasını önleyen denetimler ele alınır:

- [Kurumsal Tarafından Yönetilen Yetkilendirme](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, Kararlı)
- [OAuth İstemci Kimlik Bilgileri](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, Kararlı)
- [Yetkilendirme sunucusu keşfi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  yol içeren verenler için (SEP-2351)
- [Yenileme belirteçleri](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  yetkilendirme sunucusunun vermeyi reddedebileceği (SEP-2207)
- Yetkilendirme yanıtı veren denetimleri
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), ve istemci
  kimlik bilgilerinin veren başına saklanması

> [!IMPORTANT]
> Buradaki her şey eğitim amaçlı bir test düzeneğidir. Kimlik sağlayıcı, yetkilendirme
> sunucuları ve MCP sunucuları, geçici ES256 anahtarları ve sabit bir saat kullanarak belirteç imzalayan Python nesneleridir.
> İstekler hiçbir zaman süreç dışına çıkmaz. Bu test düzeneklerini üretim ortamına
> taşımayın. Bunun yerine kendi kimlik sağlayıcınızı ve MCP SDK'sını kullanın.

## Öğrenme hedefleri

- Üç akışı çizin: yetkilendirme kodu ve PKCE ile kullanıcı yetkilendirmesi,
  makineden makineye (M2M) istemci kimlik bilgileri uzantısıyla ve EMA ile
  bir kimlik beyanının erişim belirteciyle değiştirilmesi.
- Her akıştaki her belirtecin verenini, konusunu ve hedef kitlesini belirtin;
  ID belirtecinin, ID-JAG'in ve erişim belirtecinin neden üç
  farklı hedef kitlesi olduğunu açıklayın.
- Bir hizmet kimliğini, kurumsal kimlik sağlayıcısı aracılığıyla yetkilendirilmiş bir kullanıcıyla karşılaştırın
  kimlik sağlayıcısı (IdP).
- Bir yetkilendirme sunucusunun uzantıyı duyurmadığını saptayın ve
  temel akışa geri dönün ya da düzgün biçimde başarısız olun.
- MCP'nin istediği sırayla, yol içeren bir veren için meta veri URL'lerini oluşturun.
- Daha fazla erişim istemeden, yenileme belirteci vermeyi reddeden bir yetkilendirme sunucusunu
  idare edin.
- Üç veren denetimini birbirinden ayırt edin: meta veri vereni, yetkilendirme yanıtı
  vereni ve erişim belirteci vereni.
- İstemci kimlik bilgilerini yetkilendirme sunucusu vereni anahtarına göre saklayın ve
  önerilen sırayla kaydedin.

## Ön koşullar

OAuth bölümlerini okuyun: [MCP güvenliği](../../02-Security/README.md).
[Entra ID dersi](../mcp-security-entra/README.md) ve
[OAuth 2.0 demosu](../mcp-oauth2-demo/README.md) gerçek bir kiracıyı ve bir Spring yetkilendirme sunucusunu gösterir.
Bu laboratuvarda ikisine de gerek yoktur.

| Dil | Çalışma zamanı | Sabitlenmiş SDK | Talimatlar |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python çözümü](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Yok; TypeScript `6.0.3` derleme için | [TypeScript çözümü](solution/typescript/README.md) |
| HTTP | Herhangi bir Markdown görüntüleyici | Yok | [Dökümler](#run-the-lab) |

Bulut kaynaklarına, hesaplara veya ağ erişimine gerek yoktur. TypeScript
uyarlaması, aynı yerel verenlerle temel sözleşmeyi çalıştırır. Her Python testini
tekrarlamaz; README'ye bakın.

60 ila 90 dakika ayırın.

## Taraflarla tanışın

| Taraf | Tanımlayıcı | Rol |
| --- | --- | --- |
| Kurumsal IdP | `https://idp.example.com` | Kullanıcıların oturumunu açar ve ID belirteçleri ile ID-JAG'ler verir |
| MCP yetkilendirme sunucusu, kiracı 1 | `https://auth.example.com/tenant1` | Her iki MCP sunucusu için erişim belirteçleri verir. Vereninin bir yolu vardır. |
| MCP yetkilendirme sunucusu, kiracı 2 | `https://auth.example.com/tenant2` | Yalnızca notlar sunucusu taşındığında kullanılır |
| MCP sunucusu A | `https://mcp.example.com/notes` | Not araçları: `list_my_notes`, `create_note`, `index_stats` |
| MCP sunucusu B | `https://mcp.example.com/reports` | Raporlar aracı: `nightly_summary` |
| Kullanıcılar | `00u-alice` (finans), `00u-bob` (satış) | Kurumsal ilke, finans ekibine okuma ve yazma, satış ekibine yalnızca okuma izni verir |

İstemciler `notes-desktop` (kullanıcının oturum açtığı bir masaüstü uygulaması),
`notes-agent` (kurumsal IdP'nin kimliğini doğruladığı bir yapay zekâ aracısı)ve iki hizmetten oluşur;
kullanıcıları yoktur: `notes-indexer` ve `nightly-report-bot`.

## Erişim belirteci almanın üç yolu

### Yetkilendirme kodu ve PKCE ile kullanıcı yetkilendirmesi

Bu, temel MCP akışıdır. Alice bir masaüstü uygulaması kullanır. Uygulama, tarayıcısını PKCE meydan okumasıyla birlikte MCP yetkilendirme sunucusuna yönlendirir
PKCE meydan okumasıyla
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) ve bir `resource`
parametresiyle ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) MCP sunucusunu belirten.
Geri dönen erişim belirteci Alice hakkındadır ve o tek sunucu içindir.
sunucu.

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

Şu durumda `create_note` döndürür `403 insufficient_scope`, uygulama
[ek güvenlik doğrulama akışını](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
önceden istediği kapsamlarla meydan okumanın
belirttiği kapsamların birleşimini ister (SEP-2350). Bkz. [döküm 01](transcripts/01-user-delegation.md).

### İstemci kimlik bilgileri uzantısıyla makineler arası iletişim

Gece çalışan bir işin kullanıcısı yoktur. İmzalı bir istemci
beyanı ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) kullanarak kendi kimliğini kanıtlar ve
grant'ini `client_credentials` kullanır. Tarayıcı da onay ekranı da yoktur.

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

Bkz. [döküm 02](transcripts/02-client-credentials.md). Ayrıca şunu da gösterir:
`notes-indexer`, istemci sırrıyla kimlik doğrulayan ikinci bir hizmet.

### Kurumsal tarafından yönetilen yetkilendirme

Alice, şirketinin IdP'si aracılığıyla bir yapay zekâ aracısında zaten oturum açmıştır; bu nedenle aracı onun ID belirtecini tutar.
Aracı, IdP'den bu ID belirtecini bir
Identity Assertion JWT Authorization Grant (ID-JAG) ile değiştirmesini ister
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Ardından
ID-JAG'i JWT taşıyıcı grant'iyle MCP yetkilendirme sunucusuna sunar. Alice
bir onay ekranı görmez; aracının neler yapabileceğine IdP'nin ilkesi karar verir.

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

Bkz. [döküm 03](transcripts/03-enterprise-managed-authorization.md). Son
isteğinde ID-JAG doğrudan MCP sunucusuna gönderilir ve sunucu bunu reddeder.

## Her belirtecin verenini ve hedef kitlesini okuyun

### ID-JAG değişiminde verenler ve hedef kitleler

Üç belirteç, iki veren, üç hedef kitle. Her belirteç yalnızca bir sonraki
atlamada geçerlidir. Etiketler test düzeneğindeki gerçek talep değerleridir; bir test
bunları ağ üzerinden iletilen belirteçlerle karşılaştırır.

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

- Şu belirtecin **ID belirtecinin**'hedef kitlesi SSO istemcisidir (`notes-agent-sso`). Bu,
  Alice'in aracıda oturum açtığını kanıtlar. Başka hiçbir yerde işe yaramaz.
- Şu belirtecin **ID-JAG'in**'hedef kitlesi MCP yetkilendirme sunucusunun verenidir. EMA
  belirtimi, belirteç değişiminde `audience` "**MUST** değerinin Resource Authorization Server'ın veren
  tanımlayıcısı olması gerektiğini söyler; `resource`varsa,
  "**MUST** değeri MCP Server'ın Resource Identifier'ı olmalıdır
  ([EMA bölümü 4](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- Şu belirtecin **erişim belirtecinin**'hedef kitlesi MCP sunucusudur. Yetkilendirme sunucusu
  "**MUST**" belirteci "şu tarafından tanımlanan MCP Server ile `resource` talebindeki
  sınırlamalıdır" (EMA bölümü 5.1).

MCP sunucusu yalnızca kendi `at+jwt` belirteçlerini
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) yetkilendirme sunucusundan ve kendisini hedef kitle olarak belirtenleri kabul eder.
Bu yüzden Alice her ikisinin de konusu olsa bile ID-JAG'i hiçbir zaman kabul etmez.
de.

### İstemci kimlik bilgileri sözleşmesindeki verenler ve hedef kitleler

M2M'de istemci kendi beyanını oluşturur ve hiçbir yerde kullanıcı bulunmaz.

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

İstemci kimlik bilgileri uzantısı, beyanın `iss` ve `sub` değerlerinin
istemci kimliği olduğunu, `aud` değerinin ise yetkilendirme sunucusunun veren tanımlayıcısı olduğunu söyler; bu,
"tek değer"dir, belirteç uç noktası URL'si değildir
([OAuth İstemci Kimlik Bilgileri](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
Test düzeneği, belirteç uç noktasına gönderilmiş bir beyanı reddeder ve
yeniden oynatılmış bir beyanı da reddeder.

### Laboratuvardaki her belirteç

| Belirteç | Veren (`iss`) | Konu (`sub`) | Hedef kitle (`aud`) | Kimin adına işlem yapar | Kim tarafından denetlenir |
| --- | --- | --- | --- | --- | --- |
| Kullanıcı yetkilendirmesi erişim belirteci | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, şu aracılığıyla: `notes-desktop` | MCP sunucusu A |
| İstemci beyanı | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Hiç kimse. İstemcinin kimliğini kanıtlar. | MCP yetkilendirme sunucusu |
| İstemci kimlik bilgileri erişim belirteci | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | Hizmetin kendisi | MCP sunucusu B |
| ID belirteci | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Aracıda oturum açan Alice | Aracı |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice, şu aracılığıyla: `notes-agent` | MCP yetkilendirme sunucusu |
| EMA erişim belirteci | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, şu aracılığıyla: `notes-agent` | MCP sunucusu A |

Sunucu B için bir belirteç, sunucu A'da reddedilir. Hedef kitlesinde her iki
sunucunun da bulunduğu bir belirteç, kiracı 2'den gelen bir belirteç ve kök vereni
`https://auth.example.com`belirten bir belirteç de reddedilir; süresi dolmuş bir belirteç de. Her biri
`401 invalid_token`.

## Hizmet kimliği ve kullanıcı yetkilendirmesi

Her iki uzantı da tarayıcıyı devre dışı bırakır; bu yüzden karıştırılmaları kolaydır. Fark,
belirtecin kimin hakkında olduğudur. Burada, `notes-indexer` istemci kimlik bilgilerini kullanır ve
`notes-agent` aynı notlar sunucusuna karşı EMA kullanır.

| Soru | İstemci kimlik bilgileri (hizmet kimliği) | Kurumsal tarafından yönetilen yetkilendirme (kullanıcı yetkilendirmesi) |
| --- | --- | --- |
| Uzantı | `io.modelcontextprotocol/oauth-client-credentials` (Kararlı) | `io.modelcontextprotocol/enterprise-managed-authorization` (Kararlı) |
| Kim başlatır | Kullanıcının bulunmadığı zamanlanmış bir iş | Oturum açtığı yapay zekâ aracısı aracılığıyla Alice |
| Çağıranın kimliğini kim doğrular | İstemcinin kendisi; bir sır veya imzalı bir beyanla | Alice hakkındaki ID-JAG ile kurumsal IdP |
| MCP yetkilendirme sunucusundaki grant | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Tarayıcı yönlendirmesi | Yok | Yok. Aracı, MCP yetkilendirme sunucusunun yetkilendirme uç noktasını hiç ziyaret etmez. |
| Erişim belirteci `sub` | `notes-indexer`, istemci | `00u-alice`, kullanıcı |
| Erişim belirteci `client_id` | `notes-indexer` | `notes-agent` |
| Erişim belirteci `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Kapsamları kim sınırlar | Yetkilendirme sunucusunun o istemci için izin verdiği kapsam (`notes:read`) | Önce kullanıcının grubuna ilişkin IdP ilkesi, ardından yetkilendirme sunucusu |
| `list_my_notes` (bir kullanıcı adına işlem yapar) | 403 `user_delegation_required` | 200, şu adına işlem yapıyor: `00u-alice` |
| `index_stats` (hizmet aracı) | 200, kullanıcı yok&#58; hizmet kendisi olarak hareket eder | 200, adına hareket ettiği `00u-alice` |
| Yenileme belirteci | Yok&#46; Aynı kimlik bilgileriyle yeni bir belirteç isteyin&#46; | Yok&#46; IdP&#39;den yeni bir ID&#45;JAG alın&#46; |

İstemci kimlik bilgileri belirtecinin `sub` şuna eşittir `client_id`&#46; Not sunucusu
bunu &#34;kullanıcı yok&#34; olarak değerlendirir ve bir kullanıcı adına hareket eden araçları reddeder&#46; Bu, uzantıdan kaynaklanan bir kural değil, bu laboratuvardaki sunucu
politikasıdır&#46; Sunucunuz, bir hizmetin hangi araçları çağırabileceğine karar verir&#46; Kullanıcıyla eşleşen bir istemci kimliğinin
o kullanıcıymış gibi hareket etmesine asla izin vermeyin; bu laboratuvardaki yetkilendirme sunucusu böyle bir istemciyi
kaydetmeyi
reddeder&#46;

EMA üzerinden de aynı ilke geçerlidir&#46; Bob satış ekibinde olduğundan IdP ona yalnızca
`notes:read` verir&#46; `create_note` istediğinde, `notes:write`, aracı
yetkilerini yükseltmeye çalışır; IdP yine de yalnızca okuma izni verir ve aracı
`403 insufficient_scope` ile durur, yeniden denemez&#46;

## Uzantı için anlaşın, yoksa yedek davranışa geçin

Uzantılar isteğe bağlıdır&#58; &#34;Uzantılar isteğe bağlıdır ve varsayılan olarak hiçbir zaman etkin değildir&#34;
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Her taraf neleri desteklediğini belirtir&#58;

- İstemci uzantıyı her isteğin
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`alanında listeler&#46;
  dökümlerinde bu, her `tools/call`.
- EMA için istemci, MCP yetkilendirme sunucusunun meta verilerinde
  `urn:ietf:params:oauth:grant-profile:id-jag` içindeki
  `authorization_grant_profiles_supported` (EMA bölüm 6)bölümünü ve IdP&#39;nin
  meta verilerinde `urn:ietf:params:oauth:token-type:id-jag` içindeki
  `identity_chaining_requested_token_types_supported`.
- İstemci kimlik bilgileri için yetkilendirme sunucusu, `client_credentials`
  içinde `grant_types_supported`ifadesini listeler&#46; Bir MCP sunucusu da uzantıyı
  özelliklerinde `server/discover` duyurabilir; uzantı bunu isteğe bağlı ama
  önerilen olarak nitelendirir&#46;

Taraflardan biri bir uzantıyı desteklemediğinde, &#34;destekleyen tarafın
ya temel protokol davranışına geri dönmesi ya da uzantı zorunluysa isteği uygun bir
hatayla reddetmesi gerekir&#34;
([Zarif gerileme](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
Laboratuvar her iki sonucu da sınar&#58;

| Durum | İstemcinin yaptığı | Erişim izni |
| --- | --- | --- |
| Yetkilendirme sunucusu ID&#45;JAG profilini duyurmaz ve aracının yedek davranışı vardır | Temel yetkilendirme kodu akışını kullanır&#46; IdP&#39;yi hiç çağırmaz&#46; | Aynı `notes:read` isteyeceği |
| Aynısı, ancak aracı EMA&#39;yı zorunlu tutuyor | Şunu döndürür&#58; `ExtensionUnavailable` herhangi bir belirteç isteği göndermeden önce | Hiçbir şey |
| Yetkilendirme sunucusu şunu desteklemiyor&#58; `client_credentials` | Şunu döndürür&#58; `ExtensionUnavailable`&#46; Kimlik bilgisi gönderilmez&#46; | Hiçbir şey |
| MCP sunucusu istemci kimlik bilgileri uzantısını duyurmuyor | Yine de çalışır&#58; kararı yetkilendirme sunucusu meta verileri belirler | `reports:read` yalnızca |

Yedek davranışa geçmek, asla daha fazlasını istemek anlamına gelmez&#46; Yedek davranışı kullanan istemci,
MCP sunucusunun belirttiği kapsamları ister; uzantının izin vermiş olabileceği başka kapsamları değil&#46; Bkz&#46;
[04 numaralı döküm](transcripts/04-extension-not-advertised.md).

## Yol içeren bir verenin meta verilerini bulma

1&#46; kiracının veren URL&#39;sinde bir yol bulunur&#58; `https://auth.example.com/tenant1`&#46; Bir adı böyle bir URL&#39;ye yerleştirmenin
iki `/.well-known/` yolu vardır&#58;

- **Yola ekleme** iyi bilinen adı ana makine ile yolun arasına yerleştirir&#46;
- **Yolun sonuna ekleme** iyi bilinen adı yolun sonuna ekler&#46;

Yol bileşenleri içeren veren URL&#39;leri için &#34;istemciler **ZORUNLUDUR** uç noktaları aşağıdaki
öncelik sırasına göre denemeleri&#34;
([Yetkilendirme sunucusu keşfi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. Yol eklemeli OAuth 2&#46;0 yetkilendirme sunucusu meta verileri&#58;
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. Yol eklemeli OpenID Connect keşfi&#58;
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. Yolun sonuna eklemeli OpenID Connect keşfi&#58;
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

IdP gibi yolu olmayan bir veren için istemci önce
`/.well-known/oauth-authorization-server` ve ardından
`/.well-known/openid-configuration` kök düzeyinde dener&#46;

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

Test düzeneği, 1&#46; kiracının meta verilerini bu üç URL&#39;nin herhangi birinde sunabilir&#46; Ayrıca
ana makinenin kökünde, veren olarak `https://auth.example.com`
adını bildiren ve `notes:admin` kapsamı sunan sahte bir belge de sunar&#46; İstemci ilk `200`yanıtta durur; kök URL&#39;yi asla
istemez ve `issuer` değeri aradığı verenle tam olarak eşleşmeyen hiçbir belgeyi kabul etmez&#46; Belirtim, verenler farklıysa
şunu söyler&#58;
&#34;İstemci **KULLANMAMALIDIR** meta verileri&#34;&#46; MCP Python SDK&#39;sı aynı
listeyi oluşturur ve bir test ikisini karşılaştırır&#46; Bkz&#46;
[05 numaralı döküm](transcripts/05-pathful-issuer-discovery.md), burada ilk iki
URL şunu döndürür&#58; `404`.

## Yenileme belirtecine güvenmeyin

şu [yenileme belirteci kuralları](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) istemcilere izin verir, ancak bunu garanti etmez&#46; Bir istemci "**EKLEYEBİLİR** şunu
`offline_access` parametresine `scope` yetkilendirme sunucusu şunu listeliyorsa
içinde `scopes_supported`, ve "**VARSAYMAMALIDIR** yenileme belirteçlerinin verileceğini; AS bu konuda takdir yetkisini korur&#34;&#46; MCP sunucuları
EKLEMEMELİDİR "**şunu**" korumalı kaynak meta verilerine
`offline_access` &#46;

1&#46; kiracı şunları listeler&#58; `offline_access` ve `refresh_token` yetkilendirme türünü; ancak bu
senaryoda yenileme belirteci vermemeyi seçer&#46; Şunu verir&#58; `notes:read` ve şunu atlar&#58;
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

İstemci ek kapsamlarla yeniden denemez ve elinde belirteci olmayan bir yenileme
isteği göndermez&#46; Erişim belirtecinin süresi dolduğunda, ilk seferde istediği kapsamların aynısını isteyerek yeniden yetkilendirme yapar&#46; Bkz&#46;
06 numaralı döküm
[06 numaralı döküm](transcripts/06-refresh-token-declined.md).

Laboratuvarın her yerinde iki benzer kural geçerlidir&#58;

- Yenileme işlemi kapsamı asla genişletmez&#46; İlk izinden daha fazlasını isteyen bir yenileme isteği
  şu hatayı alır&#58; `invalid_scope`
  ([RFC 6749 bölüm 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  yenileme belirteci başka bir kaynağa taşınamaz ve yenilenen her yenileme belirteci yalnızca bir kez kullanılabilir&#46; Daha geniş kapsam her zaman kullanıcının yeniden onayını gerektirir&#46;
  Daha geniş kapsam her zaman kullanıcıya yeniden sormak demektir&#46;
- EMA erişim belirteçleri yenileme belirteciyle birlikte verilmez&#46; Yetkilendirme sunucusu, bir ID&#45;JAG için
  &#34;Yenileme Belirteci döndürMEMELİDİR&#34; ve erişim belirtecinin süresi dolduğunda istemci yeni bir
  ID&#45;JAG alır
  ([ID&#45;JAG bölüm 4&#46;4&#46;3](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Üç farklı vereni denetleyin

&#34;Veren&#34; üç ayrı denetimde karşımıza çıkar ve her biri farklı bir saldırıyı
engeller&#58;

| Denetim | Karşılaştırılan | Karşılaştırma hedefi | Kural | Uyuşmazlıkta yapılacak |
| --- | --- | --- | --- | --- |
| Meta veri vereni | `issuer` meta veri belgesindeki | URL&#39;yi oluşturmak için kullandığınız veren | [RFC 8414 bölüm 3&#46;3](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Meta verileri kullanma |
| Yetkilendirme yanıtı vereni | `iss` uygulamanıza geri yönlendirmedeki | kullanıcıyı yönlendirdiğiniz veren | [RFC 9207 bölüm 2&#46;4](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Kodu kullanmayın ve hatayı göstermeyin |
| Erişim belirteci vereni | `iss` belirteçteki talep | MCP sunucusunun kendi yetkilendirme sunucusu | [RFC 9068 bölüm 4](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

İkinci denetim, kötü niyetli bir yetkilendirme sunucusunun
uygulamanızı başka bir sunucunun kodunu kendisine göndermeye kandırdığı karışıklık saldırısını engeller&#46; MCP istemcileri "**ZORUNLUDUR**
yetkilendirme kodunu herhangi bir belirteç uç noktasına göndermeden önce RFC 9207 Bölüm 2&#46;4&#39;teki doğrulamayı
uygulamaları&#34; ve basit bir dize
karşılaştırması kullanmaları; harf büyüklüğünü normalleştirmeden veya sondaki eğik çizgiyi düzenlemeden karşılaştırmaları gerekir
([Yetkilendirme yanıtı doğrulaması](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` yanıtta | İstemcinin yapacağı |
| --- | --- | --- |
| `true` | Var | Kaydedilen verenle karşılaştır |
| `true` | Yok | Yanıtı reddet |
| `false` veya yok | Var | Kaydedilen verenle karşılaştır |
| `false` veya yok | Yok | Devam et |

Laboratuvarın testleri, bu tablodaki her satırı MCP Python SDK&#39;sına karşı çalıştırır
`validate_authorization_response_iss`ve bir uyuşmazlığın
istemciyi herhangi bir belirteç isteğinden önce durdurduğunu doğrular&#46; İçindeki TypeScript örneği
[MCP güvenliği](../../02-Security/samples/cimd-dcr-auth/README.md) aynı
denetimleri içerir&#58;
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
&#34;veren uyuşmazlığı, belirteç alışverişinden önce durdurmalıdır&#34;&#46;

> [!WARNING]
> Bir belirtecin konusu, onu kimin verdiğini göstermez&#46; ID&#45;JAG ve erişim
> belirteci de `00u-alice`hakkındadır&#46; Her zaman `iss`, `aud`ve `typ`
> birlikte denetleyin ve yalnızca yapılandırdığınız verenlere güvenin&#46;

## Her yetkilendirme sunucusu için bir kez kaydedin

Her seçeneği destekleyen istemciler "**ÖNERİLİR**" şu sırayla kaydolmalıdır&#58;
([İstemci kaydı](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Söz konusu yetkilendirme sunucusu için önceden kaydedilmiş istemci bilgileri&#46;
2. Bir İstemci Kimliği Meta Veri Belgesi (CIMD), yetkilendirme sunucusu
   `client_id_metadata_document_supported`.
3. Dinamik İstemci Kaydını (DCR)ayarladığında; bu kullanım dışı bırakılmıştır ve
   geriye dönük uyumluluk için tutulur&#46;
4. Kullanıcıya sorun&#46;

Kimlik bilgileri, onları veren yetkilendirme sunucusuna aittir&#46; İstemciler
"**ZORUNLUDUR** bu kimlik bilgilerini, onları veren belirli yetkilendirme sunucusuyla
yetkilendirme sunucusunun `issuer` tanımlayıcısı anahtar olarak kullanılacak şekilde ilişkilendirmeleri ve
"**YAPMAMALIDIR** farklı bir yetkilendirme sunucusundaki istemci kimlik bilgilerini yeniden kullanmaları&#34;
(aynı sayfa, Yetkilendirme Sunucusuna Bağlama).

Şurada&#58; [07 numaralı döküm](transcripts/07-client-registration.md), not sunucusu
1&#46; kiracıdan 2&#46; kiracıya geçer&#46; Üç masaüstü istemcide 1&#46; kiracının verdiği `notes-desktop`,
bulunur; bu nedenle hiçbiri bunları 2&#46; kiracıya göndermez&#58;

- CIMD istemcisi, herhangi bir yetkilendirme sunucusunda çalışan HTTPS istemci kimliğini kullanır; sunucunun CIMD&#39;yi desteklemesi yeterlidir&#46; Kayıt uç noktasını hiç çağırmaz&#46;
  Kayıt uç noktasını hiç çağırmaz&#46;
- şunu belirtmeyen bir DCR istemcisi `application_type` reddedilir; çünkü OIDC
  bunu `web` olarak değerlendirir ve bir `web` uygulaması geri döngü yönlendirme URI&#39;si kullanamaz&#46; DCR
  istemcileri "**ZORUNLUDUR** uygun bir `application_type`".
- gönderen DCR istemcisi `application_type: "native"` başarıyla kaydolur ve
  yeni istemci kimliğini 2&#46; kiracının vereni altında saklar&#46;

DCR de bir hizmet kimliği oluşturamaz&#46; Bu
laboratuvardaki yetkilendirme sunucusu yalnızca şu özelliklere sahip genel istemcileri kaydeder&#58; `authorization_code` ve
`refresh_token` izin türleri; bir CIMD belgesi kendisine
`client_credentials`.

## Sunucunun denetleyebileceği istek üst verileri gönderin

Dökümlerdeki her MCP isteği şunları taşır&#58; `Mcp-Method` ve `Mcp-Name`
JSON&#45;RPC gövdesinin yanında başlıklar
([Akışlı HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
Test düzeneğindeki MCP sunucusu belirteci denetler, ardından başlıkları gövdesiyle
eşleşmeyen bir isteği HTTP `400` ve JSON&#45;RPC hatasıyla `-32020`reddeder; bunu araçlardan herhangi birini
çalıştırmadan yapar&#46;
istemcisi de her `_meta` istekte protokol sürümünü ve istemci bilgilerini
içinde gönderir; çünkü bunları hatırlayan bir oturum yoktur&#46;

## Laboratuvarı çalıştırın

Kurulum için [Python çözümünü](solution/python/README.md) izleyin, ardından
konumundaki demoyu çalıştırın&#58; `solution/python`:

```powershell
python -W error demo.py
```

Demo sekiz senaryoyu çalıştırır ve tek bir JSON raporu yazdırır&#46; Kaydedilmiş HTTP
dökümleri aynı isteklerin ağ üzerindeki hâlini gösterir&#58;

| Döküm | Dikkat edilecekler |
| --- | --- |
| [01 Kullanıcı adına yetkilendirme](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` yönlendirmede, yetki yükseltme `notes:read notes:write` |
| [02 İstemci kimlik bilgileri](transcripts/02-client-credentials.md) | İstemci onayı, `sub` eşittir `client_id`, `403 user_delegation_required` |
| [03 Kurumsal olarak yönetilen yetkilendirme](transcripts/03-enterprise-managed-authorization.md) | Belirteç değişimi `audience`, JWT bearer izni, MCP sunucusu tarafından reddedilen ID&#45;JAG |
| [04 Uzantı duyurulmadı](transcripts/04-extension-not-advertised.md) | IdP isteği yok, yetkilendirme kodu akışına geri dönüş |
| [05 Yol içeren veren keşfi](transcripts/05-pathful-issuer-discovery.md) | İki `404` yanıtı, ardından üçüncü URL&#39;deki meta veriler |
| [06 Yenileme belirteci reddedildi](transcripts/06-refresh-token-declined.md) | `offline_access` istendi, `notes:read` verildi, yeniden yetkilendirme |
| [07 İstemci kaydı](transcripts/07-client-registration.md) | CIMD, reddedilen bir DCR isteği, ardından `application_type` `native` |

### Beklenen çıktı

Rapor burada kısaltılmıştır: bazı anahtarlar çıkarılmıştır ve gösterilen her değer
demoyla tam olarak eşleşir. Bir test bu bloğu şununla karşılaştırır `demo.py`.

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

## Davranışı doğrulama

Şu dizinden `solution/python`, çalıştırın:

```powershell
python -W error -m pytest -q
```

33 testin başarılı olmasını bekleyin. Her test, istek günlüğünü okuyan, verilen
veya kabul edilen her belirteci doğrulayan ve bunları şu sınırlara göre denetleyen
bir denetimle sona erer: her MCP sunucusunun tanımladığı kapsamlar, her
hizmetin izin verilen kapsamları ve her grubun IdP ilkesi. Yenileme ayrıca
geldiği yetkilendirmeye göre denetlenir. Böylece hiçbir test, bir akışın erişimi
sessizce genişletmesi durumunda başarılı olamaz; bir meta test de denetimin her genişletme türünü yakaladığını kanıtlar.

| Ölçüt | Test |
| --- | --- |
| ID-JAG değişim diyagramındaki verenler ve hedef kitleler gerçek belirteçlerle eşleşiyor | `test_c1_id_jag_exchange_issuers_and_audiences` |
| İstemci kimlik bilgileri sözleşmesi diyagramındaki verenler ve hedef kitleler gerçek belirteçlerle eşleşiyor | `test_c1_client_credentials_contract_issuers_and_audiences` |
| Hizmet kimliği ile kullanıcı yetkilendirmesi tablosu fikstürlerle eşleşiyor | `test_c2_service_identity_versus_user_delegation_table` |
| Yalnızca yerel meta veriler, soketler devre dışı | `test_c3_all_metadata_comes_from_local_fixtures` |
| Yollu veren: önce ekleme, sonra sonuna ekleme; SEP-2351 sırasına göre | `test_c4_pathful_issuer_insertion_then_appending_order` |
| Yetkilendirme sunucusu bir yenileme belirtecini reddeder ve istemci aynı kapsamlarla yeniden yetkilendirme yapar | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| PKCE ile kullanıcı yetkilendirmesi ve `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Birbirinden ayrı üç hedef kitle; MCP sunucusu hiçbir zaman ID-JAG kabul etmez | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Yanlış hedef kitleye sahip belirteç reddedilir | `test_wrong_audience_token_rejected` |
| EMA duyurulmadığında yedek davranış | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| İstemci kimlik bilgileri desteklenmiyor | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` uyuşmazlığı belirteç isteğinden önce reddedilir | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Üç veren denetimi birbirinden ayrıdır | `test_three_issuer_checks_are_distinct` |
| Yenileme hiçbir zaman kapsamı genişletmez | `test_refresh_never_broadens_scope` |
| EMA, yenileme belirteci yerine yeni bir ID-JAG ile yenilenir | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| Yetkilendirme sunucusu hatalı ID-JAG'leri reddeder: yanlış `aud`, `resource`, `client_id`, `typ`, imzalama anahtarı veya süresi dolmuş; konu yok ya da ID-JAG kapsamını aşan bir kapsam | `test_as_rejects_id_jag_claim_violations` |
| IdP, belirteç değişimi sırasında grup ilkesini ve hedef kitle kurallarını uygular | `test_idp_enforces_policy_on_token_exchange` |
| İstemci kimlik bilgileri her hizmet için izin verilen kapsam içinde kalır | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Her iki belirteç uç noktası da birden fazla istemci kimlik doğrulama yöntemini HTTP 400 ile reddeder `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` ve `Mcp-Name` gövdeyle eşleşmelidir | `test_mcp_request_headers_must_match_body` |
| Veren bazında anahtarlanan kimlik bilgileri | `test_credentials_keyed_by_issuer_after_server_moves` |
| Kayıt sırası, CIMD ve DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| MCP Python SDK sağlayıcıları fikstürlerle çalışır | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| Denetim, kapsamın genişletilmesini yakalar | `test_audit_detects_each_kind_of_broadening` |
| Dökümler ve bu README fikstürlerle eşleşiyor | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

TypeScript [bağlantı noktası](solution/typescript/README.md) testleri aynı
denetimle çalıştırır. Şu dizinden `solution/typescript`, çalıştırın `npm ci`, `npm run build`ve
`npm test`. Üç hedef kitleyi, yanlış hedef kitle reddini,
yedek davranışı ve temiz başarısızlık durumunu, RFC 9207 `iss` uyuşmazlığını, reddedilen
yenileme belirtecini, yollu keşfi ve veren bazında anahtarlanan kimlik bilgilerini kapsarlar.

## Gerçek bir kiracıyla deneyin

Laboratuvarı gerçek bir kimlik sağlayıcısına karşı tekrarlamak için önce yayımlanan
meta verilerini kontrol edin. Şunları arayın: `authorization_grant_profiles_supported` MCP üzerindeki
yetkilendirme sunucusunda ve IdP üzerindeki `identity_chaining_requested_token_types_supported`
değeri. Bunlardan biri eksikse sağlayıcı EMA'yı desteklemiyordur ve istemciniz
Döküm 04'teki gibi yedek davranışa geçmelidir. Ardından çözümlenen belirteçleri
şuradaki tabloyla karşılaştırın: [Laboratuvardaki her belirteç](#every-token-in-the-lab).

> [!NOTE]
> Bu laboratuvar Microsoft Entra ID, Okta veya başka bir
> barındırılan IdP ile çalıştırılmadı. Belirli bir sağlayıcının ID-JAG yayımlayıp yayımlamadığı ve hangi taleplerle yayımladığı
> **DOĞRULANMAMIŞTIR** burada. [Entra ID dersi](../mcp-security-entra/README.md)
> gerçek bir kiracıyla çalışan bir kullanıcı yetkilendirmesi kurulumunu gösterir.

## Bu laboratuvarın doğrulamadıkları

Bunlar testlerin kapsamı dışındadır ve her biri **DOĞRULANMAMIŞTIR**:

- olarak işaretlenmiştir. Microsoft Entra ID ve Okta dâhil gerçek kimlik sağlayıcılarının davranışları.
- Gerçek ağ iletişimi ve TLS. Tüm istekler süreç içi işlev çağrılarıdır.
- TypeScript bağlantı noktasının tekrarlamadığı Python laboratuvarı bölümleri; örneğin
  SDK sağlayıcı testleri ve CIMD ile DCR kaydı. README bunları listeler.
- Bu README'nin Markdown lint denetimi ve Mermaid ile işlenmesi.
- MCP sunucusunun tam uygunluğu. Fikstür sunucusu yalnızca `tools/call` yanıtını verir.
  Yetenekler nesnesi, bir `server/discover` sonucunun taşıyacağı nesnedir,
  ancak `server/discover` yöntemini sunmaz.
- Belirteç değişimi konusu olarak SAML onayları veya IdP yenileme belirteçleri.
- Üretim anahtarı yönetimi. Fikstürler başlangıçta geçici anahtarlar üretir.

## Diğer derslerle ilişkisi

- [MCP güvenliği](../../02-Security/README.md) MCP için OAuth'u tanıtır ve
  TypeScript CIMD ve DCR örneğini içerir.
- [Entra ID](../mcp-security-entra/README.md) kullanıcı yetkilendirmesi için genel Entra erişim
  belirteçleri verir. ID-JAG değişimini göstermez.
- [OAuth 2.0 demosu](../mcp-oauth2-demo/README.md) bir Spring yetkilendirme
  sunucusu çalıştırır; `client_credentials`istemci kimlik bilgileri
  uzantısının sözleşmesinden, örneğin istemci onayının hedef kitlesinden önceki bir sürümdür.

## Kaynakların kökeni

Aşağıda listelenen yayımlanmış sayfalarla 2026-12-03 tarihinde kontrol edildi. Her iki yetkilendirme
uzantısı da **Kararlı** olarak
[uzantılara genel bakış sayfasında](https://modelcontextprotocol.io/extensions/overview).

### Normatif kaynaklar

| Konu | Kaynak | Durum |
| --- | --- | --- |
| EMA: belirteç değişimi `audience` ve `resource` (ZORUNLU), erişim belirteci hedef kitlesi (ZORUNLU), keşif yoluyla `authorization_grant_profiles_supported` | [EMA'ya genel bakış](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA belirtimi 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) 4, 5.1, 6. bölümler | SEP-990, Kararlı |
| ID-JAG biçimi, `typ` `oauth-id-jag+jwt`, yenileme belirteci yok (ÖNERİLMEZ), IdP meta verileri | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) 4.4.1, 4.4.3, 7. bölümler | IETF İnternet Taslağı |
| İstemci kimlik bilgileri: onay `iss`, `sub`, ve `aud` (yalnızca veren), istemci özelliği `_meta`, isteğe bağlı sunucu duyurusu | [OAuth İstemci Kimlik Bilgileri](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [belirtimi 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, Kararlı |
| Uzantılar isteğe bağlıdır; desteklenmiyorsa yedek davranışa geçin veya isteği reddedin | [Uzantılara genel bakış](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Güncel |
| Yollu veren keşif sırası (ZORUNLU), tam meta veri vereni (ZORUNLU) | [Yetkilendirme sunucusu keşfi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (OLABİLİR), yenileme belirteci olduğu varsayılmaz (OLMAMALI), kaynak meta verilerinde bulunmaz (ÖNERİLMEZ) | [Yenileme belirteçleri](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| Üst düzeye geçiş, kapsamların birleşimini ister | [Üst düzey yetkilendirme akışı](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Yetkilendirme yanıtı `iss` doğrulaması (ZORUNLU), normalleştirme yok (OLMAMALI) | [Yetkilendirme yanıtı doğrulaması](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Kayıt sırası (ÖNERİLİR), `application_type` (ZORUNLU), veren bazında anahtarlanan kimlik bilgileri (ZORUNLU) | [İstemci kaydı](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR kullanımdan kaldırıldı |
| Yenileme kapsamı genişletemez | [RFC 6749, bölüm 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| Meta veri URL'leri ve veren eşleşmesi | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) 3.1 ve 3.3. bölümler | RFC |
| Erişim belirteci `typ` `at+jwt` ve `iss` ve `aud` denetimleri | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) 4. bölüm | RFC |
| Belirteç değişimi, JWT taşıyıcı yetkilendirme türü ve istemci onayları, PKCE, kaynak göstergeleri, korumalı kaynak meta verileri | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Belirtim değil, laboratuvar uygulaması

- Bu `user_delegation_required` hatası ve hizmet belirteçlerinin kullanıcı araçlarını çağıramayacağı kuralı
  bu laboratuvarın sunucu ilkesidir.
- IdP'nin grup ilkesi, hizmet başına kapsam izinleri ve
  yetkilendirme sunucusunun şunu düşürme tercihi `offline_access` fikstür ayarlarıdır.
- Yenileme belirteci reddedildikten sonra aynı kapsamlarla yeniden yetkilendirme yapmak, yukarıdaki
  ZORUNLU DEĞİL kuralından çıkan güvenli bir uygulamadır. Belirtim, istemcinin
  sonraki adımda ne yapacağını öngörmez.
- Kullanıcı konusuyla eşleşen bir istemci kimliğini reddetmek, yeniden oynatılan
  onayları reddetmek ve onay ömrünü 300 saniyeyle sınırlamak, güvenliği
  artırmaya yönelik tercihlerdir.
- `X-Fixture-User` bir tarayıcı oturumunun yerini tutar. Gerçek yetkilendirme sunucuları
  çerezler ve bir oturum açma sayfası kullanır.

Şuraya dön: [İleri düzey konular](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->