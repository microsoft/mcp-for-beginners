# Yetenek matrisi: her dilin kanıtladıkları

Bu ders şu hedefi ele alır: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bu sayfa, hangi MCP `2026-07-28` davranışlarının bu derste her
dilde nasıl kanıtlandığını gösterir. Her hücre şunlardan biridir:

- **Test edildi**: örnek CI'daki bir test davranışı çalıştırır ve
  doğru nedenle başarısız olur. Hücre testin adını verir.
- **Beklenen: desteklenmiyor**: sabitlenmiş SDK bu özelliği sunmuyor. Bu, bir
  başarısızlık değil, bilinen bir sınırlamadır.
- **Geliştirilmedi**: dersin bu eşleşme için örneği yok. Hücre
  nedenini belirtir.
- **DOĞRULANMADI**: bir örnek veya kod parçacığı var, ancak bu depodaki hiçbir test
  davranışı çalıştırmıyor. Hücre nedenini belirtir.

Go yalnızca referans sütunudur. Dersin Go öğrenim yolu yoktur; bu nedenle hiçbir Go hücresi
değerlendirilmez. Şuraya bakın: [Go ve Ruby referans notları](cards/reference-go-ruby.md).

Son kontrol: [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, Node adaptörlü TypeScript 2.4.0 2.1.2, C# 2.4.1, Java
2.2.0 ve Rust `rmcp` 3.12.1. Tüm "Test edildi" hücreleri,
2026-12-04 ve 2026-12-05 tarihlerindeki yerel örnek CI çalıştırmasında başarılı oldu.

> [!IMPORTANT]
> Bu matris her hücre için garanti vermez. Java 2.2.0'ın modern API'sinde Tasks
> desteği yoktur; barındırılan iki Foundry uç noktası kablo revizyonunu doğrulamaz ve
> dersin Go modülü yoktur. Bu sayfayı yalnızca etiketlenmiş kararlı bir
> MCP revizyonuna göre yeniden temellendirin.

## Temel protokol

| Davranış | Python | TypeScript | C# | Java | Rust | Go (referansı) |
| --- | --- | --- | --- | --- | --- | --- |
| Paylaşılan dokuz adımlı kablo dökümü: keşif, `_meta`, `-32022`, `tools/list` ilk modern istek olarak; kimlik isteğe bağlı | Test edildi: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) ile `solution/python` | Test edildi: `npm test` şuna karşı çalışır `test_transcript.py` ile `solution/typescript` | Test edildi: `test_transcript.py` ile `solution/dotnet` | Test edildi: `test_transcript.py` ile `solution/java` | Test edildi: `test_transcript.py` ile `solution/rust` | Yalnızca referans |
| Çoğaltmalar arasında çağırana bağlı durum bilgisi içermeyen tutamaçlar (M1) | Test edildi: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | Test edildi: aynı betik şunun üzerinden `npm test` | Test edildi: aynı betik şuna karşı `solution/dotnet` | Test edildi: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | Test edildi: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | Yalnızca referans |
| stdio üzerinde istek başına sürüm denetimi (M2) | Test edildi: `17 test_protocol.py` | Etiketli geçici çözümle test edildi: SDK 2.4.0 `serveStdio` yalnızca ilk isteği denetler. Şuraya bakın: [TypeScript kartı](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | Test edildi: `17 test_protocol.py` | Test edildi: `17 test_protocol.py` | Test edildi: `17 test_protocol.py` | Yalnızca referans |
| SDK istemcisi revizyonu sabitler (`ProtocolVersion`, boş değer alabilen yapılandırılmış çıktı, açıklamalı içerik) | Test edildi: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | Test edildi: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | Test edildi: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | DOĞRULANMADI: Java kartı modern istemciyi gösteriyor, ancak yalnızca sunucu ve URL istemcisinin testleri var | Test edildi: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | Yalnızca referans |
| Eski eşe geri dönüş, sessiz düşürme koruması, desteklenmiyor ile başarısız arasındaki ayrım (3.20 dersi) | Test edildi: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), tarihli uzak kanıt denetimleri dahil 25 test | Test edildi: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` izin hatası içeren durumlar; bu hata hiçbir zaman geri dönüşe neden olmaz ve hatalı `structuredContent` | Test edildi: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 denetim; SDK, stdio `-32010` yoklama hatasında geri dönüş yapar; bu nedenle laboratuvar sarmalayıcısı bunu reddeder | Test edildi: [`solution/java`](solution/java/README.md), SDK 2.2.0'ın modern API'sinde 19 JUnit testi; otomatik geri dönüş yoktur, bu nedenle düşürme açıkça etkinleştirilmelidir ve katı istemci yüksek sesle hata verir | Test edildi: [`solution/rust`](solution/rust/README.md), 13 `cargo test` durumlar; `Discover` reddeder `-32010`, `Auto` geri döner | Yalnızca referans |
| Yukarı akış uyumluluğu, `0.2.0-alpha.12` şurada `c37eec8` | her iki rol için 32 zorunlu SDK istemci senaryosu ve negatif denetim [`conformance.yml`](../../../../.github/workflows/conformance.yml). Referans fikstürü 37'yi geçer/temel çizgi olmaksızın zorunlu sunucu senaryosu. Bu, 29 denetimi etiketli olarak koruyan kurallı sepet sunucusunu onaylamaz `not implemented in lesson scope`. [Bir istemci test düzeneği benzetimi açıkça eski sürümdür](../../.github/conformance/README.md#sdk-client-and-negative-client) | Geliştirilmedi: tasarım gereği tek bir kurallı dil | Geliştirilmedi: tasarım gereği tek bir kurallı dil | Geliştirilmedi: tasarım gereği tek bir kurallı dil | Geliştirilmedi: tasarım gereği tek bir kurallı dil | Yalnızca referans |

## Etkileşim örüntüleri

| Davranış | Python | TypeScript | C# | Java | Rust | Go (referansı) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, yeni istek kimliği, opak ve bağlı durum (M7) | Test edildi: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | Test edildi: `npm test` şuna karşı çalışır `18 test_protocol.py` | Test edildi: `18 test_protocol.py` ile `solution/dotnet` | Geliştirilmedi: Java 3.18 örneği yalnızca URL modundaki bir istemcidir | Geliştirilmedi: Rust 3.18 örneği yok; [Rust kartı](cards/rust.md) MRTR'yi dikkate alan yanıt türlerini adlandırır | Yalnızca referans |
| Bilinmiyor `resultType` reddedilir; yoksa yalnızca önceki eşler için tamamlanmış demektir (M8) | Test edildi: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Geliştirilmedi | Geliştirilmedi | Test edildi: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) birini yeniden yazar `resultType` | Geliştirilmedi | Yalnızca referans |
| URL modunda elicitation: tam hedef, onay, önceden getirme yok, sonuç için yeniden deneme (m11) | Test edildi: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Geliştirilmedi | Geliştirilmedi | Test edildi (istemci eşliği): `UrlClientTest` ve `parity_check.py` | Geliştirilmedi | Yalnızca referans |
| `subscriptions/listen`: onay, filtre, yeniden dinleme, yeniden oynatma yok; çağrı akışında ilerleme (M4, M9) | Test edildi: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Geliştirilmedi: kısa açıklama TS veya Python istiyor | Geliştirilmedi | Geliştirilmedi | Geliştirilmedi | Yalnızca referans |
| Yetkilendirme bağlamları arasında özel önbellek; `listChanged` bir kez geçersiz kılar (m5) | Test edildi: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | Test edildi: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Geliştirilmedi | Geliştirilmedi | Geliştirilmedi | Yalnızca referans |

## Uzantılar

| Davranış | Python | TypeScript | C# | Java | Rust | Go (referansı) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (Kararlı) metin geri dönüşüyle | Geliştirilmedi | Test edildi: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | Geliştirilmedi | Geliştirilmedi | Geliştirilmedi | Yalnızca referans |
| Tasks (Beta): isteğe bağlı etkinleştirme, yoklama, `tasks/update`, iptal, çağırana bağlama, yeniden başlatma (M6) | Test edildi: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | Geliştirilmedi | Test edildi: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) ile `ModelContextProtocol.Extensions.Tasks` | Beklenen: desteklenmiyor: Java SDK 2.2.0'ın modern API'sinde Tasks yok | Geliştirilmedi | Yalnızca referans |
| Uzantıyla ve uzantı olmadan uzantı müzakeresi (m1) | Test edildi: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | Geliştirilmedi | Test edildi: `SelfTest.cs` | Beklenen: desteklenmiyor: Java uzantısını kullanan bir test yok | Geliştirilmedi | Yalnızca referans |
| Events (Beta) seçmeli | Test edildi: `test_events.py` | Geliştirilmedi | Geliştirilmedi | Geliştirilmedi | Geliştirilmedi | Yalnızca referans |
| Kurumsal Yönetimli Yetkilendirme ve istemci kimlik bilgileri (Kararlı) | Test edildi: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Test edildi: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), yalnızca temel sözleşme | Geliştirilmedi | Geliştirilmedi | Geliştirilmedi | Yalnızca referans |

## Aktarım, ağ geçidi ve yetkilendirme

| Davranış | Python | TypeScript | C# | Java | Rust | Go (referansı) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` gövdeyle eşleşir; `400` ile `-32020` (m4) | Test edildi: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | Test edildi: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Geliştirilmedi | Geliştirilmedi | Geliştirilmedi | Yalnızca referans |
| Yansıtılan başlıklar hiçbir zaman yetkilendirme sağlamaz; kapsam reddi ve ek doğrulama | Test edildi: `test_gateway.py` | Test edildi: `gateway.test.ts` | Geliştirilmedi | Geliştirilmedi | Geliştirilmedi | Yalnızca referans |
| Atlamalar boyunca W3C izleme bağlamı (m2) | Test edildi: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Test edildi: `gateway.test.ts` | Geliştirilmedi | Geliştirilmedi | Geliştirilmedi | Yalnızca referans |
| RFC 9207 `iss` belirteç isteğinden önce denetim (m7) | Test edildi: `test_gateway.py` ek doğrulama testleri; `test_enterprise_auth.py` | Test edildi: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | Geliştirilmedi | Geliştirilmedi | Geliştirilmedi | Yalnızca referans |
| Önce CIMD, uyumluluk geri dönüşü olarak DCR (D4, m8) | Test edildi: `test_enterprise_auth.py` kayıt testleri | Test edildi: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | Geliştirilmedi | Geliştirilmedi | Geliştirilmedi | Yalnızca referans |

## Uzak gözlemler

Şu tarihte **2026-12-05 01:47 UTC'de**, Python `mcp==2.3.0` herkese açık Microsoft uç noktasını gözlemledi:
Learn. Şu [tarihli yakalamalar ve yeniden üretim](remote-observations/README.md)
başarısız bir modern yoklamayı açıkça seçilmiş eski bir bağlantıdan ayırır.

| Uzak davranış | Kanıt ve durum |
| --- | --- |
| Temmuz `server/discover` | Desteklenmediği gözlemlendi: HTTP 200 yanıtı şunu içeriyordu: `-32601`. Katı istemci düşürmeyi reddetti; Temmuz desteği doğrulanmadı. |
| Eski başlatma ve katalog listeleme | Gözlemlendi: ayrı bir bağlantı şunu müzakere etti: **2025-06-18** ve herkese açık üç aracı listeledi. Hiçbir araç çağrılmadı. |
| Yetkilendirme, abonelikler, uzantılar ve araç yürütme | DOĞRULANMADI: yalnızca meta veriler; duyurulan yetenekler denenmedi. |
| Foundry Toolbox barındırılan uç noktaları | DOĞRULANMADI: proje uç noktası veya kimlik bilgileri kullanılmadı. [3.16](../16-foundry-toolbox/README.md) ve [5.x Foundry toolbox](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) uyarılarını korur; istemcileri CI'da yerel fikstürler kullanır. |
| Inspector, VS Code ve diğer etkileşimli ana bilgisayarlar | Bu gözlemle DOĞRULANMADI: bu, söz konusu ana bilgisayarlar yerine Python SDK istemcisini kullanır. |

Yerel `RemoteObservationTests` bu yakalamaları uzak sunucularla iletişim kurmadan denetler
Microsoft Learn dâhil, Temmuz'u kanıtlamayan olumsuz bir iddia
desteği. Barındırılan bir uç nokta, SDK'sından veya bu anlık görüntülerden bağımsız olarak değişebilir; bir gözlemi protokol garantisine dönüştürmeyin.
Microsoft Learn dâhil, Temmuz'u kanıtlamayan olumsuz bir iddia

## Bu sayfa nasıl güncellenir?

1. Bir hücreyi yalnızca örnek CI'ın çalıştırdığı bir testle veya belirtilmiş bir
   DOĞRULANMAMIŞ gerekçeyle ekleyin ya da değiştirin.
2. Tarihi ve kontrol ettiğiniz SDK sürümlerini kaydedin.
3. Bir SDK, daha önce **desteklenmesi beklenmeyen**, bir özellik eklerse hücreyi
   yalnızca bir test başarılı olduktan sonra değiştirin.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->