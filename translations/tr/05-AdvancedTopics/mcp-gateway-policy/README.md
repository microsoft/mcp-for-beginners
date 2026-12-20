# Ağ geçidi ilkeleri: ağ geçidinin gerçekten ilettiği isteği yetkilendirin

> Bu ders şu hedefi kapsar: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Birçok MCP dağıtımı, sunucunun önüne bir ağ geçidi koyar. Ağ geçidi trafiği yönlendirir,
hız sınırlar ve yetkilendirir; çoğu zaman JSON'u ayrıştırmadan. 2026-07-28'den itibaren HTTP istemcileri
JSON-RPC yöntemini, araç veya kaynak adını ve seçili araç bağımsız değişkenlerini HTTP üstbilgilerine kopyalar; böylece ağ geçitleri bunu
düşük maliyetle yapabilir. Bu üstbilgiler istemcinin beyanlarıdır, gerçekler değil. Bu laboratuvarda,
üstbilgilerin gövdeyle eşleştiğini kanıtlayan, belirtecin kimliğini doğrulayan ve ardından yetkilendirmeyi yalnızca belirteç ve ilettiği gövde üzerinden yapan, asla tek başına bir üstbilgiye göre yapmayan bir ağ geçidi oluşturacaksınız.
belirtecin kimliğini doğrulayan ve ardından yetkilendirmeyi belirteçten ve ilettiği gövdeden yapan
yetkilendirirken asla tek başına bir üstbilgiye güvenmeyen
bir ağ geçidi oluşturacaksınız.

Bir ofis binasının girişindeki danışmayı düşünün. Ziyaretçi etiketinizde "3. Kat,
Sam ile toplantı" yazıyor. Güvenlik görevlisi, etiketin ziyaretçi kayıt defterindeki rezervasyonla eşleştiğini kontrol eder,
kimlik kartınızı doğrular ve rezervasyon ile kimlik kartına göre karar verir.
Rezervasyonla uyuşmayan bir etiket sizi danışmaya geri gönderir;
etiket tek başına hiçbir kapıyı açmaz.

## Öğrenme hedefleri

- JSON-RPC yöntemini `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`ve `Mcp-Param-*`
  gövdeyle karşılaştırın ve uyuşmazlığı HTTP 400 ve `-32020`.
- Gizli olmayan bir araç bağımsız değişkenini `x-mcp-header`ile açıklama ekleyin ve belirtimin yasakladığı
  açıklamaları tanıyın.
- Kimlik doğrulamayı (imza, veren, hedef kitle, süre sonu) şundan ayrı tutun:
  yetkilendirme (kapsamlar)ve yansıtılan üstbilgilerin hiçbir zaman erişim izni vermediğini kanıtlayın.
- Bir `403 insufficient_scope` meydan okuması döndürün, ardından kapsamların birleşimini isteyen ve reddeden kullanıcıyı ele alan sınırlı bir yükseltme adımı çalıştırın.
  kapsamları isteyen ve reddeden kullanıcıyı ele alan sınırlı bir yükseltme adımı çalıştırın.
- W3C `traceparent`, `tracestate`bağlamını taşıyın ve `baggage` MCP atlaması boyunca bir
  alt sağlayıcıya iletin ve hassas verileri yolda bırakın.
- Yanıtı kaybolan bir yazma işlemini yeni bir istek kimliği ve aynı işlem anahtarıyla yeniden deneyin; böylece yazma işlemi yalnızca bir kez gerçekleşir.
  işlem anahtarıyla yeniden deneyin; böylece yazma işlemi yalnızca bir kez gerçekleşir.

## Ön koşullar

Şunları tamamlayın: [OAuth korumalı MCP selamlaması](../mcp-oauth2-demo/README.md),
[MCP araç isteklerini yönlendirme](../mcp-routing/README.md)ve
[Durumsuz istekler ve açık tanıtıcılar](../../03-GettingStarted/17-stateless-core/README.md).
şu [CIMD yetkilendirme örneği](../../02-Security/samples/cimd-dcr-auth/README.md)
bu laboratuvarın temel aldığı üstbilgi ve RFC 9207 kontrollerini tanıtır.

| Dil | Çalışma zamanı | Sabitlenmiş SDK | Yönergeler |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python çözümü](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` ve `@modelcontextprotocol/client` 2.4.0 | [TypeScript çözümü](solution/typescript/README.md) |

Bir bulut aboneliğine, gerçek bir kimlik sağlayıcısına veya üretim kimlik bilgilerine ihtiyacınız yok. Her şey
üzerinde, imzalama anahtarı bilerek herkese açık olan yerel bir verenle çalışır; bu nedenle bu anahtarı asla yeniden kullanmayın. Bu dersin sonundaki Azure API Management ilkesi `127.0.0.1` üzerinde, imzalama anahtarı bilerek herkese açık olan yerel bir verenle çalışır; bu nedenle
anahtarı asla yeniden kullanmayın. Bu dersin sonundaki Azure API Management ilkesi
isteğe bağlı, sınanmamış bir seçmelidir.

## İstek akışı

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

Her çözüm aynı dört bölümden oluşur:

| Bölüm | Python | TypeScript | Ne işe yarar |
| --- | --- | --- | --- |
| Ağ geçidi | `gateway.py` | `src/gateway.ts` | Doğrular, kimlik doğrulaması yapar, yetkilendirir, bir iz kaydı tutar ve denetlediği baytların aynısını iletir. |
| MCP sunucusu | `server.py` | `src/server.ts` | Şunları sunar: `get_forecast(region)` ve `book_slot(operation_key, region, slot)`, kapsamları yeniden denetler ve sağlayıcıyı çağırır. |
| Ana bilgisayar istemcisi | `client.py` | `src/client.ts` | Üstbilgileri yansıtır, kapsamları yükseltir, iz bağlamını iletir ve kaybolan yanıtları güvenli biçimde yeniden dener. |
| Laboratuvar vereni | `tokens.py` | `src/tokens.ts` | HS256 belirteçleri oluşturup doğrular ve sahte bir izin verme ile kod alışverişini yürütür. |

## Laboratuvarı çalıştırma

Şuradan [`solution/python`](solution/python/README.md), sabitlenmiş SDK'yı yükleyin ve
ana bilgisayar istemcisini çalıştırın. Sağlayıcıyı, MCP sunucusunu ve ağ geçidini
kullanılabilir loopback bağlantı noktalarında başlatır.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

Beklenen çıktı:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Çıktı | Ne gösterir |
| --- | --- |
| `tools/list` | Hiçbir araç hariç tutulmadığından her iki `x-mcp-header` açıklama da geçerlidir. |
| `same_trace` | Sunucunun iz kaydı, ana bilgisayarın iz kimliğini paylaşır. |
| `provider hop` | Ana bilgisayar şunu gönderdi: `tenant=contoso,user.email=alice@example.com`. Yalnızca izin verilen `tenant` üye sağlayıcıya ulaştı. |
| `step-up consent` | Belirteçte `forecast:read`vardı. `book_slot` meydan okuması şunu istedi: `slots:book`; istemci her ikisinin birleşimini istedi. |
| `book_slot` | Rezervasyon onaylandıktan sonra ağ geçidi ilk yanıtı düşürdü. Yeniden denemede yeni bir istek kimliği ve aynı işlem anahtarı kullanıldı; böylece depo ikinci bir rezervasyon oluşturmak yerine mevcut rezervasyonu yeniden oynattı. |

TypeScript çözümünde yalnızca testler bulunur. Şuradan
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Yönlendirme üstbilgilerini gövdeyle karşılaştırın

Streamable HTTP istemcisi her POST isteğinde şu üstbilgileri gönderir. Bir ağ geçidi bunları JSON'u
ayrıştırmadan okuyabilir; bu nedenle önce doğru olduklarını kanıtlamalıdır.

| Üstbilgi | Gövde kaynağı | Şu durumda zorunlu |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Her istek |
| `Mcp-Method` | `method` | Her istek |
| `Mcp-Name` | `params.name` | `tools/call` ve `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

Hiçbir şeyi adlandırmayan bir yöntem, örneğin `tools/list` veya `server/discover`, herhangi bir
`Mcp-Name`içermez; ağ geçidi de bunu kabul eder:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Geçerli bir istekle başlayıp tek bir şeyi değiştirin; ağ geçidi herhangi bir şeyi iletmeden önce isteği reddeder. Bunlar,
aynı olumsuz durumları
[2.x güvenlik örneğinin](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
sunucusuna gönderdiği durumlardır:

| Geçerli istekte yapılan değişiklik | Sonuç | Python testi |
| --- | --- | --- |
| Kaldır `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Şunu gönder `Mcp-Method: tools/list` şunu `tools/call` gövdeyle | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Gönder `tools/call` olmadan `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Gönder `resources/read` ile `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Kaldır `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Gönder `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` ile `data.supported` | `test_older_protocol_version_rejected_400_32022` |

Yukarıdaki geçerli `tools/list` isteği, `Mcp-Name`olmadan
`test_tools_list_without_mcp_name_passes`.

Şunun için `resources/read`, `Mcp-Name` URI'yi taşır; örneğin
`Mcp-Name: forecast://regions`. Düz ASCII olarak taşınamayan bir değer
şu `=?base64?...?=` yer tutucuyu kullanır ve ağ geçidi karşılaştırmadan önce değeri çözer.

Ağ geçidi denetimlerini sabit bir sırayla yürütür ve her hata isteğin
herhangi bir yere iletilmesini engeller:

1. Bir tarayıcı isteğini `Origin` (403), JSON olmayan bir gövdeyi (415)veya boyutu
   64 KB'ı aşan bir gövdeyi reddedin (413).
2. Taşıyıcı belirtecinin kimliğini doğrulayın (401).
3. Tek bir JSON-RPC isteğini ayrıştırın (`-32700` veya `-32600`).
4. yinelenen yönlendirme üstbilgisini, eksik bir `MCP-Protocol-Version`
   (`-32020`)değeri ya da ağ geçidinin desteklemediği bir sürümü reddedin (`-32022`).
5. Gövdeye göre `Mcp-Method` ve `Mcp-Name` değerlerini denetleyin (`-32020`).
6. Araç veya yöntemi ağ geçidi ilkesinde arayın. Listede olmayan her şey reddedilir.
   403 `access_denied`.
7. Her `Mcp-Param-*` üstbilgisini araç bağımsız değişkenine göre denetleyin (`-32020`).
8. Kapsamları denetleyin (403 `insufficient_scope`).
9. Bir ağ geçidi iz kaydı tutun ve doğrulanmış baytları iletin.

Gövdeyle uyuşmayan bir üstbilgi HTTP 400 ve bir JSON-RPC hatası döndürür;
örneğin:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Gizli olmayan bir bağımsız değişkeni şununla yansıtın: `Mcp-Param-Region`

Sunucu, istemcilerden bir araç bağımsız değişkenini bir `Mcp-Param-{Name}`
üstbilgisine kopyalamalarını isteyebilir. Hava tahmini bölgesi gizli olmadığından Python sunucusu bu bölgeye bir açıklama ekler:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` ardından bu özellik şemasını döndürür ve istemci her çağrıda
`Mcp-Param-Region: north` gönderir:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

Belirtim, açıklama değerinin boş olması, bir RFC 9110 belirteci olmaması
veya büyük/küçük harf duyarsız biçimde başka bir açıklamayla yinelenmesi durumunda açıklamayı geçersiz sayar. Ayrıca açıklama
bir `number`, `object`veya `array` parametresinde ya da bir özellik üzerinde
şu yollarla `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
veya `$ref`ulaşılmışsa da geçersizdir. İstemciler, geçersiz açıklaması olan bir aracı araç listelerinden çıkarmalıdır. Python SDK'sı daha da ileri gider ve aracı kaydetmeyi reddeder.
İstemciler, geçersiz açıklaması olan bir aracı araç listelerinden çıkarmalıdır. Python SDK'sı daha da ileri gider ve aracı kaydetmeyi reddeder.

> [!IMPORTANT]
> Ara sunucular, yük dengeleyiciler ve günlükler üstbilgi değerlerini görebilir. Bir
> parolaya, API anahtarına, belirtece veya kişisel veriye asla açıklama eklemeyin. Belirtim, sunucuların
> **BUNU YAPMAMASI GEREKTİĞİNİ** söyler.

Ağ geçidi ayrıca tanımadığı bir `Mcp-Param-*` üstbilgisini de belirtimin
gerektirdiği gibi iletir; ancak bu üstbilgi ilke kararlarını asla değiştirmez.

## Önce kimlik doğrulayın, sonra gövdeye göre yetkilendirin

Ağ geçidi iki ayrı denetim yürütür ve her başarısızlık için
ayrı bir test bulunur.

**Kimlik doğrulama** "Arayan kim?" sorusunu yanıtlar. Ağ geçidi şunları doğrular:
imza, `iss`, `aud`ve `exp`. Başka bir verenden gelen belirteç,
tüm kapsamları içerse bile başarısız olur; başka bir kaynak için oluşturulan belirteç de
hedef kitle bu ağ geçidinin URL'si olmak zorunda olduğundan başarısız olur. Her ikisi de hata kodu içermeyen bir 401 alır. `invalid_token`.
Belirteci olmayan bir istek, hata kodu olmadan 401 alır; ayrıca `scope` ve
`resource_metadata` istemcinin nereden başlayacağını bilmesi için:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**Yetkilendirme** "Bu çağıran, gövdenin istediğini yapabilir mi?" sorusunu yanıtlar. Ağ geçidi
araç adını gövdeden okur (ve üstbilgilerin onunla eşleştiğini doğrular) ve
gerekli kapsamı arar. `slots:admin` şunu ifade eder: `slots:book`, çünkü
sunucular kapsam hiyerarşilerini hesaba katmalıdır. Eksik bir kapsam, işlemin gerektirdiği
tüm kapsamları listeleyen tek bir meydan okuma alır:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Yansıtılan üstbilgiler hiçbir zaman yetkilendirme sağlamaz. Üstbilgileri
`get_forecast` olarak adlandıran, ancak gövdesinde `book_slot` çağrısı yapan bir istek, herhangi bir
kapsam mantığı çalışmadan önce üstbilgi denetiminde başarısız olur. Çağıranın kimliği yalnızca belirtecin `sub`
beyanından alınır. Ağ geçidi `clientInfo` bilgisini yok sayar ve yalnızca izin verilen
üstbilgilerini iletir; böylece `X-User: admin` gibi bir üstbilgi sunucuya asla ulaşmaz.

MCP sunucusu aynı belirteci yeniden doğrular ve kapsamları yeniden denetler; bu nedenle ağ geçidini atlasa bile bir istek, belirtecinin izin verdiğinden fazlasını yapamaz. Sunucu sağlayıcıyı çağırırken kullanıcının belirtecini değil, kendi kimlik bilgisini kullanır.
MCP sunucusu aynı belirteci yeniden doğrular ve kapsamları yeniden denetler; bu nedenle ağ geçidini atlasa bile bir istek, belirtecinin izin verdiğinden fazlasını yapamaz. Sunucu sağlayıcıyı çağırırken kullanıcının belirtecini değil, kendi kimlik bilgisini kullanır.
Sunucu sağlayıcıyı çağırırken kullanıcının belirtecini değil, kendi kimlik bilgisini kullanır.

## Bir kapsam eksik olduğunda yükseltme yapın

Ana bilgisayar şunu aldığında: `403 insufficient_scope`, şu işlemleri yapar:

1. Şunları okur: `scope` meydan okumasından.
2. Daha önce istediği kapsamlarla meydan okumanın istediği kapsamların birleşimini ister.
   Python'da `union_scopes()` şu öğeden `mcp.client.auth.utils` bunu yapar.
3. İzin verme işlemini yürütür. Laboratuvar vereni, testin onaylayacak, reddedecek veya yalnızca bazı kapsamları verecek şekilde ayarlayabileceği bir izin verme geri çağrısı çağırır.
   İzin verme işlemini yürütür. Laboratuvar vereni, testin onaylayacak, reddedecek veya yalnızca bazı kapsamları verecek şekilde ayarlayabileceği bir izin verme geri çağrısı çağırır.
4. Doğrular `iss` yetkilendirme yanıtındaki değeri kaydedilmiş verenle karşılaştırarak
   kodu kullanmadan önce (RFC 9207).
5. Yeni belirteç ve yeni bir istek kimliğiyle özgün isteği bir kez yeniden dener.

İstemci, her sunucu ve işlem için tek bir ek yetkilendirme adımına izin verir. Kullanıcı
reddederse istemci hata verir `StepUpDeclined`mevcut belirtecini korur ve
bu işlem için yeniden istemde bulunmaz. Eski belirtecin zaten
izin verdiği çağrılar çalışmaya devam eder. Veren yalnızca kapsamların bir kısmını verirse yeniden deneme
de başarısız olur ve istemci döngüye girmek yerine durur.

> [!NOTE]
> Laboratuvar vereni tarayıcıya yönlendirme, PKCE, keşif veya istemci
> kaydı içermez. Yalnızca onay, kapsamların birleşimi, `iss`ve yeniden deneme mantığını gösterir. Tam yetkilendirme kodu akışı için
> şu [CIMD yetkilendirme örneğini](../../02-Security/samples/cimd-dcr-auth/README.md)
> veya gerçek bir kimlik sağlayıcısını kullanın.

## MCP geçişi boyunca bir iz taşıma

Ana bilgisayar, isteğin `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

her geçişi aynı iz kimliği ve yeni bir aralık kimliğiyle alt aralık başlatır:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Ağ geçidi ve sunucu aralıkları kardeştir; çünkü ağ geçidi
gövdeyi değiştirmeden iletir ve bu nedenle `_meta.traceparent` hâlâ ana bilgisayar aralığını gösterir. Ağ geçidini sunucunun üst aralığı yapmak için
az önce doğruladığı gövdeyi yeniden yazması
gerekirdi.

Sağlayıcı geçişinde sunucu, izi standart HTTP üstbilgilerinde gönderir. Sunucu
yalnızca `tracestate` ayrıştırıldığında `traceparent` iletir ve yalnızca izin verilenler listesindeki
anahtarlarını tutar. Noktalı virgülle ayrılmış üye özelliklerini çıkarır;
çünkü anahtar izin verilenler listesi bu özelliklere izin vermez. Böylece
`user.email` hem ayrı bir üye olarak hem de `tenant`üzerinde bir özellik olarak kaldırılır. Hatalı biçimlendirilmiş bir
`traceparent` çağrının başarısız olmasına yol açmaz. Sunucu yeni bir iz başlatır ve
`tracestate`W3C Trace Context'in gerektirdiği şekilde kaldırır.

## Kaybolan yanıtı ikinci bir yan etki oluşturmadan yeniden deneme

2026-07-28 tarihinde bozuk bir yanıt akışı, sürmekte olan isteğin yanıtını kaybettirir. Ortada
bir `Last-Event-ID` yeniden oynatma yoktur. İstemci isteği yeni bir
istek kimliğiyle yeniden göndermelidir; bu nedenle uygulamanız yeniden denemeyi güvenli hâle getirmelidir.

Test ağ geçidi bir `book_slot` çağrısını iletir, rezervasyonun kaydedilmesine izin verir ve
ardından boş bir olay akışı döndürür. İstemci yanıt alamaz ve
`ResponseLost`hatası verir. Ardından aynı bağımsız değişkenleri, aynı
`operation_key`ile birlikte, yeni bir JSON-RPC kimliği altında gönderir. Rezervasyon deposu çağıran
ve işlem anahtarına göre indekslenir; bu nedenle yeniden rezervasyon yapmak yerine ilk rezervasyonu `replayed: true`
döndürür. Eşleşen bir test, yeni bir anahtarın iki kez rezervasyon oluşturacağını
gösterir; başka bir test ise farklı bağımsız değişkenlerle aynı anahtarın yeniden kullanılmasının başarısız olduğunu gösterir.

> [!TIP]
> İşlem anahtarını her kullanıcı amacı için ilk
> denemeden önce bir kez oluşturun ve bu amaçla yapılan her yeniden denemede yeniden kullanın.

## Normatif gereksinimler ve laboratuvar uygulaması

| Kural | Düzey | Kaynak | Laboratuvar kanıtı |
| --- | --- | --- | --- |
| Her istekte `Mcp-Method` gönderin ve `Mcp-Name` üzerinde `tools/call`, `resources/read`gönderin ve `prompts/get` | ZORUNLU | [Standart istek üstbilgileri](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Yönlendirme testleri |
| Eksik veya uyuşmayan bir yönlendirme üstbilgisini 400 ve `-32020` | ZORUNLU | [Sunucu doğrulaması](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Yönlendirme testleri |
| Yansıtılmış üstbilgilere güvenen bir ara katman, eksik veya eski sürümü reddeder | ÖNERİLİR | [Sunucu doğrulaması](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Sürüm testleri |
| Sunucular parametrelere açıklama ekleyebilir; istemciler bu açıklamaları yansıtır ve geçersiz açıklamalara sahip araçları bırakır | İZİN VERİLİR / ZORUNLU | [Araç parametrelerinden gelen özel üstbilgiler](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` testleri |
| Hassas parametrelere açıklama eklemeyin | ÖNERİLMEZ | [Araçlar: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` açıklama eklenmiş tek değerdir |
| Üstbilgi değerlerini gövdeye göre doğrulayın; tanınmayan `Mcp-Param-*` üstbilgileri iletin | ZORUNLU | [Özel üstbilgiler için sunucu davranışı](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` testler |
| Üstbilgiyi doğrulayın `Origin` ve geçersiz olanı 403 ile reddedin | ZORUNLU | [Güvenlik ve uç nokta](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Origin testi |
| Belirteç hedef kitlesini doğrulayın; geçersiz veya süresi dolmuş belirteç için 401 döndürün | ZORUNLU | [Belirteç işleme](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Kimlik doğrulama testleri |
| İstemcinin belirtecini bir üst akış API'sine aktarmayın | YAPILMAMALI | [Güvenlik konuları](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Sağlayıcı kimlik bilgisi testi |
| 403 ile birlikte `insufficient_scope`, `scope`ve `resource_metadata`gerekli tüm kapsamları tek bir meydan okumada listeleyerek döndürün | ÖNERİLİR | [Çalışma zamanında yetersiz kapsam hataları](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Kapsam testleri |
| Kapsam hiyerarşilerini hesaba katın | ZORUNLU | [Ek yetkilendirme akışı](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` testi |
| Kapsamların birleşimini isteyin, en fazla birkaç kez yeniden deneyin ve denemeleri izleyin | ÖNERİLİR | [Ek yetkilendirme akışı](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Ek yetkilendirme testleri |
| Mevcut bir değeri doğrulayın `iss` kodu kullanmadan önce | ZORUNLU | [Yetkilendirme yanıtı doğrulaması](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | RFC 9207 testleri |
| Mevcut olduğunda, `traceparent`, `tracestate`ve `baggage` W3C biçimlerine uyun | ZORUNLU | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | İz testleri |
| Bozuk bir akıştan gelen isteği yeni bir istek kimliğiyle yeniden gönderin | ZORUNLU | [Değişiklik günlüğü maddesi 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Kaybolan yanıt testleri |
| Bilinmeyen araçları reddedin, iletilen üstbilgileri izin verilenler listesiyle kısıtlayın, baggage'i filtreleyin ve işlem anahtarı kullanın | Uygulama | Bu laboratuvar | Tüm test grupları |

## Denetimleri Azure API Management ile eşleyin (isteğe bağlı)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) aynı denetimleri bir Azure API
Management ilkesi olarak taslak hâlinde sunar; şu yönergeleri izler:
[APIM sınırını yapılandırma](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
Kimlik doğrulama için `validate-jwt` kullanır, gövdeyi
`preserveContent: true`ile ayrıştırır, `Mcp-Method`, `Mcp-Name`ve
`Mcp-Param-Region` değerlerini gövdeyle karşılaştırır, doğrulanmış belirteçteki kapsamları denetler ve
isteği şu kullanarak iletir: `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` denenmemiş, seçmeli bir uygulamadır. Dağıtılmamış veya çalıştırılmamıştır. Ona güvenmeden önce
> üretim dışı bir API Management örneğinde test edin. Python ve TypeScript testleri
> başvuru niteliğindeki davranışı tanımlar.

## Fark edeceğiniz SDK farklılıkları

- **Geçersiz açıklamalar:** Python, `InvalidSignature` kaydederken
  hatası verir. TypeScript 2.4.0 bir uyarı günlüğe kaydeder ama yine de aracı kaydeder; bu nedenle
  TypeScript testi ağ geçidinin kendi açıklama tarayıcısını denetler.
- **Yönlendirme denetimleri:** Python'un `classify_inbound_request()` denetimleri `Mcp-Name`.
  TypeScript SDK'si varlık ve ad denetimlerini kendi içinde tuttuğundan,
  `src/gateway.ts` bunları kendisi gerçekleştirir.
- **Eksik belirteç meydan okuması:** Belirteç eksik olduğunda her iki laboratuvar ağ geçidi de RFC 6750 bölüm 3.1'in önerdiği gibi hata kodu göndermez. TypeScript SDK'sinin kendi
  uygulaması
  da `requireBearerAuth` ekler `invalid_token`.
- **Topoloji:** Python, ağ geçidini, sunucuyu ve sağlayıcıyı üç
  döngüsel bağlantı dinleyicisi olarak çalıştırır. TypeScript yalnızca ağ geçidini döngüsel bağlantıda çalıştırır ve
  sunucu ile sağlayıcıyı süreç içinde çağırır.

## Davranışı doğrulama

Python'da 44 test vardır: `test_gateway.py`; TypeScript'te ise 27 test vardır:
`test/gateway.test.ts`. Çevrimdışıdırlar ve geçici döngüsel bağlantı noktaları kullanırlar.

| Ölçüt | Python testi | TypeScript testi |
| --- | --- | --- |
| Geçerli bir istek, `Mcp-Name` olmadan başarılı olur | `test_tools_list_without_mcp_name_passes` | "Mcp-Name olmadan tools/list başarılı olur" |
| `Mcp-Name` şurada URI'dir: `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Taşınmadı |
| Eksik veya uyuşmayan `Mcp-Method` 400 hatasıyla reddedilir ve `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | "eksik Mcp-Method 400 ve -32020 ile reddedilir", "gövdeyle uyuşmayan Mcp-Method reddedilir" |
| Eksik veya uyuşmayan `Mcp-Name` reddedilir ve iletilmez | `test_missing_mcp_name_on_tools_call_rejected` | "gövdeyle uyuşmayan Mcp-Name reddedilir ve iletilmez", "Mcp-Name olmadan tools/çağrısı reddedilir ve iletilmez" |
| Protokol sürümü denetlenir | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | "eksik protokol sürümü -32020, daha eski sürüm ise -32022 döndürür" |
| Yinelenen üstbilgiler, `Origin`ve GET reddedilir | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | "yinelenen yönlendirme üstbilgisi reddedilir" |
| Geçerli bir `Mcp-Param-Region` açıklaması yansıtılır ve doğrulanır | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | "listelenen şemada x-mcp-header bulunur ve SDK istemcisi bunu yansıtır" |
| Geçersiz bir açıklama reddedilir | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | "geçerli ve geçersiz x-mcp-header açıklamaları" |
| Bir üstbilgi ile/gövde arasındaki uyuşmazlık veya eksik `Mcp-Param` üstbilgi reddedilir | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | "gövdeyle uyuşmayan bir Region üstbilgisi reddedilir ve iletilmez", "eksik bir Region üstbilgisi reddedilir" |
| Tanınmayan bir `Mcp-Param` üstbilgi iletilir ve hiçbir yetki vermez | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Taşınmadı |
| Kimlik doğrulama: eksik belirteç, veren, hedef kitle, süre sonu, imza | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | "eksik belirteç, kaynak meta verileriyle ve hata kodu olmadan 401 alır", "yanlış verenden gelen belirteç, tüm kapsamlar mevcut olsa bile 401 alır", "başka bir kaynak için olan belirteç 401 alır", "süresi dolmuş belirteç 401 alır" |
| Yetkilendirme: kapsamlar, verenden ayrı tutulur | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | "eksik kapsam 403 alır insufficient_scope ve istenecek kapsamı belirtir" |
| Yansıtılmış üstbilgiler ve `clientInfo` yetkilendirme sağlamaz | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | "yansıtılmış üstbilgiler yetkilendirme sağlamaz: üstbilgiler izin verilen bir aracı adlandırırken gövde başka bir araç adlandırır", "kimlik clientInfo'dan veya üstbilgiden değil, belirteçten alınır" |
| Sunucu kapsamları yeniden denetler | `test_server_rechecks_scope_when_gateway_bypassed` | "ağ geçidi atlandığında sunucu kapsamları yeniden denetler" |
| Ek yetkilendirme: meydan okuma, onay, birleşim, tek yeniden deneme | `test_step_up_challenge_consent_union_and_single_retry` | "meydan okuma, onay, kapsamların birleşimi ve tek bir yeniden deneme" |
| Ek yetkilendirmeyi reddetmek mevcut erişimi korur ve döngüye girmez | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | "reddetme mevcut erişimi korur ve döngüye girmez" |
| Ek yetkilendirme yeniden denemeleri sınırlandırılır | `test_step_up_bounded_when_issuer_grants_subset` | "veren kapsamların yalnızca bir alt kümesini verdiğinde yeniden denemeler sınırlandırılır" |
| RFC 9207 `iss` kod değişiminden önce denetlenir | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | "RFC 9207: yanlış veya eksik iss, belirteç değişiminden önce işlemi durdurur" |
| Sağlayıcıya kadar aynı iz kimliği ve doğru üst-alt bağlantıları | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | "aynı iz kimliği, yeni aralık kimlikleri, tracestate korunur, hassas baggage kaldırılır" |
| `tracestate` korunur, hassas baggage kaldırılır, kullanıcı belirteci iletilmez | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | "aynı iz kimliği, yeni aralık kimlikleri, tracestate korunur, hassas baggage kaldırılır" |
| Bozuk biçimlendirilmiş bir `traceparent` yeni bir iz başlatır | `test_malformed_traceparent_starts_new_trace_not_rejected` | "bozuk biçimlendirilmiş traceparent çağrıyı başarısız kılmak yerine yeni bir iz başlatır" |
| Kaybolan yanıt: yeni kimlik, aynı anahtar, tek yan etki, `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | "yeni istek kimliği, aynı işlem anahtarı, tek rezervasyon" |
| Yeniden deneme kalmadığında kayıp bir yanıt şu hatayı verir `ResponseLost` | `test_fresh_key_retry_would_double_book` | "Yeniden denemeler tükendiğinde kayıp bir yanıt ResponseLost olarak ortaya çıkar" |
| Yeni bir anahtarla iki kez rezervasyon yapılır ve yeni bağımsız değişkenlerle yeniden kullanılan bir anahtar başarısız olur | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Taşınmadı |
| Belgelenen demo çıktısıyla eşleşir | `test_documented_demo_output` | Uygulanamaz |

## Bu laboratuvarın kapsamadıkları

- Gerçek bir kimlik sağlayıcısı, tarayıcı yönlendirmeleri, PKCE, yetkilendirme sunucusu
  keşfi, istemci kaydı ve yenileme belirteçleri.
- OpenTelemetry SDK'sı ve dışa aktarıcısı. Laboratuvar, testlerin bunları
  doğrulayabilmesi için aralıkları bellekte kaydeder.
- Ağ geçidinde yanıt önbelleğe alma. Her sonucun `cacheScope` başlığını, ortak bir
  ara katman önbelleğe almadan önce kontrol edin.
- Tasks uzantısı, hız sınırlama ve üretim ortamı anahtar yönetimi.

## Kaynakların kökeni

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, ve
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (geçersiz `x-mcp-header` kayıt sırasında reddeder) ve
  `src/mcp/client/auth/utils.py` (`union_scopes` ve
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) ve
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- Laboratuvarın örüntüleri `02-Security/samples/cimd-dcr-auth` bu
  depodakileri değiştirmeden izler.
- [Streamable HTTP aktarımı](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Yetkilendirme](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  ve [2026-07-28 değişiklik günlüğü](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), ve
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Şuraya dön: [İleri Konular dersleri](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->