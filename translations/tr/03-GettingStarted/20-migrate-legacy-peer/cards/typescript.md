# TypeScript geçiş kartı

> Bu dersin hedefi [MCP 2026-07-28 belirtimi](https://modelcontextprotocol.io/specification/2026-07-28).

TypeScript MCP sunucusunu ve istemcisini v1
`@modelcontextprotocol/sdk` paketinden ((2025-11-25 ve öncesi)) v2.4.0'ın
modüler paketlerine (2026-07-28). Buradaki her API adı, SDK kaynak kodunun
[v2.4.0 etiketi](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
ile karşılaştırılarak doğrulandı.

> [!IMPORTANT]
> 5. adım Node.js 26.14.0 ve Python 3.13.14 ile çalıştırıldı (2026-12-04).
> Diğer kod parçacıkları ayrı ayrı çalıştırılmadı. Bunların API adları ve alıntılanan davranışları
> her bölümde bağlantı verilen etiketli kaynak koddan ve belgelerden alınmıştır.

Resmî iki kılavuz şunlardır:

- [v1.x'ten v2'ye yükseltme](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  paket değişikliği.
- [2026-07-28 revizyonunu destekleme](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  protokol değişikliği. Aşağıdaki satır numaraları, aksi belirtilmedikçe bu dosyayı belirtir.

## 1. Adım: v1 monolitinden ayrılın

v1, her şeyi tek bir `@modelcontextprotocol/sdk`içinde sunuyordu. v2 bunu parçalara ayırıyor:

| Paket | Sürüm | İçe aktardığınız içerik |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio, `./stdio` alt yolundadır: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio, `./stdio` alt yolundadır: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` sabitleri. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Node bağdaştırıcısının kendi sürüm dizisi vardır. |

Kod modülünü paket kökünde çalıştırın; `./src`üzerinde çalıştırmayın, çünkü ayrıca
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26'yı):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

yeniden yazar. Kod modülü çoğu yeniden adlandırmayı halleder. Fark edeceğiniz değişiklikler:

- **Stdio içe aktarımları bir alt yola taşınıyor**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` şuna dönüşür
  `@modelcontextprotocol/client/stdio`.
- **Değişken sayıda argüman alan `server.tool()` kaldırıldı**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). Şunu kullanın: `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` artık `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). Yerel hatalar `SdkError`olarak, HTTP hataları ise
  `SdkHttpError` türlü bir `.status`.

## 2. Adım: Yalnızca yükseltme yapmak hâlâ 2025-11-25'i konuşur

Paketleri taşımak kablo üzerindeki iletişimi değiştirmez. Yükseltme kılavuzunun 7. adımı bunu şöyle açıklar
(`SKILL.md` L38-44): hâlâ
`server.connect(new StdioServerTransport())` çağıran bir sunucu yalnızca 2025 dönemi istemcilerine hizmet verir ve
“2026-07-28'e sabitlenmiş bir istemci buna bağlanamaz”. İstemci tarafında ise,
“Varsayılan olarak `Client.connect()` aynı 2025 dönemi `initialize` el sıkışmasını
v1.x ile bayt bayt aynı şekilde gerçekleştirir” (L43-44).

Dolayısıyla elle oluşturulmuş varsayılan bir istemci hâlâ eski tip bir istemcidir:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## 3. Adım: İstemcide etkinleştirin

Şunu ekleyin: `versionNegotiation` istemci seçeneklerine (L47-58;
`packages/client/src/client/client.ts` L234):

```typescript
const client = new Client(
    { name: 'migration-lab', version: '1.0.0' },
    { versionNegotiation: { mode: 'auto', probe: { timeoutMs: 5000 } } }
);
await client.connect(transport);
client.getProtocolEra(); // 'modern' | 'legacy'
client.getNegotiatedProtocolVersion(); // '2026-07-28' against a modern server
```

`VersionNegotiationMode` şurada `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
ve `getNegotiatedProtocolVersion()` şurada bulunur: `client.ts` L1397 ve L1386.

| `mode` | Yalnızca 2025'i destekleyen bir eşe karşı gerçekleşenler |
| --- | --- |
| yoksa veya `'legacy'` (varsayılan) | Yoklama yapılmaz. `initialize`, v1'de olduğu gibi. |
| `'auto'` | Yoklama yapar `server/discover`, ardından şuna geri döner: `initialize`. `getProtocolEra()` şunu döndürür: `'legacy'`. |
| `{ pin: '2026-07-28' }` | Geri dönüş yok. `connect()` şu hatayla reddeder: `SdkError(EraNegotiationFailed)` (L57-58; “sabitleme kipinde geri dönüş yok” ifadesi `versionNegotiation.ts` L528-530'da). |

Sabitleme satırı, SDK'ya yerleşik olan bu laboratuvarın “sessiz düşüş başarısız olur” kuralıdır.

### Neyi `'auto'` dönem göstergesi olarak kabul eder

Kılavuzun yoklama politikası (L68-89) belirtimdeki
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
ve
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
geriye dönük uyumluluk kurallarıyla örtüşür ve kimlik doğrulama konusunda Python SDK 2.3.0'dan daha katıdır:

- **Kimlik doğrulama hiçbir zaman dönem seçmez.** “Bir HTTP `401` veya `403` yoklamanın reddedilmesi
  hiçbir zaman dönem göstergesi değildir.” `connect()` şu hatayla reddeder: `SdkHttpError` kodu
  `ClientHttpAuthentication` veya `ClientHttpForbidden`ile ve geri dönüş yapmaz
  (L75-82). Kaynak kodda yoklama bunu `'auth-required'`
  (`versionNegotiation.ts` L410).
- **olarak sınıflandırır. 5xx hatası da dönem göstergesi değildir.** Şu hatayla reddeder:
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **Zaman aşımları aktarıma bağlıdır.** Stdio'da `timeoutMs`
  içinde yanıt gelmezse eski iletişim biçimi kabul edilir ve istemci geri dönüş yapar. HTTP'de ise şu hatayla reddeder:
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` şurada bulunur:
  `versionNegotiation.ts` L53.
- **Stdio yoklaması kardeş bir süreçte çalışır.** üzerinde `StdioClientTransport`, SDK kısa ömürlü ikinci bir süreçten yoklama yapar. Oturumunuzun kendi süreci
  hiçbir zaman görmez
  L91-98 `server/discover` (. Kılavuzun gerekçesi: rmcp sunucuları)önce gelen herhangi bir istek üzerine çıkar
  . Bu nedenle TypeScript'teki kablo `initialize`kaydı, geri dönüşün yoklamasını bu laboratuvarın Python izlemesindeki gibi göstermez.
  Kardeş süreci kaydedin veya
  kontrol edin. Kılavuz ayrıca kimlerin varsayılan olarak `getProtocolEra()`.

kullanmaması gerektiğini de belirtir: çağrı başına yeni süreç başlatan CLI'lar `'auto'`ve hata ayıklama araçları; çünkü yoklama kaydedilen dökümleri değiştirir
L118-123 (4. Adım: Sunucuda her iki döneme de hizmet verin).

## ile oluşturulmuş bir sunucu

değişmez. Değişen, giriş noktasıdır. `McpServer` Stdio

**Şunu.** ile değiştirin: `await server.connect(new StdioServerTransport())` şuradan
`serveStdio(() => buildServer())` L197-213 `@modelcontextprotocol/server/stdio`
(. 2025 dönemi bağlantılarını reddetmek için)iletin. Bu `{ legacy: 'reject' }` seçeneği
olarak tanımlanmıştır: `legacy?: 'serve' | 'reject'` L98'de,
`packages/server/src/server/serveStdio.ts` ise L375'te bulunur. `serveStdio` HTTP

```typescript
// Before: v1 stdio entry point
import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
await server.connect(new StdioServerTransport());

// After: one factory, both eras (or legacy: 'reject' for 2026-07-28 only)
import { McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
await serveStdio(() => buildServer());
```

**Şunu kullanın:.** şuradan `createMcpHandler(factory)` L138-155; `@modelcontextprotocol/server`
(L682 `createMcpHandler.ts` . Varsayılan ayarı)oturumsuz 2025 dönemi isteklerine hizmet verir ve `legacy: 'stateless'`
bunları reddeder `'reject'` L168
(`createMcpHandler.ts` . Node'da bunu bir kez)ile sarın `toNodeHandler(handler)`
şuradan `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). Oturum kullanan bir v1 HTTP sunucunuz varsa, 2025 trafiğini onunla yönlendirmek için önüne bir
`isLegacyRequest(request)` yerleştirin `{ legacy: 'reject' }` işleyicisi
(L157-174).

SDK'nın kendi
[çift dönemli örneği](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
her ikisini de gösterir: `serveStdio(buildServer)` (`server.ts` L47) ve
`createMcpHandler(buildServer)` (`server.ts` L50), şu şekilde bağlanan bir istemciyle
bir kez `mode: 'legacy'` ve bir kez `mode: 'auto'` (`client.ts` L24-43).

## 5. Adım: Paylaşılan dökümü çalıştırın

TypeScript çözümü olan [durumsuz temel ders](../../17-stateless-core/solution/typescript/README.md)
zaten `serveStdio(..., { legacy: 'reject' })` ve
`createMcpHandler(..., { legacy: 'reject' })` kullanıyor; paketler 2.4.0 sürümüne, Node bağdaştırıcısı ise 2.1.2 sürümüne sabitlenmiş. Node.js 26.14.0 ve Python 3.13.17 kullanın. Şuradan
Beklenen
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

ve `Ran 1 test` bu dökümü, dersin kendi `OK`. `npm test` adımından sonra çalıştırır
; örnek CI çalıştırmaları `test_protocol.py`. Test `npm test`paylaşılan
kablo dökümünü yeniden oynatır
[, diğer tüm dillerin de yeniden oynattığı dökümün aynısını](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).
Bilinen sorun: SDK 2.4.0 stdio, sürümü yalnızca bağlantı açılırken denetler

### Belirtime göre, sunucu istenen sürümü uygulamıyorsa

MUST
**ile yanıt vermeli ve “sunucu** her isteği bağımsız olarak kabul veya reddetmelidir” `UnsupportedProtocolVersionError`.
Protokol sürümü görüşmesi
([SDK 2.4.0'da](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

yalnızca açılış iletilerini sınıflandırır. İlk modern istek `serveStdio` olmadıktan sonra bağlantı sabitlenir
ve sonraki istekler sürüm denetimi yapılmadan doğrudan sunucuya iletilir. Dökümün `server/discover`adımı bunu ortaya çıkardı:
sonrasında
şu adreste `unsupported-version` olduğuna dair iddiada bulunan bir `tools/list` sonuç döndürdü; oysa
`2026-07-28`döndürmesi gerekirdi `tools/list` . Her isteği denetlediği için HTTP işleyicisi etkilenmez. `1900-01-01` Dersin sunucusu bu sorunu,
aktarımını kullanarak çözer `-32022`'nin

seçeneği üzerinden iletilir. Aktarım `VersionCheckedStdio`
desteklenmeyen bir sürümü belirten her isteğe `serveStdio`ile yanıt verir ve `transport` ile
değerlerini kullanır; diğer her şeyi olduğu gibi iletir. Bir SDK sürümü her stdio isteğini denetlemeye başladığında `-32022` bunu kaldırın.
`supported` BİRİNCİL KAYNAKLA DOĞRULANMADI `requested` daha sonraki bir SDK sürümünün bunu düzeltip düzeltmediği. Bu
kurstan henüz yukarı akışta bir sorun bildirilmedi. **6. Adım: Eski eş alıştırmasını çalıştırın:** TypeScript eski eş çözümü olan
2.4.0 sürümünü, Python çözümündekiyle aynı dondurulmuş Python eşlerine karşı çalıştırır
ve kablo üzerindeki her iletiyi kaydeder. Node.js 26.14.0 ve Python 3.10 veya sonraki bir sürümünü kullanın. Şuradan

## Beklenen

ve [. Testler 3. adımdaki kip tablosunu doğrular:](../solution/typescript/README.md) 2026-07-28 eşine karşı modern kalır, her eski tip yoklama yanıtında
`@modelcontextprotocol/client` sürümüne geri döner ve
öncesinde şu hatayla reddeder:
. Ayrıca aşağıdaki ayrıntılar da gözlemlendi; bunlar 3. adımdaki maddelerde açıklanmıyor:
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

Kardeş yoklama, dönemi kendi izlemenizden gizler `tests 30` ile `pass 30`, oturumun izlemesinde
`'auto'` bulunmaz; bu nedenle `initialize`
her ikisini de kanıtlayamaz. Şunun boş bir alt sınıfı `{ pin: '2026-07-28' }` oturumun kendi sürecinde yoklama yapar; böylece onu
`EraNegotiationFailed` kaydedebilirsiniz. `initialize`403 hatası
olarak dışarı çıkabilir

- **Çıplak bir 403,.** verir
  `StdioClientTransport`; ancak `server/discover`ve OAuth sağlayıcısı olmayan bir 403,
  verir; bu da bir `2026-07-28` değildir
  `StdioClientTransport` . İkisi de göndermez.
  .
- **Kardeş yoklama, dönemi kendi izlemenizden gizler `InsufficientScopeError`.** Çıplak bir 403,
  `SdkHttpError(ClientHttpForbidden)`döndürür
  `error="insufficient_scope"` , ancak
  `InsufficientScopeError`ve OAuth sağlayıcısı olmayan bir 403, `SdkError`döndürür; bu bir
  `initialize`.
- **stdio'da, yoklamaya verilen izin hatası bir dönemin seçilmesine yol açar.** Eğer
  yoklama şu yanıtı alırsa `-32010`, `'auto'` bunu eski sürüm olarak kabul eder ve gönderir `initialize`.
  Pin modunu kullanın ya da geri dönüşü kendiniz, çözümünüzün
  `refusePermissionFallback()` yaptığı gibi reddedin. Bu koruma bu laboratuvarın uygulamasıdır, bir
  belirtim kuralı değildir.
- **Çıktı doğrulaması için `listTools()` önce gerekir..** `callTool()` reddeder:
  aracın `outputSchema`şemasını bozan yapılandırılmış içeriği her iki dönemde de, ancak
  yalnızca daha önce `listTools()` şemayı önbelleğe almışsa.

Şuraya dön: [dersin genel görünümü](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->