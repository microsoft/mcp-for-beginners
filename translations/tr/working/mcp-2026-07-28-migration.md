# MCP 2026&#45;07&#45;28 geçiş envanteri

Bu dersin hedefi [MCP spesifikasyonu 2026&#45;07&#45;28](https://modelcontextprotocol.io/specification/2026-07-28).

**Envanter tarihi:** 2026-12-04.
**Temel sürüm:** `752147d06c4577ba597d187625e29159ffa7b783`.
**Durum:** 1&#46; katman geçişi, 2&#46; katman kaldırma ve 3&#46; katman örnek sonuçları içeren envanter;
depo genelinde tamamlanma belgesi değildir&#46;
1&#46; Katman (geçiş) sonuçları
[1&#46; katman sonuçları](#layer-1-outcomes-migration-pr)&#46; Gerçek silme işlemleri
şu [kaldırma defterinde](#removal-ledger) ve
[2&#46; katman sonuçları](#layer-2-outcomes-removal-pr)&#46; Yeni çalıştırılabilir örnekler ve
kalan boşluklar [3&#46; katman sonuçlarında](#layer-3-outcomes-feature-pr).

## Kapsam ve yöntem

Herhangi bir depo dosyası düzenlenmeden önce izlenen 13&#46;887 yolun tamamı listelendi&#46;
İstenen sürüm, yaşam döngüsü, Roots, Sampling, Logging, taşıma, Tasks ve ilerleme
örüntüleri için izlenen tüm çeviriler de dahil olmak üzere metin dosyaları tarandı&#46;
Bağımlılık bildirimleri, anahtar sözcük eşleşmelerinden bağımsız olarak envantere alındı&#46;
Envanterde 77 bildirim, 160 İngilizce ders/örnek README&#39;si veya modül
Markdown girdisi, eski veya yeni protokol terimleriyle eşleşen 156 İngilizce dosya ve
55 dil dizininde eşleşen 2&#46;896 çevrilmiş dosya bulundu&#46;
Bunlar dosya sayılarıdır; bozuk örnek sayıları değildir&#46;

Aramalara şunlar da dahil edildi&#58; `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, oturum depoları,
yapışkan yönlendirme, `roots/list`, `list_roots`, `listRoots`, roots geri çağrıları/değişiklik
bildirimleri, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, kaynak abonelikleri, `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`ve istemciden sunucuya ilerleme&#46;
Uzantı kümesine not defterleri, betikler, bildirimler ve kilit dosyaları da dahildi&#46;

Örneklerin çoğu önceki değişikliklerde zaten taşındı&#46; Bir sözcükle eşleşmek
eski kablosuz davranışın kanıtı değildir&#46; Örneğin olumsuz testler kaldırılmış bir
başlığın bulunmadığını doğrular; Apps dersinde sıradan bir araç olan `ping`vardır; Java ise
şunu `initialize` bir anahtar oluşturucu için kullanır&#46; Bunların hiçbiri protokol keep&#45;alive değildir&#46;

## Yetkili kaynaklar ve istektekilerden farkları

Örnekleri sınıflandırmadan önce okuyun&#58;

- [Son değişiklik günlüğü](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Kullanımdan kaldırılan özellikler kaydı](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Sürüm adayı blog yazısı](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Python SDK kullanımdan kaldırma notları](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [Mevcut geçiş dersi](../01-CoreConcepts/mcp-2026-07-28.md)
- [Son sürüm oluşturma kuralları](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Son MRTR kuralları](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Tasks uzantısı](https://modelcontextprotocol.io/extensions/tasks)

| İstenen özellik grubu | Doğrulanmış durum ve uygulama sonucu |
| --- | --- |
| El sıkışma, protokol oturum başlığı, protokol keep&#45;alive | Modern çekirdekten kaldırıldı; etkin ve önerilen kullanım yerine olumsuz testleri ve kasıtlı uyumluluk belgelerini koruyun&#46; |
| Roots, Sampling, Logging yetenekleri | Kullanımdan kaldırıldı, kaldırılmış değil; kaldırılabileceği en erken tarih 2027&#45;07&#45;28 veya sonrasındaki bir revizyondur&#46; Yeni örneklere eklemeyin&#46; |
| Sampling alternatifi | Normatif kayıt, doğrudan sağlayıcı API&#39;lerini önerir&#46; MRTR, hâlâ kullanımdan kaldırılmış olan Sampling yükünün iletimini değiştirir; Sampling&#39;i etkin ve kullanımdan kaldırılmamış bir özellik hâline getirmez&#46; Mevcut doğrudan sağlayıcı örneklerini tercih edin&#46; |
| Elicitation | MRTR kullanın&#46; Son `inputRequests` değerler `method` ve `params`içerir; RC blogunun artık geçerli olmayan `type`/`schema` biçimini kopyalamayın&#46; |
| Roots alternatifi | Açık araç bağımsız değişkenleri, kaynak URI&#39;leri veya sunucu yapılandırması kullanın&#46; Gömülü Roots isteği uyumluluk desteğidir; tercih edilen yeni tasarım değildir&#46; |
| İstek meta verileri | Protokol sürümü ve istemci yetenekleri zorunludur; istemci kimliği SHOULD&#39;dur, MUST değildir&#46; Bu örneklerde kimliği gönderin&#46; Kimlik doğrulama değildir&#46; |
| Keşif ve HTTP yönlendirmesi | Keşfi uygulayın; yöntem ve protokol sürümünü HTTP başlıklarında yansıtın&#46; `Mcp-Name` tüm RPC&#39;lere gelişigüzel değil, adlandırılmış işlemlere uygulanır&#46; |
| Sonuçlar ve önbellek ipuçları | Sıradan çekirdek sonuçlarda `complete`kullanılır; MRTR&#39;de `input_required`kullanılır&#46; Önbelleğe alınabilir tamamlanmış keşif/listesi/ve okuma sonuçlarında `ttlMs` ve `cacheScope`gerekir; her sonuç önbelleğe alınabilir değildir&#46; |
| Tasks | Uzantı `resultType: "task"`özelliğini sunar&#46; Her yanıtı `complete`olarak zorlamak yerine bunu koruyun&#46; Get/update/cancel kullanın; kaldırılan list/sonuç işlemleri bunun yerine geçmez&#46; |
| Bildirimler ve akış | Değişiklikler için katılım gerektiren POST yanıtı aboneliklerini kullanın&#46; İlerleme sunucudan istemciye doğrudur ve istek kapsamındadır&#46; Bağımsız GET veya olayların yeniden oynatılması/devam ettirme yoktur&#46; |
| Günlükler | Dil günlük kaydını stderr&#39;e ve OpenTelemetry&#39;ye yönlendirin&#46; İstek başına protokol günlük kaydı, yeni bir gözlemlenebilirlik örneği değil, kullanımdan kaldırılmış uyumluluk davranışıdır&#46; |
| Yetkilendirme ve şemalar | Kod kullanılmadan önce mevcut bir issuer&#39;ı doğrulayın; kimlik bilgilerini issuer&#39;a bağlayın; DCR yerine CIMD/ön kaydını tercih edin&#46; Yerel başvurular ve sınırlı doğrulama dahil gerçek JSON Schema 2020&#45;12 desteğini kullanın&#46; |
| Sıfır eşleşme için harfiyen denetim | Korunan çevirilerle, zorunlu geçmiş geçiş raporuyla/uyumlu değildir&#46; Ham eşleşmeleri raporlayın ve her istisnayı sınıflandırın; yararlı testleri silmeyin veya sıfır elde etmek için geçmişi yeniden yazmayın&#46; |

Kullanımdan kaldırılmış özellikler kaydındaki, hiçbir özelliğin kaldırılmadığı yönündeki ifade *şu
yaşam döngüsü politikası* değişiklik günlüğündeki geriye dönük uyumsuz kaldırmaları geçersiz kılmaz&#46;
Esas alınması gereken tarihsel sürüm adayı blogu değil, son spesifikasyondur&#46;

## SDK desteği

Protokol desteğini büyük sürüm numarasından çıkarsamak yerine sürüm notları kontrol edildi&#46;
Destek taban sürümü ile depodaki test edilmiş/sabitlenmiş hedef birbirinden ayrıdır&#46;
Gereken mevcut hedefleri [AGENTS.md](../AGENTS.md)uyarınca koruyun;
önceden taşınmış örnekleri destek sunan ilk sürüme düşürmeyin&#46;
Yerel derleyici veya paket aynası eksik diye hiçbir örnek LEGACY değildir&#46;

| SDK | Sürüm kanıtıyla belirlenen ilk kararlı destek | Mevcut depo hedefi | Notlar |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | Şunları kullanın&#58; `MCPServer` ve modern `Client`; gerçek keşif trafiğini inceleyin&#46; |
| TypeScript/JavaScript modüler SDK&#39;sı | [2&#46;0&#46;0 çekirdeği](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) ve eşleşen modüler paketler | 2&#46;4&#46;0; Node bağdaştırıcısı 2&#46;1&#46;2 | Eski monolitik/eski bağdaştırıcı hedef değildir&#46; Paketlerin bağdaştırıcı sürümleri birbirinden bağımsızdır&#46; |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | Keşfi doğrulayın/yalnızca paket başvurularını değil, istek başına anlaşmayı da doğrulayın&#46; |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | Şunu kullanın&#58; `io.modelcontextprotocol.modern`&#46; Sürüm notlarında modern istemci uzantılarının henüz desteklenmediği açıkça belirtiliyor&#46; |
| Spring AI | [Destek sağladığı doğrulanmış 2&#46;1&#46;0 sürümü](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | Açık `MODERN` sunucu yapılandırmalarında mevcut&#46; Desteği sağlayan en erken sürüm bağımsız olarak belirlenmedi&#46; |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` tek başına hâlâ eski yaşam döngüsünü seçer; açık keşif yaşam döngüsünü kullanın&#46; |
| Inspector | [2&#46;17&#46;0 mevcut kararlı sürüm](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | Sürüm güvenlik düzeltmeleri içeriyor&#46; Daha eski bir ayna varsayılanıyla değiştirmeyin&#46; |

## Örnek envanteri ve kararlar

Süslü parantezli yollar ek incelenmemiş projeleri değil, kardeş klasörleri listeler&#46;
`ok` statik envanterde etkin, yasaklanmış bir kullanım belirlenmediği anlamına gelir; yürütme
aşağıda kaydedilene kadar **DOĞRULANMAMIŞ** durumundadır&#46; Destekleyen bir SDK sürümü, her isteğe bağlı uzantının uygulandığı
iddiası değildir&#46; Paylaşılan test bildirimleri, sahibi olan örneğin SDK&#39;sını devralır;
yalnızca bulut SDK&#39;sını kullanan örnekler MCP sunucu SDK&#39;ları değildir&#46;

| dosya/klasör | ders | dil/SDK | kullanılan özellikler | durum (kaldırıldı/kullanımdan kaldırıldı/tamam) | SDK 2026&#45;07&#45;28&#39;i destekliyor mu? (Evet/Hayır &#43; sürüm) | karar (GEÇİR / KALDIR / ESKİ / KORU) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | Güvenlik | TypeScript modüler SDK | Modern HTTP, CIMD, issuer kontrolleri, açık DCR uyumluluğu | tamam | Evet, 2&#46;4&#46;0 | KORU |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | İlk sunucu | C#, Spring AI, Python, Rust, TypeScript | Keşif, araçlar, stdio/HTTP, meta veriler | tamam | Evet, 2&#46;4&#46;0 / Java 2&#46;2&#46;0 ile 2&#46;1&#46;0 / 2.3.0 / 3.12.1 / 2.4.0 | KORU |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | İstemci | C#, Java, Python, Rust, TypeScript | Modern keşif ve hesap makinesi çağrıları | tamam | Evet, 2&#46;4&#46;0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | KORU |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | İstemci listeleri | C#, Java, Python, TypeScript | Test paketlerinin kapsadığı modern istemci örnekleri | tamam | Evet, sahibi olan test paketi sürümü sabitliyor | KORU |
| `03-GettingStarted/02-client/client_example_rust.rs` | Yetim istemci listesi | Rust | Eski `serve()` ve var olmayan kardeş hesap makinesi yolu | kaldırıldı | Evet, rmcp 3&#46;12&#46;1 alternatifi destekliyor | KALDIR&#58; 2&#46; katmanda yapıldı; çalıştırılabilir Rust çözümünün kopyası |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | Model istemcisi | C#, Java, Python, Rust, TypeScript | Doğrudan sağlayıcı entegrasyonu ve araç yönlendirme | tamam | Evet, sahibi olan bildirimler güncel hedefleri kullanıyor | KORU |
| `03-GettingStarted/04-vscode/solution` | VS Code | Ana makine yapılandırması | Yerel hesap makinesini başlat | tamam | Evet, modern sunuculara başvuruluyor; ana makine desteği ayrı | KORU |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | Modern yerel taşıma | tamam | Evet, 2&#46;4&#46;0 / 2.3.0 | KORU |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | Güncel modüler sunucu, ancak paket açıklaması eski | tamam | Evet, 2&#46;4&#46;0 | GEÇİR&#58; spesifikasyon etiketini düzeltin ve yürütülebilir dosyayı doğrulayın&#46; **1&#46; katmanda tamamlandı:** `package.json` açıklama artık 2026&#45;07&#45;28 diyor; derleme, ham stdio kablosu ve Inspector 2&#46;17&#46;0 doğrulandı (sonuçlara bakın) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Akışlı HTTP | C#, Python | İstek kapsamlı ilerleme ve durumsuz çağrılar | tamam | Evet, 2&#46;4&#46;0 / 2.3.0 | KORU |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Akışlı HTTP | Java/Spring AI | Modern istemci, MODERN sunucu, ilerleme | tamam | Evet, 2&#46;2&#46;0 / Spring AI 2.1.0 | KORU |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Akışlı HTTP | Rust | Açık keşif, durumsuz HTTP | tamam | Evet, 3&#46;12&#46;1 | KORU |
| `03-GettingStarted/07-aitk/solution` | Araç seti ataması | Python listesi | Hesap makinesi karekök aracı | tamam | Evet, başvurulan Python 2&#46;3&#46;0 çözümü | KORU |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | Gelişmiş sunucu | Python/TypeScript | Şemalar ve düşük düzeyli araç işleyicileri | tamam | Evet, 2&#46;3&#46;0 / 2.4.0 | KORU |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | Yerel bearer kimlik doğrulaması | Python/TypeScript | Korunan modern uç nokta | tamam | Evet, 2&#46;3&#46;0 / 2.4.0 | KORU |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | JWT laboratuvarı | JWT kitaplıkları, MCP SDK&#39;sı yok | Belirteç doğrulama alıştırmaları | tamam | Eşlik eden modern kimlik doğrulama örnekleri aracılığıyla evet; bağımsız MCP bağımlılığı yok | KORU |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | Kapsamlandırılmış kimlik doğrulama | Python/TypeScript | JWT erişim belirteçleri ve modern araçlar | tamam | Evet, 2&#46;3&#46;0 / 2.4.0 | KORU |
| `03-GettingStarted/14-sampling/code/python` | İstemcinin sahip olduğu model istekleri | Python | Kullanımdan kaldırılmış Sampling&#39;i gömen MRTR, sağlayıcı geri çağrısı, doğrudan LLM karşılaştırması | kullanımdan kaldırıldı | Evet, 2&#46;3&#46;0; desteklenmeyen SDK istisnası değil | KALDIR&#58; 2&#46; katmanda yapıldı; doğrudan sağlayıcı ve elicitation alternatiflerine bağlantı verildi |
| `03-GettingStarted/14-sampling/solution/python` | Ürün açıklaması ödevi | Python | MRTR üzerinden aynı kullanımdan kaldırılmış Sampling yükü | kullanımdan kaldırıldı | E, 2&#46;3&#46;0 | KALDIR&#58; 2&#46; katmanda yapıldı; yararlı öğrenme noktaları yerine geçen notta korundu |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript; ext-apps | UI kaynakları, korumalı alanlı ana makine, uygulama aracı çağrıları | uygun | E, çekirdek 2&#46;4&#46;0; ext&#45;apps 2&#46;0&#46;4 | KORU; uygulama aracı adını kaldırılan çekirdek RPC&#39;den ayır |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Apps başlatıcısı | npm sarmalayıcısı | Alt projeyi başlat | uygun | Alt bildirim üzerinden E | KORU |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/sağlayıcı SDK&#39;sı | Harici hizmette Toolbox keşfi | uygun | E, MCP 2&#46;3&#46;0; canlı hizmet doğrulanmadı | KORU |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | Hesap makineleri | Altı ana dilin tümü | Araçlar, keşif, modern aktarımlar | uygun | E, mevcut hedef sürüm sabitlemeleri | KORU |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | Paylaşılan kontroller | C#, Node, Python | Olumlu modern davranış ve kaldırılmış yöntemlere yönelik olumsuz iddialar | uygun | E, ilgili örneğin sürüm sabitlemeleri | YALNIZCA değiştirilenlerle bağlantılı testleri TAŞI/kaldırılmış örnekler; olumsuz iddiaları koru |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | Pratik dağıtım | C#/Aspire | Modern HTTP ve hizmet varsayılanları | uygun | E, MCP 2&#46;4&#46;0; altyapı projelerinin MCP bağımlılığı yok | KORU |
| `04-PracticalImplementation/samples/java/containerapp` | İçerik güvenliği | Java/LangChain4j | Modern araç çağrıları ve harici güvenlik sağlayıcısı | uygun | E, modern istemci yapılandırıldı; sağlayıcı kimlik bilgileri gerektirir | KORU |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | Pratik sunucular | JavaScript, TypeScript, Python | Modern araçlar/kaynaklar/istemler | uygun | E, 2&#46;4&#46;0 / 2.3.0 | KORU |
| `04-PracticalImplementation/pagination` | Sayfalama | Python | Sınırlandırılmış listeleme ve imleçler | uygun | E, paylaşılan Python 2&#46;3&#46;0 paketi | KORU |
| `05-AdvancedTopics/samples` ve kök gereksinimler | Paylaşılan gelişmiş paket | Python | Açık tutamaçlar, MRTR elicitation, ilerleme, doğrudan sağlayıcı, kuyruk aktarımı | uygun | E, 2&#46;3&#46;0 | KORU; dil kapsamını ayrıca genişlet |
| `05-AdvancedTopics/mcp-root-contexts` | Açık bağlam | Paylaşılan Python paketi | Açık bağımsız değişkenler/Roots yeteneği değil, kaynaklar ve yetkilendirilmiş tutamaçlar | uygun | E, 2&#46;3&#46;0 | KORU&#58; zaten yararlı bir alternatif |
| `05-AdvancedTopics/mcp-sampling` | Doğrudan sağlayıcı üzerinden üretim | Paylaşılan Python paketi | Sağlayıcı Responses API&#39;si; protokol Sampling değil | uygun | E, 2&#46;3&#46;0 | KORU&#58; kayıt defterinin önerdiği alternatif |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | MODERN, korumalı sunucu | uygun | E, 2&#46;2&#46;0 / 2.1.0 | KORU |
| `05-AdvancedTopics/web-search-mcp` | Web araması | Paylaşılan Python paketi | Arama araçları ve doğrudan sağlayıcı çağrıları | uygun | E, 2&#46;3&#46;0 | KORU |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Aracı tümleştirmesi | Python/notebook | Yerel MCP köprüsü ve bulut sınırı | uygun | E, paylaşılan 2&#46;3&#46;0 sürüm sabitlemesi; canlı hizmet doğrulanmadı | KORU |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | Barındırılan aracı | Sağlayıcı/aracı SDK&#39;ları | Harici Toolbox onayı ve araç arama | uygun | Doğrudan MCP sunucu SDK&#39;sı yok; harici protokol doğrulanmadı | KORU; hizmet sürümüne ilişkin uyarıları açıkça sakla |
| `06-CommunityContributions/samples/python` | CSV katkısı | Python | Modern araçlar ve sınırlandırılmış CSV girdisi | uygun | E, 2&#46;3&#46;0 | KORU |
| `07-LessonsfromEarlyAdoption/samples/python` | Erken benimseme senaryoları | Python | Modern araçlar ve sağlayıcıdan yalıtılmış testler | uygun | E, 2&#46;3&#46;0 | KORU |
| `08-BestPractices/samples/python` | En iyi uygulamalar | Python | Araç doğrulama, sınırlandırılmış davranış, modern meta veriler | uygun | E, 2&#46;3&#46;0 | KORU |
| `08-BestPractices/reliability-sidecars/python` | Güvenilirlik yan bileşeni | Python, MCP bağımlılığı yok | Uygulama düzeyinde yeniden denemeler ve idempotency | uygun | Kablolu iletişim SDK&#39;sı yok; modern sunucularla birlikte kullanılabilir | KORU |
| `09-CaseStudy/docs-mcp/solution/python` | Belge getirme | Python | Modern belgeleme araçları ve çalışma planları | uygun | E, 2&#46;3&#46;0 | KORU |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Düzenleyici belgeleri | Ana makine yapılandırması | VS Code&#39;da harici sunucu | uygun | Harici ana makine/sunucu davranışı doğrulanmadı | KORU |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` ve kök pyproject | İş akışı laboratuvarları | Python | Tarayıcı/hava durumu/GitHub araçları, keşif, açık onaylar | uygun | E, 2&#46;3&#46;0 | KORU |
| `11-MCPServerHandsOnLabs/solution` ve requirements&#45;test | Veritabanı/RAG laboratuvarları | Python | Modern araçlar, MRTR, kullanımdan kaldırılmış protokol günlük kaydı çağrısı | kullanımdan kaldırıldı | E, 2&#46;3&#46;0 | Günlük çıktısını stderr&#39;e TAŞI ve buna bağlı kontrolleri güncelle/belgeler&#46; **1&#46; katmanda yapıldı:** `sales_summary` günlükler, şu yolla stderr&#39;e yazılır&#58; `logging`; kablo testi, beş laboratuvar README&#39;si ve `VALIDATION.md` güncellendi (sonuçlara bakın) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` İngilizce ders metni | Müfredat | Belgeler ve satır içi kod parçacıkları | Güncel açıklamalar ve geçmişe ait/kullanımdan kaldırma başvuruları | uygun | Kod parçacıklarında ilgili SDK tablosunu uygula | Artakalan önerileri TAŞI/yalnızca gezinme amaçlı; doğru uyarıları koru |
| `01-CoreConcepts/mcp-2026-07-28.md` | Neler değişti | Tarihsel karşılaştırma | Kasıtlı olarak önceki/sonraki kablolu iletişim örnekleri | uygun | Çalıştırılabilir bir eski örnek değil | KORU; asla silme |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | Tarihsel kanıt | Belgeler | Önceki revizyonlar ve kaydedilmiş sınırlamalar | uygun | Çalıştırılabilir örnekler değil | Geçmişi KORU; güncel sonuçları ekle |
| `translations/**`, `translated_images/**` | Oluşturulan müfredat | Oluşturulan kopyalar | Önceden kaldırılmış İngilizce dersler de dahil olmak üzere eski protokol başvuruları | kullanımdan kaldırıldı/kaldırılmış başvurular | Çevrilmiş metinden SDK desteği olduğu sonucunu çıkarma | DOKUNMADAN KORU; etkilenen İngilizce kaynaklardan yeniden oluştur |

Bu ilk envanterde, desteklenmeyen SDK kullandığı doğrulanmış hiçbir ESKİ örnek yoktur&#46;
Yürütme
bu makinede başarısız oluyor diye modern özellikleri destekleyen bir SDK&#39;ya yanlışlıkla eski örnek başlığı eklemeyin&#46; Eksik özellik desteği boşluklar tablosunda yer almalıdır&#46;

## Kaldırma kaydı

2&#46; katman, 1&#46; katman temelinden aşağıdaki dosyaları siler&#46; Aşağıdaki yollar
artık var olmayan dosyalara bağlantı değil, geçmiş kayıtlarıdır&#46; Korunan
neler değişti dersi ve oluşturulan çeviriler değiştirilmeden bırakılmıştır&#46;

| Gerçek kaldırma veya korunan alan | Neden | Yerine ne geçiyor |
| --- | --- | --- |
| SİL `03-GettingStarted/02-client/client_example_rust.rs` | Eski yaşam döngüsü; çalıştırılabilir modern Rust istemcisini yineliyor ve bağımsız bir bildirim/test girişi yok; var olmayan bir kardeş sunucuya başvuruyor | [Modern Rust çözümü](../03-GettingStarted/02-client/solution/rust/README.md); istemci dersi bu bağlantıyı koruyor ve yerine geçen bir not ekliyor |
| SİL `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | MRTR aktarımı modern, ancak Sampling kullanımdan kaldırılmış durumda; doğrudan sağlayıcı karşılaştırması mevcut üretim öğretimini yineliyor | [Doğrudan sağlayıcı kullanan model istemcileri](../03-GettingStarted/03-llm-client/README.md), [doğrudan üretim](../05-AdvancedTopics/mcp-sampling/README.md), ve [MRTR elicitation](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| SİL `03-GettingStarted/14-sampling/solution/README.md` ve `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | Ürün ödevi aynı kullanımdan kaldırılmış yeteneği yineliyor ve silinen sağlayıcı yardımcısına bağlı | [Ders için alternatif notu](../03-GettingStarted/14-sampling/README.md); yinelenen ödev veya gelecekte bozuk örnek bağlantısı yok |
| Öğretici bölümleri ve kod parçacıklarını buradan KALDIRIN&#58; `03-GettingStarted/14-sampling/README.md` | Eski metin, yanlış biçimde MRTR&#39;nin Sampling&#39;i güncel hale getirdiğini ileri sürüyordu | Mevcut yol altında kısa bir alternatif notu; doğrudan sağlayıcıyla/güncel elicitation ve normatif kullanımdan kaldırma/değişiklik günlüğü bağlantıları |
| SİL `03-GettingStarted/tests/python/test_sampling.py`; yalnızca yetenekten bağımsız koruma kontrollerini değiştir | Örneğe özgü katalog/sağlayıcı kontrollerinin artık sorumlu bir örneği yok; ilgisiz devam korumasını silmek kapsamı geriletir | [Yalnızca testlerde kullanılan elicitation fikstürü](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [MRTR gerileme testleri](../../../03-GettingStarted/tests/python/test_mrtr.py), ve mevcut [doğrudan sağlayıcı testleri](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` kimliği doğrulanmış özneye bağlamayı korur |
| Bağımsız Roots/Modül 05&#39;teki Sampling dersi klasör adları | Kaldırma adayı değil&#58; içerik zaten açık bağlamı öğretiyor/doğrudan API&#39;ler | Mevcut alternatifleri koru ve kullanımdan kaldırma notlarını netleştir |
| Apps uygulama aracı şu adla anılır&#58; `ping` | Kaldırılmış bir çekirdek RPC değil; sıradan `tools/call` adlar uygulama tarafından tanımlanır | Apps işlevselliğini koru; karışıklığı önlemek gerekirse yalnızca açıklığa kavuştur veya yeniden adlandır |

Toplam 15 dosya kaldırıldı&#58; Rust listelemesi, 13&#46; dersin 13 kod/belgesi
dosyası ve Sampling test dosyası&#46; Ders yolu kısa bir not olarak kalır&#46;
Hiçbir SDK sürümü değişmedi; iki eski bildirimin kaldırılması sürüm yükseltmesi değildir&#46;

Gelen gezinme düzeltmeleri kök bölümü kapsar `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`, istemci ve gelişmiş sunucu derslerini, Apps gezinmesini
paylaşılan Python test belgelerini ve güncel `changelog.md`
girdiyi&#46; Geçmişteki değişiklik günlüğü/denetim yolu başvuruları, etkin
bağlantılar veya yönergeler değil, geçmiş kayıtlarıdır&#46; `.github/samples.json` artık ikisini de kaydetmiyor
silinen örnekleri; belge kod parçacığı kontrolleri artık Python kod blokları beklemiyor
alternatif notunda ve CI seçimi gerileme testleri kullanımdan kaldırılmış kökleri reddediyor&#46;

Devam bütünlüğü, süre sonu, istek/çağıran bağlamının eşleşmesi ve aynı isteğin yeniden yürütülmesi
gerçek SDK elicitation&#39;ı üzerinden kapsanmaya devam eder&#46; Test amaçlı fikstür yeni bir
boşluk örneği, üretim onay sistemi veya 3&#46; katmanın alternatifi değildir&#46;

## Müfredat haritası

Diller, çevirileri değil çalıştırılabilir kaynak kodunu veya gösterilen kod parçacıklarını belirtir&#46;
Modül 03 normalde Python, TypeScript, C#, Java ve Rust&#39;ı destekler; JavaScript
hesap makinesi de birinci sınıf bir örnektir&#46; Modül 05 çoğunlukla Python&#39;ın yanı sıra Java
OAuth ve Python/C# barındırılan aracılardan oluşur&#46; Aşağıdaki dil eksiklikleri SDK hatası değildir&#46;

| Modül/ders | Kavramlar | Diller veya biçim |
| --- | --- | --- |
| 00 Giriş; sözlük | Ana makineler, istemciler, sunucular, terminoloji | Kavramsal |
| 01 Temel kavramlar; neler değişti | Araçlar/kaynaklar/istemler, meta veriler, keşif, geçmiş farkı | Python, JavaScript, C#, Java kod parçacıkları; geçiş diyagramları |
| 02 Güvenlik; güvenlik denetimleri; en iyi uygulamalar ve hızlı başvuru sayfaları | Yetkilendirme sınırları, istem enjeksiyonu, güven, kapsamlar | Kavramsal içerik, TypeScript CIMD örneği |
| 02 Azure Content Safety ve uygulama kılavuzu | Sağlayıcı güvenlik sınırı | Pratik örneklere bağlanan kavramsal içerik |
| 03&#46;01 İlk sunucu | Araçlar ve aktarımlar | Python, TypeScript, C#, Java, Rust |
| 03&#46;02 İstemci | Keşif, araç listeleme/çağırma | Python, TypeScript, C#, Java, Rust |
| 03&#46;03 LLM istemcisi | İstemcinin sahip olduğu doğrudan sağlayıcı tümleştirmesi | Python, TypeScript, C#, Java, Rust |
| 03.04 VS Code | Ana makine yapılandırması | JSON ve çalıştırılabilir sunucu bağlantıları |
| 03.05 Stdio | Yerel süreç aktarımı, stderr disiplini | Python, TypeScript, C# |
| 03&#46;06 HTTP akış aktarımı | Durumsuz HTTP, istek kapsamlı ilerleme | Python, C#, Java, Rust |
| 03&#46;07 Araç takımı | Ana makine/model deneyleri | Python ödevi ve ana makine yönergeleri |
| 03&#46;08 Test | Kablolu iletişim iddiaları ve sağlayıcı benzetimleri | Paylaşılan Python, Node, C#, Java, Rust paketleri |
| 03&#46;09 Dağıtım | Durumsuz dağıtım ve yetkilendirme | Kavramsal |
| 03&#46;10 İleri düzey | Düşük düzeyli araçlar ve doğrulama | Python, TypeScript |
| 03&#46;11 Basit kimlik doğrulama | Bearer/JWT erişim belirteçleri, kapsamlar | Python, TypeScript |
| 03&#46;12 Ana makineler | Ana makineye özgü yapılandırma | JSON ve yönergeler |
| 03.13 Inspector | Araç keşfi, yürütme, hata ayıklama | Inspector komutları |
| 03&#46;14 Sampling yerine geçen not | Doğrudan sağlayıcı ve elicitation başvuruları; kullanımdan kaldırılmış öğretici 2&#46; katmanda kaldırıldı | Yalnızca başvuru; çalıştırılabilir Sampling demosu yok |
| 03.15 Apps | UI kaynağı, araçlar, korumalı alanlı ana makine | Yalnızca TypeScript |
| 03.16 Foundry Toolbox | Harici Toolbox araçları | Python; bulut gereklidir |
| 03&#46;17 Durumsuz çekirdek | Keşif, meta veriler, açık tutamaçlar, round&#45;robin dinleyicileri, özel önbellek ipuçları | Python, TypeScript, C# |
| 03&#46;18 Çok turlu girdi | Elicitation, kullanıcı kararları, korunan durum, yeniden deneme kimlikleri, yeniden yürütme sınırları | Python, TypeScript, C# |
| 03 Hesap makineleri | Araç uygulamaları, hatalar, modern kablolu iletişim kontrolleri | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 Pratik uygulama; sayfalama | Araçlar/kaynaklar/istemler, içerik güvenliği, dağıtım, sayfalama | Python, TypeScript, JavaScript, C#, Java; Python&#39;da sayfalama |
| 05&#46;01 Tümleştirme | Sağlayıcı sınırları | Paylaşılan Python |
| 05&#46;02 Çok modlu | Türlendirilmiş görüntü/ses/metin içeriği | Paylaşılan Python |
| 05.03 OAuth | OAuth korumalı modern MCP | Java/Spring AI |
| 05&#46;04 Açık bağlam | İzin listesine alınmış bağımsız değişkenler, kaynak URI&#39;leri, süresi dolan tutamaçlar | Paylaşılan Python |
| 05&#46;05 Yönlendirme | Uygulama yönlendirmesi; üst bilgi yönergeleri | Paylaşılan Python; çalıştırılabilir üst bilgi ağ geçidi yok |
| 05&#46;06 Doğrudan üretim | Doğrudan sağlayıcı API&#39;si, bütçeler, hata yönetimi | Paylaşılan Python |
| 05.07 Ölçeklendirme | Kopyalar ve uygulama durumu | Kavramsal; çalıştırılabilir yük devretme örneği yok |
| 05.08 Güvenlik | İşlem başına yetkilendirme | Python bağlantıları ve yönergeler |
| 05.09 Web araması | Sağlayıcı destekli araçlar | Python |
| 05.10 Gerçek zamanlı akış | Sınırlandırılmış ilerleme/iptal | Paylaşılan Python; çalıştırılabilir abonelik örneği yok |
| 05.11 Gerçek zamanlı arama | Bağlama duyarlı sorgular | Paylaşılan Python |
| 05.12 Entra | Kimlik ve yetkilendirme | Yönergeler; bulut sınırı |
| 05.13 Foundry aracı tümleştirmesi | MCP köprüsü ve sağlayıcı yalıtımı | Python/notebook |
| 05.14 Bağlam mühendisliği | Bağlam bütçeleri ve bilgi getirme | Paylaşılan Python |
| 05.15 Özel taşıma | Gerçek MCP iletilerini taşıyan işlem içi kuyruk | Python |
| 05.16 Protokol özellikleri | Keşif, MRTR elicitation, ilerleme, önbellek ipuçları | Paylaşılan Python |
| 05.17 Hasım ajanlar | Paylaşılan araçlar, karşıt akıl yürütme rolleri | Paylaşılan Python |
| 05.18 Barındırılan ajan | Araç kutusu keşfi, onaylar, araç arama | Python, C#; bulut gerektirir |
| 06 Topluluk | Katkı tasarımı ve sınırlandırılmış CSV araçları | Python |
| 07 Erken benimseme; Microsoft sunucuları | Senaryo ödünleşimleri ve ana bilgisayar/hizmet sınırları | Python senaryoları ve kavramsal yönergeler |
| 08 En iyi uygulamalar; güvenilirlik yan araçları | Doğrulama, yeniden denemeler, idempotentlik, iptal | Python |
| 09 Vaka çalışması dizini | Üretim kalıpları ve uyarılar | Kavramsal |
| 09 Azure DevOps/YouTube | Harici otomasyon ve yazma onayı | Kavramsal/harici |
| 09 API Management | API'den araca ağ geçidi | Harici/bulut yönergeleri |
| 09 Docs MCP, senaryolar 1-3 | Bilgi getirme, çalışma planları, düzenleyici tümleştirmesi | Python ve ana bilgisayar yapılandırması |
| 09 Publora | Uzaktan yayımlama ve yetkilendirme | Harici hizmet yönergeleri |
| 09 Seyahat ajanları | Ajan orkestrasyonu | Harici örnek yönergeleri |
| 10 Laboratuvar 1 | Modeller ve ana bilgisayarlar | Araç seti yapılandırması |
| 10 Laboratuvar 2 | Tarayıcı araçları ve model istemcisi | Python |
| 10 Laboratuvar 3 | Hava durumu sunucusu ve Inspector | Python |
| 10 Laboratuvar 4 | Yetkilendirilmiş GitHub/VS Code otomasyonu | Python |
| 11.00 Giriş | Veritabanı tümleştirmesi | Python ile paylaşılan perakende çözümü |
| 11.01 Mimari | Depo/sağlayıcı sınırları | Python ile paylaşılan perakende çözümü |
| 11.02 Güvenlik | Mağaza yetkilendirmesi ve çok kiracılı yapı | Python ile paylaşılan perakende çözümü |
| 11.03 Kurulum | Bağımlılıklar ve yerel hizmetler | Python, SQL, kapsayıcılar |
| 11.04 Veritabanı | Şema, satır güvenliği, vektörler | SQL |
| 11.05 MCP sunucusu | Modern yaşam döngüsü ve MRTR | Python |
| 11.06 Araçlar | Sınırlandırılmış perakende sorguları | Python |
| 11.07 Anlamsal arama | Gömme sınırı ve bilgi getirme | Python, PostgreSQL/pgvector |
| 11.08 Test | Protokol ve veritabanı tümleştirmesi | Python |
| 11.09 VS Code | Yerel ana bilgisayar yapılandırması | JSON |
| 11.10 Dağıtım | Korunan uzak sınır | Yönergeler; yerel örnek stdio kullanıyor |
| 11.11 İzleme | Uygulama günlükleri ve ölçümler | Python; protokol günlüklemesi için geçiş gerekiyor |
| 11.12 En iyi uygulamalar | Yetkilendirme, hata yönetimi, operasyonlar | Python ile paylaşılan çözüm |
| 12 Araçlar; 12.01 Copilot uygulaması | Ana bilgisayar kurulumu ve araç onayı | Yapılandırma ve yönergeler |

## Boşluk analizi

P1, temel sunucu ve/istemci doğruluğudur; kaldırılan öğretici içeriğin yenilenmesidir.
P2, isteğe bağlı uzantılar, operasyonel derinlik ve ek dil eşitliğidir.
P3, tamamlayıcı öğretim içeriğidir. Önerilen yollar mevcut olana kadar bağlantı değildir.
Tüm depo genelinde yapılan kaynak aramasında çalıştırılabilir bir `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`, ya da JSON Schema `2020-12` alıştırmasına dair açık bir içerik bulunmadı.
SDK'nin örtük desteği, bu özelliği işleyen bir dersle aynı şey değildir.

| kavram | şu anda ele alınıyor mu? (nerede) | boşluk | önerilen örnek | hedef modül | diller | öncelik (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| Durumsuz istekler ve açık tanıtıcılar | [03.17](../03-GettingStarted/17-stateless-core/README.md), katman 3'te eklendi | Üç dil için tamamlandı; dağıtık kalıcılık kapsam dışı | Paylaşılan uygulama deposu, açık sepet tanıtıcısı, iki dinleyici, bağlılık gerektirmez | 03 | Python, TypeScript, C# | P1 |
| Keşif ve sürüm seçimi | [03.17](../03-GettingStarted/17-stateless-core/README.md), katman 3'te eklendi | Üç dil için tamamlandı; kesin Python sabitlemeleri CI'da doğrulandı | Gerçek STDIO keşfi, desteklenmeyen açılış sürümü hataları, HTTP kurtarma, yalnızca modern SDK istemcileri | 03 | Python, TypeScript, C# | P1 |
| MRTR elicitation | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), katman 3'te eklendi | Üç dil için tamamlandı; kesin Python sabitlemeleri CI'da doğrulandı | Hassas olmayan kullanıcı girdisi, kabul et/reddet/iptal et, korunan durum, girdiyi aynen yansıtma ve yeni kimlikler | 03 | Python, TypeScript, C# | P1 |
| Roots'un yerine geçme | [03.17](../03-GettingStarted/17-stateless-core/README.md), katman 3'te eklendi | Üç dil için tamamlandı | Sıradan bağımsız değişkenler olarak izin verilen belge anahtarları; gelişigüzel yollar veya Roots özelliği yok | 03 | Python, TypeScript, C# | P1 |
| Sampling'in yerine geçme | 03.03'te doğrudan sağlayıcı istemcileri; 05.06'da üretim; [yerine geçme notu](../03-GettingStarted/14-sampling/README.md) | Yeniden kullanım ve diller arası yeni kullanıcı girdisi bağlamı/bağlantılarıyla tamamlandı | Yinelenen Sampling yük örneği yok; MRTR, Sampling'i kullanımdan kaldırılmış olmaktan çıkarmaz | 03 ve 05 | Mevcut Python, TypeScript, C#, Java, Rust istemcileri | P1 |
| Değişiklik abonelikleri | Protokol ve/akış derslerinde açıklama | Çalıştırılabilir, isteğe bağlı akış, onay, bildirim etiketleme veya bağlantı kesilince temizlik yok | `mcp-subscriptions` | 05 | Python, TypeScript, C# kaynak doğrulamasından sonra | P2 |
| Tasks uzantısı | Temel kavramlar ve geçiş derslerindeki açıklamalar | Çalıştırılabilir kalıcı görev/alma/güncelleme/iptal yaşam döngüsü yok | `mcp-tasks` açık uzantı anlaşması ve terminal hatalarla | 05 | Python, TypeScript, C# kaynak doğrulamasından sonra; Java 2.2 modern istemci uzantısı boşluğu doğrulandı | P2 |
| MCP Apps | Çalıştırılabilir TypeScript sunucusu/03.15'teki ana bilgisayar | Python/C# eşitliği ve ana bilgisayar matrisi | Başka bir TypeScript kopyası yerine mevcut dersi genişlet | 03.15 | Python, C# yalnızca uzantı SDK API'leri doğrulanırsa | P2 |
| Önbellek kapsamı ve yönlendirme başlıkları | [03.17](../03-GettingStarted/17-stateless-core/README.md) ağ geçidi ve kablo düzeyi denetimleri | Başlık tutarlılığı/özel, sıfır TTL ipuçları ele alınıyor; önbellek isabeti yalıtımı sonraya bırakıldı | Önbellek uygulaması veya test edilmiş önbellek yeniden kullanımına ilişkin iddia yok | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry ve stderr | Stderr günlükleyicileri ve izleme açıklamaları | İz bağlamı yayılımı alıştırması yok; perakende hâlâ kullanımdan kaldırılmış protokol günlüklerini yayıyor | `mcp-observability`, açık `_meta` bağlam artı stderr yakalama | 05 | Python, TypeScript, C# kaynak doğrulamasından sonra | P2 |
| Yetkilendirmeyi sağlamlaştırma | TypeScript CIMD örneği ve düzenleyici testleri | Ek dil eşitliği; harici kimlik doğrulama hizmetinin test edildiği varsayılamaz | Kimlik doğrulama dersini çoğaltmak yerine mevcut dersi genişlet | 02 | Python, C# doğrulanmış kimlik doğrulama SDK desteğinden sonra | P2 |
| Tam JSON Schema 2020-12 | Olağan oluşturulmuş şemalar | Odaklı bir `$defs`/`$ref`/bileşim ve nesne olmayan çıktı gösterimi yok | `mcp-json-schema` yerel, yalnızca başvuru çözümlemesi ve doğrulama sınırlarıyla | 05 | Python, TypeScript, C# kaynak doğrulamasından sonra | P2 |
| Geçiş/sonrası | Korunan 01 neler değişti dersi | Çalıştırılabilir yan yana geçiş farkı yok | Yerine geçen örnekler kanıtlandıktan sonra mevcut derse açıklamalı fark ekle | 01 | Önce Python; eski önerileri yeniden canlandırma | P3 |

## Doğrulama planı ve kanıtlar

**Envanter tamamlandı:** izlenen dosyaların tamamının taranması, SDK manifestleri, İngilizce konu haritası,
resmî belirtim karşılaştırması ve sürüm notlarındaki destek denetimleri.
**Katman 1 yürütme kanıtı:** şurada kaydedildi:
[Katman 1 sonuçları](#layer-1-outcomes-migration-pr). Katman 1'in değiştirmediği örnekler
yeniden çalıştırılmadı ve önceki depo test iddiaları güncel
kanıt değildir.

Başlangıç ortamı incelemesinde yalnızca Windows Store Python başlatıcısı bulundu; PATH üzerinde
Node/npm/Java/Maven/Rust komutları yoktu ve .NET başlatıcısı yüklü bir
SDK olmadığını bildirdi. Python envanter girişimi bir Python süreci başlatmadı ve
durduruldu; tamamlanan envanterde bunun yerine PowerShell/.NET kullanıldı.
Paylaşılan makine ayarlarını değiştirmeden, somut araç eksikliği hatalarından sonra yalıtılmış araç kurulumunu deneyin.
Kullanılamayan bir çalışma zamanı için korumalı alanı suçlamayın veya örneği YASALSK olarak
yanlış etiketlemeyin.

Değiştirilen her/yeni örnek için şunları kaydedin: kesin SDK/çalışma zamanı, derleme/test komutu,
çıkış kodu, protokol/sürüm hataları, istek meta verileri, `resultType`, önbellek ipuçları,
sunulan özellikleri ve Inspector 2.17.0 sonucunu. Kullanımdan kaldırma uyarılarında başarısız sayın.
Ham HTTP için gerekli başlıkları ve protokol oturum durumunun bulunmadığını doğrulayın.
Sağlayıcı sınırlarını yalnızca testlerde taklit edin; canlı sağlayıcı denetimlerini ayrı raporlayın.
Doğrulama için başlatılan tüm süreçleri temizleyin.

İngilizce ve çeviriler genelinde yerel bağlantı hedeflerini ve parça tanımlayıcılarını doğrulayın;
önceden var olan çevrilmiş hataları gerilemelerden ayırın. Çeviri dosyaları
elle düzeltilemez. Harici bağlantıların erişilebilirliği ayrı bir ağ
denetimidir; yalnızca sözdizimini denetleyen bir Markdown grep'i, bağlantı denetleyicisi değildir.
Herhangi bir kategori denetlenmemiş veya başarısız durumdayken bozuk bağlantı olmadığını iddia etmeyin.

## Katman 1 sonuçları (geçiş PR'si)

Tarih: 2026-12-04. Dal `leestott-migrate-samples-mcp-2026-07-28`.

### Yapılan değişiklikler

| Yol | Değişiklik | Gerekçe |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` günlükleri `sales_summary row_count=<n>` Python üzerinden `logging` (stderr'e) yerine `ctx.session.send_log_message` | Protokol Logging özelliği 2026-07-28'de kullanımdan kaldırıldı; SDK yardımcısı temel çalıştırmada 4 uyarı verdi `MCPDeprecationWarning` (temel çalıştırmada) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | Çağrılar `logging.basicConfig(level=logging.INFO)` test sunucusu giriş noktasında | stderr satırını kablo düzeyi testte gözlemlenebilir kıl |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` fikstür stderr'i yakalar; `test_wire_mrtr_and_stderr_logging` hiç olmadığını doğrular `notifications/message` ile bile `io.modelcontextprotocol/logLevel: info`, stderr satırını doğrular ve yeniden denemenin günlük bildirimi göndermediğini doğrular | Protokol günlük bildiriminin geldiği iddiasını doğrulamayı değiştirir |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | Ders metni artık operatör günlüklerinin stderr'e yazıldığını ve protokol günlük bildirimlerinin gönderilmediğini söylüyor; `08-Testing` bir `-W error` pytest komutunu gösteriyor | İngilizce dersleri kodla tutarlı tut |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | Güncellenen satırlar ve "2026-12-04 yeniden doğrulama" alt bölümü | Sapmayı ve kanıtları kaydet |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` 2026-07-28 diyor (2025-11-25'ti) | Eskimiş etiket; kod zaten `serveStdio` kullanıyordu `legacy: "reject"` |
| `changelog.md` | Yeni "4 Aralık 2026" girdisi | Önemli değişiklikler için depo geleneği |

### SDK sürüm yükseltmeleri

Yok. Her manifest zaten AGENTS.md hedef sürüm sabitlemeleriyle eşleşiyor (Python `mcp`
2.3.0, Node adapter 2.1.2 ile TypeScript 2.4.0, C# net10.0 üzerinde 2.4.0, Java SDK
Spring AI 2.1.0 ile 2.2.0, `rmcp` 3.12.1, Inspector 2.17.0). Yukarıdaki SDK tablosundaki destek tabanları ayrıca bildiriliyor ve hiçbir şey eski sürüme düşürülmedi.
SDK tablosundaki destek tabanları ayrıca bildiriliyor ve hiçbir şey eski sürüme düşürülmedi.

### Doğrulanan giriş noktaları (statik inceleme, değişiklik gerekmiyor)

| Alan | Kanıt | Sonuç |
| --- | --- | --- |
| TypeScript/JavaScript istemcileri | `versionNegotiation` 2026-07-28'e sabitlendi | Modern; değişiklik yok |
| TypeScript/JavaScript stdio sunucuları | `serveStdio(..., { legacy: "reject" })` | Modern; değişiklik yok |
| TypeScript/JavaScript HTTP sunucuları | `createMcpHandler` istek başına taşıma | Modern; değişiklik yok |
| C# | Her istemci şunu ayarlar: `McpClientOptions { ProtocolVersion = "2026-07-28" }`; HTTP sunucuları şunu kullanır: `WithHttpTransport(o => o.Stateless = true)` | Modern; değişiklik yok |
| Java | Her içe aktarma `io.modelcontextprotocol.modern.*`; Spring AI sunucuları şunu seçer: `MODERN` | Modern; değişiklik yok |
| Rust stdio sunucuları (`01-first-server/solution/rust`, `samples/rust`) | Şunu çağırırlar: `.serve(stdio())` ancak şunu geçersiz kılarlar: `supported_protocol_versions()` yalnızca olacak şekilde. rmcp 3.12.1'de `[V_2026_07_28]` yanıtlar `serve_server_with_ct_inner` , tam satır içi içerikli ilk isteği kabul eder `server/discover`, tam satır içi içerikli ilk isteği kabul eder `_meta`ve reddeder `initialize` çünkü `negotiate_protocol_version` el sıkışması olmadan hiçbir sürüm bulamaz. Envanterdeki uyarı `serve()` istemci tarafı için geçerlidir. | Kaynak kodu incelemesine göre modern; **yürütmeyle DOĞRULANMADI** (Rust araç zinciri kurulmadı; Rust dosyası değiştirilmedi) |
| Python `docs_client.py` | Varsayılan `PROTOCOL_VERSION` gerçek bir `send_discover`; `--legacy-server` açık bir harici uç nokta için isteğe bağlıdır, stderr'e bir bildirim yazdırır ve paketlenmiş demo için reddedilir | Kasıtlı uyumluluk seçeneği; değişiklik yok |
| Python `ClientSession(*streams)` içinde `05-AdvancedTopics/samples/queue_transport.py` | Şununla çalıştırıldı: `python -W error`: keşif 2026-07-28'i listeliyor, `tools/list` ve `tools/call` başarılı oluyor, çıkış kodu 0 | Güncel; değişiklik yok |
| Sahipsiz `client_example_rust.rs`, lesson-14 Örnekleme klasörleri | Dokunulmadı | Kaldırma katmanına ait |

### Doğrulama kanıtları

Ana makine çalışma zamanları yalıtılmış bir oturum klasöründe sağlandı; hiçbir paylaşılan
ortam değiştirilmedi. Python 3.13.17 (resmî NuGet paketi), Node 26.14.0
(resmî kaynakla karşılaştırılarak SHA-256 doğrulandı `SHASUMS256.txt`) ve npm 11.21.3.

| Kontrol | Komut (belirtilen dizinden) | Sonuç |
| --- | --- | --- |
| Düzeltme öncesi Labs temel durumu | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` içinde `11-MCPServerHandsOnLabs/solution` | 39 başarılı, 1 atlandı, 4 `MCPDeprecationWarning` şundan `server.py:99` |
| Filtre eski kodu yakalıyor | Eski kodla aynı komut `server.py` geri yüklendi | 4 başarısız |
| Düzeltme sonrası Labs | Aynı komut | 39 başarılı, 1 atlandı, uyarı yok (son çalıştırma: 2026-12-04 16:42 UTC) |
| Labs kurulumu ve derlemesi (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | Bozuk gereksinim yok; çıkış kodu 0 |
| TypeScript stdio derlemesi | `npm ci` ardından `npm run build` içinde `03-GettingStarted/05-stdio-server/solution/typescript` | Çıkış kodu 0 |
| TypeScript stdio iletişimi | stdio üzerinden ham JSON-RPC | `server/discover` döndürüyor `resultType: "complete"` ile `supportedVersions: ["2026-07-28"]`; `tools/list` ve `tools/call` başarılı oluyor; `ping` ve `initialize` -32601 döndürüyor; stdout yalnızca JSON-RPC içeriyor |
| TypeScript stdio Inspector | Inspector 2.17.0 CLI, `--protocol-era modern`, `tools/list` ve `tools/call` | Başarılı |
| Kuyruk aktarım örneği | `python -W error queue_transport.py` içinde `05-AdvancedTopics/samples` | Çıkış kodu 0 |
| Markdown lint | `markdownlint-cli2` temel durumla karşılaştırıldığında, değiştirilen 7 Markdown dosyasında | Öncesinde ve sonrasında 351 bulgu; yeni bulgu yok (hepsi önceden mevcuttu, çoğunlukla MD013/MD022/eski `changelog.md` girdilerdeki MD032) |
| Yerel bağlantılar ve parçalar | Değiştirilen 7 Markdown dosyasında betik | 80 yerel bağlantı denetlendi; eksik bağlantı yok, hatalı parça yok |

### DOĞRULANMAMIŞ öğeler ve engeller

- **Labs veritabanı testleri.** Bir test atlandı çünkü `TEST_DATABASE_URL` ayarlanmamış. Canlı PostgreSQL/pgvector kullanılamıyordu.
- **Yerel `httpx2` sabitleme.** `requirements-test.txt` 2.17.0'ı sabitliyor; erişilebilen tek dizin (eski bir Microsoft paket proxy'si) en fazla 2.16.2'ye kadar çıkıyor ve `files.pythonhosted.org` bu ana makineden TLS el sıkışmasını gerçekleştiremiyor. Yerel Labs paketi 2.16.2 ile çalıştı. TLS atlama bayrakları ve genel kurulumlar kullanılmadı. **Koordinatörün bildirdiği üst kaynak CI güncellemesi:** [1. katman Linux Labs işi](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) tam olarak şunu kurdu: `mcp==2.3.0` ve `httpx2==2.17.0`; `python -m pytest -q` şunu döndürdü: `39 passed, 1 skipped in 3.00s` saat `2026-12-04T16:51:34.6614726Z`. Bu, CI'da sabit sürümle çevrimdışı Labs çalıştırma sorununu çözer; yerel ayna sınırlamasını çözmez.
- **Labs sunucusu için Inspector.** Bu değişiklik için yeniden çalıştırılmadı; daha önce kaydedilen çalıştırma `VALIDATION.md`içindedir. Stdio iletişim testi aynı davranışı sınar.
- **Inspector web modu.** Inspector 2.17.0 varsayılan olarak eski protokol dönemini kullanır; bu nedenle yalnızca güncel protokolü destekleyen sunuculara karşı yapılan geçici CLI çalıştırmaları, şu seçenek `--protocol-era modern` aktarılmadıkça reddedilir. Mevcut `npm run inspector` betikler ve README'ler değiştirilmedi; kullanıcılar kullanıcı arayüzünde güncel dönemi seçer. Yalnızca gözlem olarak kaydedildi.
- **TypeScript stdio sürüm sabitlemesi.** `serveStdio` bağlantıyı ilk isteğin sürümüne sabitliyor. İlk istek olarak geçersiz bir `protocolVersion` -32022 döndürüyor; ancak geçerli bir ilk isteğin ardından farklı bir sürüm reddedilmiyor. Bu, TypeScript SDK 2.4.0 geçiş notuyla uyumludur ve örnekteki bir kusur değildir.
- **1. katmanda yürütülmedi:** Java, C# ve Rust örnekleri (JDK yok/Maven, .NET SDK veya Rust araç zinciri sağlandı; ayrıca bu kodların hiçbiri değiştirilmedi)ve 1. katmanın dokunmadığı örnek paketleri. Bunları destek eksikliği veya LEGACY durumu olarak yorumlamayın.
- **Depo bağlantı temel durumu (koordinatör tarafından bildirildi).** 8.375 izlenen Markdown dosyası ve yerel hedef olabilecek 36.470 öğe incelendi; satır içi kod kaynaklı 56 yanlış pozitif filtrelendi. Eksik yerel hedefler: İngilizce 0, oluşturulmuş çeviriler 2.413 (örneğin `translations/ar/01-CoreConcepts/README.md:71` -e `./mcp-2026-07-28-release-candidate.md`, ve `translations/ar/02-Security/README.md:492` -e `./mcp-security-best-practices-2025.md`). Bunlar bu çalışmadan önce de vardı ve elle düzenlenemez. Harici HTTP bağlantıları (54.630 örnek) ve parça içeren 973 bağlantı denetlenmedi; bu nedenle depo genelinde "bozuk bağlantı sıfır" iddiasında bulunulmuyor.

### Sınıflandırılmış grep istisnaları

Sıfır eşleşmeli bir grep çıktısı kasıtlı olarak üretilmedi. Korunan geçiş dersinin dışındaki kalan eşleşmeler:
şunlardır:

- Şunun bulunmadığını doğrulayan olumsuz iddialar: `Mcp-Session-Id` yok: `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, ve Java ile Rust testleri.
- `05-AdvancedTopics/tests/test_advanced.py:195`, şunların `ping` ve `logging/setLevel` reddedildiğini doğrulayan.
- Tarihsel veya açıklayıcı `2025-11-25` içindeki metin `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` ve `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lesson-14 `sampling_callback` ve `03-GettingStarted/tests/python/test_sampling.py` 1. katmanda mevcuttu; ikisi de 2. katmanda kaldırıldı.
- Tüm `translations/` elle düzenlenmek yerine yeniden oluşturulan içerik.

### Çevirilerin yeniden oluşturulmasını gerektiren İngilizce dosyalar

Yalnızca Markdown çevrilir. `translations/` değiştirilmedi.

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Markdown dışı değişiklikler (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) ve bu çalışma raporunun yeniden oluşturulması gerekmez.

## 2. katman sonuçları (kaldırma PR'ı)

Tarih: 2026-12-04. Dal `leestott-mcp-invalid-sample-removals`.
Temel: `leestott-migrate-samples-mcp-2026-07-28` üzerinde
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

Şu [kaldırma kayıt defteri](#removal-ledger) gerçekleştirilen her silmeyi ve onun
yerine konanları kaydeder. SDK yükseltmesi, yeni müfredat örneği veya elle çeviri düzenlemesi yok.

### Kaldırmalar için doğrulama kanıtları

Yerel çalışma zamanı: yalıtılmış CPython 3.13.17; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, ve httpx2 **2.16.2**.
Sağlayıcı sürümü tanılama amacıyla kullanılan bir yedektir; deponun
OpenAI 3.61.0 sabitlemesi değildir; aşağıdaki sınırlamaya bakın. Hiçbir manifest daha eski sürüme düşürülmedi.
Node 26.14.0, önbellekteki Inspector 2.17.0 başlatıcısını doğrudan çalıştırıyor;
`MCP_CATALOG_PATH` kullanıcının ana dizini yerine oturum kapsamındaki yapıtlarla sınırlandırılmıştır.
Aksi belirtilmedikçe aşağıdaki tüm komutlar depo kök dizininden çalıştırılır.

| Kontrol | Komut veya kanıt | Sonuç |
| --- | --- | --- |
| Hedefli devam/kimlik doğrulama gerilemeleri | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 4,20 saniyede 11 başarılı; uyarı yok |
| Korunan Module 03 Python paketi | Aynı uyarı bayraklarıyla `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 39,72 saniyede 47 başarılı; gerçek SDK stdio/HTTP, doğrudan sağlayıcı sınırı taklit edildi, uyarı yok |
| Toplama, bağımlılıklar, sözdizimi | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 47 toplandı; bozuk gereksinim yok; çıkış kodu 0 |
| Paket seçimi ve kayıt defteri | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 başarılı; çalıştırılabilir 30 paket kökü seçildi; kullanımdan kaldırılmış örnek kökü yok |
| Mevcut MRTR değişiminin korunması | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Çıkış kodu 0; `Protocol: 2026-07-28 complete`, yedi araç, kaynak/istem sonuçları, `beginner brief about weather`, üç gözlem |
| Inspector, yalnızca testlerde kullanılan fikstür | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; şununla tekrarlayın: `--method tools/call --tool-name list_records` | Listeler `record` ve `list_records`; boş bir liste döndürür, `isError: false`; çıkış kodu 0 |
| Inspector, korunan MRTR sunucusu | Aynı `tools/list` komutla `05-AdvancedTopics/samples/advanced_server.py` | Güncel yedi araç; çıkış kodu 0. Etkileşimli elicitation, bu CLI çağrısında değil SDK istemci/testlerinde denendi |
| Tüm İngilizce yerel bağlantılar ve çapalar | Salt okunur `md_link_audit.py --english` 1. katman oturumundan; JSON raporu bu oturumda | 177 İngilizce Markdown dosyası, 1.696 yerel bağlantı, eksik hedef yok, hatalı parça yok; 1.061 harici bağlantı alınmadı |
| Depo genelindeki yerel hedefler | Koordinatörün satır içi/silme işlemleri aşamalandırıldıktan sonraki PowerShell başvuru denetimi | 8.372 Markdown dosyası, 36.370 yerel hedef adayı, İngilizce 0 eksik; oluşturulmuş çevirilerde 2.468 eksik |
| Korunan dosyalar ve silmeler | `git diff --cached --exit-code` çeviriler, çevrilmiş görseller, değişiklikleri açıklayan ders ve her iki Module 05 değiştirme dersi için; silinen tüm yolların dosya sistemi varlık denetimleri | Korunan içerik değişmedi; silinen hedefler mevcut değil |

Korunan kapsam: ara `input_required` ve tamamlanan sonuçlar, keşif,
önbellek ipuçları, desteklenmeyen sürüm hataları, eksik elicitation özelliği,
kurcalanmış/süresi dolmuş durum, değişen bağımsız değişkenler, yanlış araçla yeniden kullanım, kimliği doğrulanmış
konu bağlaması, kabul edilen/reddedilen/iptal edilmiş girdi ve aynı yanıtın yeniden oynatılması.
Ham yetkilendirme yeniden denemelerinde artık yeni JSON-RPC kimlikleri kullanılıyor. Mevcut olumsuz
kaldırılan başlıklara ilişkin iletişim iddiaları/yöntemleri korunuyor.

### Kaldırmalara ilişkin kalan sınırlamalar

- **Markdown lint temiz değil.** Varsayılan `markdownlint-cli2` on
  değiştirilmiş Markdown dosyasında 1. katman temel durumundaki 747 bulguya karşılık 757 bulgu bildiriyor
  80 sütunluk satır uzunluğu (eklenen satırlarda görülüyor; başlıca) gerekli envanter
  kanıt tablolarında; uzunlukla ilgili olmayan yeni kural ihlali yok./Depo makul satır uzunlukları istiyor, katı bir sınır değil. Mevcut
  biçimlendirme bu kaldırma katmanının parçası olarak yeniden yazılmadı.
  Tam yerel bağımlılık kümesi: DOĞRULANMADI
- **Yapılandırılmış paket proxy'si.** OpenAI'ı yalnızca 3.60.0 sürümüne kadar barındırıyor; bu nedenle değiştirilmemiş
  gereksinimin kurulumu başarısız oluyor. Doğrudan PyPI bağlantısı,
  `openai==3.61.0` adresine TLS el sıkışmasında başarısız oluyor.
  `files.pythonhosted.org`47 testlik çalıştırmada tanılama amacıyla OpenAI 3.60.0 kullanılıyor;
  bu, sağlayıcının tam sabit sürümünü doğrulamıyor. Güvenli olmayan TLS geçersiz kılması,
  paylaşılan makine ayarı değişikliği veya depo sabitlemesi değişikliği yapılmadı.
- **Oluşturulmuş çevirilerin yeniden oluşturulması gerekiyor.** Eksik 2.468 yerel
  hedef; temel durumdaki 2.413 hedefe ek olarak **55 yeni eski bağlantıdan oluşuyor**:
  `translations/<language>/03-GettingStarted/02-client/README.md` hâlâ şuraya bağlantı veriyor:
  -e `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  İngilizce istemci kaynağı artık çalıştırılabilir çözüme işaret ediyor. Yeniden oluşturun
  55 karşılığın tamamını; elle düzenlemek veya geçersiz bir kod geçici çözümünü korumak yerine.
- **Bağlantı kapsamı.** Depo genelindeki regex denetimi, 54.491
  harici bağlantı adayını almaz veya parça içeren 981 adayı doğrulamaz.
  Ayrı İngilizce denetimi yerel Markdown parçalarını doğrular; tüm
  çevrilmiş çapaları veya bütünüyle işlenmiş bir siteyi değil. Aday sayıları,
  satır içi kod kaynaklı yanlış pozitifler daha önce filtrelendiği için
  ilk denetimden farklıdır. Bu, bozuk İngilizce yerel başvuruların sıfır olduğu anlamına gelir; depo genelinde sıfır olduğu anlamına gelmez.
- **Değiştirilmeyen örnek çalışma zamanları.** Rust, Java ve C# yerel olarak çalıştırılmadı;
  ilgili SDK'lar kurulu değil ve kaynak kodları değiştirilmedi.
  Canlı sağlayıcı çağrıları ve bulut yetkilendirmesi, kimlik bilgileri olmadan **DOĞRULANMADI** olmaya devam ediyor. Yeni fikstür yalnızca test içindir; dağıtılabilir yeni bir ders değildir.
  .
- **Sıfır grep sonucu olduğu özellikle iddia edilmiyor.** Kaldırılan özelliklere ait sözcükler
  negatif testlerde, geçmiş kayıtlarında, kullanımdan kaldırma açıklamalarında,
  korunan what's-changed dersinde, değişmez çevirilerde ve Apps
  araç adında bulunmaya devam ediyor. Etkin lesson-14 Sampling uygulamaları silindi; adlar
  sıfır sayım sonucu üretmek için gizlenmedi.

### 2. katmanın yeniden oluşturulması için İngilizce kaynaklar

Aşağıda listelenen oluşturulmuş dillerde bu değiştirilmiş İngilizce kaynakları yeniden
oluşturun; çevrilmiş dosyaları elle düzenlemeyin:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

Silinen bu kaynakların eski oluşturulmuş karşılıklarını çeviri iş akışı üzerinden
eşitleyin veya kaldırın:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

Bu çalışma raporunun ve Markdown olmayan fixture/yapılandırmasının/test dosyalarının çeviri yeniden oluşturmasına
ihtiyacı yok. Mevcut oluşturulmuş bağlantılar, iş akışı çalışana kadar eski kalabilir;
bu PR'da düzeltilmiş gibi gösterilmiyorlar.

### Çeviri temizliği isteği: engellendi

Bir takip isteğinde eski çevirilerin silinmesi talep edildi. İzlenen yolların kontrolü
şunu buldu: **gerçekten sahipsiz kalmış 165 çevrilmiş dosya**: yukarıdaki silinmiş üç İngilizce
README yolunun tüm 55 oluşturulmuş dilde karşılıkları var.
Çevrilmiş 55 lesson-14 kök README dosyasının hâlâ İngilizce kaynak dosyası (var;
değiştirme notu)ve eski Rust
bağlantıları içeren 55 istemci dersi de öyle. Bu 110 dosyanın tümüyle silinmesi değil, yeniden oluşturulması gerekiyor.

Belgelenmiş Co-op Translator iş akışı bu dalda bulunmuyor:
`.github/workflows/` yalnızca `samples-ci.yml`içeriyor. Depodaki etkin
iş akışı listesinde de çeviri/temizliği iş akışı yok. Bu nedenle
otomatik temizlik çalıştırılamadı. Oluşturulmuş dosyalar elle düzenlenmedi veya
silme betiği geçici çözümü kullanılmadı. Depo bakımcılarının, 165 sahipsiz dosyayı eşitlemek ve etkilenen kaynakları yeniden oluşturmak için onaylı
çeviri sürecini geri getirmesi gerekiyor; bu PR bunun yapıldığını
iddia etmiyor.

## 3. katman sonuçları (özellik PR'ı)

Tarih: 2026-12-04. Yeni örneklerde ilk destek sürümlerine geri dönmek yerine
mevcut depo hedef sürümleri kullanılıyor. Oluşturulmuş çeviriler düzenlenmedi.

### Durumsuz çekirdek örneği

Python, [03.17](../03-GettingStarted/17-stateless-core/README.md) TypeScript ve C
sunucuları ve SDK istemcileriyle eklendi. Birbirinden bağımsız iki HTTP dinleyicisi# sınırlandırılmış bir süreç içi depoyu paylaşır; üçüncü bir dinleyici istekleri sırayla iletir.
Bu, dinleyiciler arasında tutamaçların paylaşılabildiğini kanıtlar; ayrı süreçlerde kalıcı depolamayı değil.
Tüm dinleyiciler yalnızca loopback üzerinden erişilebilir. Öğretim amaçlı herkese açık kimlik bilgileri gerçek
kimlik doğrulaması değildir ve
sahibini hiçbir zaman sağlamaz. `clientInfo` uygulama

| Uygulama | Yeni sabitlemeler | Derleme/çalıştırma kanıtı | Inspector 2.17.0, modern STDIO |
| --- | --- | --- | --- |
| Python | mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Python 3.13.17 üzerinde beş test geçti; `-W error`; yerel httpx2 sürümü 2.16.2 olduğundan, tam sürüm sabitlemesiyle HTTP doğrulaması **DOĞRULANMADI** | `tools/list` ve `tools/call create_basket` aynı tanılama ortamında geçti |
| TypeScript | modüler istemci/sunucu/core 2.4.0; node adapter 2.1.2; zod 4.6.7; TypeScript 6.0.3 | `npm run build`; Node 26.14.0 üzerinde beş test geçti | `tools/list` ve `tools/call create_basket` geçti |
| C# | ModelContextProtocol / AspNetCore 2.4.0; net10.0 | SDK 10.0.404 derlemesi: sıfır uyarı/hata; beş test geçti | `tools/list` ve `tools/call create_basket` geçti |

Komutlar her dilin README dosyasında bulunuyor. Ortak standart kitaplık test sürücüsü
gerçek SDK uygulamalarını çalıştırır ve gerçek SDK istemcisi HTTP
trafiğini kaydeder. Keşfi, her istekteki meta verileri, eşleşen yönlendirme
başlıklarını, `complete`, özel/sıfır TTL'li araç listesi ipuçlarını, kararlı araç sıralamasını,
desteklenmeyen sürümü (`-32022`), eksik meta verileri (`-32602`), adlandırılmış başlık
uyuşmazlığını (`-32020`), çoğaltmalar arası devamı, yanlış sahibin reddedilmesini, izin verilmeyen
belge anahtarlarını, yinelenen eklemeleri ve yerel HTTP sınırının reddetmesini doğrular.
Yeni STDIO süreçleri, açılış sürümünün reddedilmesini bağımsız olarak sınar.

İnceleme, test kaydedicisinin başlık normalleştirmesi nedeniyle gizlenen bir TypeScript ağ geçidi hatası belirledi.
Doğrudan parçalı istekler düzeltmeden önce HTTP 500 hatasını yeniden üretti.
Ağ geçidi artık gelen `Transfer-Encoding` başlığı
ile birlikte `Content-Length` kaldırıyor ve tamponlanmış gövdesini şununla iletmeden önce `fetch`.
Paylaşılan çoğaltmalar arası test, gerçek parçalı oluşturma ve devam isteklerini
kaydedici olmadan doğrudan üç ağ geçidinin tümüne gönderir.

Yapılandırılmış proxy, httpx2 2.16.2 sürümünde durduğu için Python'ın tam sürüm sabitlemeli geri yüklemesi başarısız oldu.
PyPI'a yapılan güvenli bir yeniden denemede 2.17.0 bulundu, ancak files.pythonhosted.org ile TLS
el sıkışması başarısız oldu. Sürüm sabitlemeleri düşürülmedi ve TLS doğrulaması
devre dışı bırakılmadı. Aşağıda kaydedildiği üzere, tam sürüm sabitlemeli CI daha sonra geçti. Inspector'ın C# kapanış günlükleri
otomatik aboneliğinin iptalini içeriyor; komutlar sıfır çıkış koduyla tamamlanıyor.
Bu bir kullanımdan kaldırma uyarısı veya sınanmış abonelikler dersi değildir.

### Çok turlu örnek

Aynı üç [03.18](../03-GettingStarted/18-multi-round-trip/README.md) dilde, aynı SDK
ve çalışma zamanı sürüm sabitlemeleriyle eklendi. Salt okunur/araç `preview_note` hassas olmayan bir stil tercihini sorar. Python
ve TypeScript açık yeniden denemeler gösterir;/C
ise SDK'nın girdi işleyicisini kullanır. Tüm istemciler bir karar bekler.# Uygulama

| Uygulama | Durum koruması ve yetenek işleme | Derleme/çalıştırma kanıtı | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`, rastgele anahtar, çağıran/isteğine bağlama, on dakikalık TTL; açık form-yeteneği denetimi | ile beş test geçti `-W error`; yerel httpx2 2.16.2 olduğundan tam 2.17.0 doğrulaması **DOĞRULANMADI** | Modern STDIO keşfi ve `tools/list` geçti |
| TypeScript | SDK imzalı kodlayıcı, rastgele anahtar, çağıran/yöntemine bağlama, denetlenmiş araç/konusu, TTL; SDK her yeni girdi isteğinde denetim yapar | Derleme geçti; beş test geçti | Modern STDIO keşfi ve `tools/list` geçti |
| C# | Geçici, süre sınırlı veri koruması; çağıran/yöntemine/aracın/konusuna bağlama; açık yetenek istisnası | Derleme: sıfır uyarı/hata; beş test geçti | Modern STDIO keşfi ve `tools/list` geçti |

Kapsam; ham `input_required` ve `complete` sonuçları, eksik/yalnızca URL içeren
form yeteneğini, yeniden istemde yetenek denetimlerini, kabulü/reddetmeyi/iptali, geçersiz
stili, eksik yanıtı, değiştirilmiş durumu, süre aşımını, farklı çağıran/konusunu ve
salt okunur önizlemenin güvenli biçimde yeniden oynatılmasını içerir. Gerçek SDK istemcileri
STDIO ve HTTP üzerinden sınanır; reddetme/iptal/ve tanınmayan girdi de buna dahildir. Kaydedilen HTTP
trafiği yeni deneme kimliklerini, durumun tam olarak yankılanmasını, değişmeyen bağımsız değişkenleri,
`inputResponses`form yeteneklerini, meta verileri ve yönlendirme başlıklarını kanıtlar.
Inspector çalıştırmaları yalnızca keşfi doğrular; **etkileşimli tamamlamayı** değil.

Python ve C# her araç çağrısında eksik form yeteneğini reddeder. TypeScript
yeni bir girdi isteğini denetler; mevcut bir yanıttan sonra gelen tamamlanmış bir sonuçta
yeniden girdi yeteneği denetimi gerekmez. Hiçbir dil, durum bütünlüğünü
tek kullanımlık olma güvencesi olarak ele almaz. TypeScript belirteçleri şifrelenmez, imzalanır. Tüm anahtarlar
sürece özeldir; üretim kimliği, kalıcı nonce deposu, dağıtılmış
anahtar hizmeti veya harici sağlayıcının sınandığı iddia edilmiyor.

### Kalan eksikler ve doğrulama sınırları

- P1 uygulaması ve birincil dillerdeki eşdeğerlik sağlanmıştır. Python bağımlılıklarının tam
  sürümle çalıştırılması bir yerel ortam engelidir, SDK eksiği değil;
  her iki yeni Python örneği için tam sürüm sabitlemeli Linux CI daha sonra geçti.
  2. katmanın Linux CI'ı mcp 2.3.0'ı ayrıca kurdu ve 47 paylaşılan testi geçti; bunlar
  ([47383895934 çalıştırma numaralı](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  bu yeni örnekler veya httpx2 2.17.0 için kanıt değildir.
- P2 abonelikleri, Tasks, OpenTelemetry yayılımı, gelişmiş JSON Schema
  alıştırmaları, önbellek isabeti yalıtımı ve ek Apps/kimlik doğrulama dillerindeki eşdeğerlik
  ertelendi. Mevcut TypeScript Apps/CIMD örnekleri yinelenmiyor.
  Java 2.2'nin modern istemci genişletmesine ilişkin sınırlaması, ayrıca
  belirlenmiş sürüm notu eksiği olarak kalıyor; desteklenmeyen SDK'lara dair yeni iddialar çıkarılmadı.
- Her iki aile de mevcut örnek CI mekanizmasına kaydedildi. Paylaşılan
  sürücü değişiklikleri altı örneğin tümünü seçer; derse özel testler
  ilgili üç dil varyantını seçer. Seçici paketi 53 testi geçer.
- Sekiz yeni README dosyasının tümü, MD013 devre dışı bırakılmış olarak markdownlint-cli2 0.24.2 denetimini geçer
  çünkü bu depoda katı bir satır uzunluğu sınırı yoktur. Bağımlılıkların
  `node_modules` belgeleri kapsam dışıdır.
- İngilizce yerel hedefler ve başlık parçaları, harici URL'lerden ve oluşturulmuş çevirilerden ayrı denetlenir. Hazırlanan kaynak denetiminde
  185 İngilizce dosya ve 1.748 yerel bağlantı kontrol edildi: eksik hedef ve hatalı
  parça yoktu; 1.087 harici bağlantı getirilmedi. Harici HTTP kullanılabilirliği ve
  oluşturulmuş çevirilerin onarımı burada
  DOĞRULANMADI; **2. katman temizliği** engeli hâlâ geçerlidir. Depo genelinde bozuk bağlantı olmadığı
  iddia edilmiyor.
- İzlenen dosyalardaki tekrarlanan örüntü denetiminde hâlâ geçmişe ait açıklamalar,
  negatif testler, mevcut uyumluluk içeriği ve oluşturulmuş çeviriler bulunuyor.
  Yeni sunucular kaldırılmış işlemleri uygulamıyor; paylaşılan sürücüdeki
  yokluk doğrulamaları kasıtlıdır. Geçmiş envanteri,
  eşleşme sayısını yapay olarak sıfırlamak için silinmedi.

### Güvenlik takibi

Açık sorunların incelemesinde, güvenlik açığı bildiren olağan bir açık sorun bulunmadı.
Dependabot uyarıları 1599/ve 1601, Python'daki `python-dotenv==1.2.1` model-client ve kapsamlandırılmış kimlik doğrulama çözümlerini gösteriyor. Ayrı bir commit, her ikisini de
şunun için yamalanmış ilk sürüm olan 1.2.2'ye sabitliyor:
GHSA-mf9w-mj56-hr94
[CVE-2026-28684 / Altı odaklanmış model-client ve](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
kimlik doğrulama testi, uyarılar hata sayılacak şekilde geçti./Bu örnekler dotenv dosyalarını yükler; uyarıda belirtilen, etkilenen yeniden yazma API'lerinin
kullanıldığı bulunmadığından örneklerin açıklardan etkilenebilir olduğu iddia edilmiyor.
Canlı GitHub denetimleri, 1599

ve 1601'in bu düzeltme varsayılan/dala ulaşana ve yeniden taranana kadar hâlâ açık olduğunu bildiriyor. 1602
ve 1603 numaralı uyarılar lesson-14'ün/kaldırılması main'e ulaştıktan sonra düzeltildi; 1310 zaten düzeltilmişti. Hiçbir uyarı elle kapatılmadı.
Son npm geri yüklemesi ayrıca iki geçişli

güvenlik uyarısını `cross-spawn` her iki yeni TypeScript kilit dosyasında ortaya çıkardı: kritik
GHSA-ghv9-86vm-4v8m
[ve yüksek önem dereceli](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
GHSA-m6qr-m48x-3xhh [Her ikisi de çözümlenen 7.0.6 sürümünü etkiliyor ve 7.1.0'da yamalanmış. Örnek istemciler](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
keyfî komutları kabul etmek yerine sabitlenmiş yürütülebilir dosyaları başlatır; bağımlılık bulgusu, örneğin istismar edildiğinin gösterildiği anlamına
gelmez.
Yapılandırılmış npm yansısında 7.1.0 yok ve doğrudan npm kayıt defterine TLS bağlantısı başarısız oldu.

Mevcut lesson-3.05 geleneğine uygun olarak, her iki yeni bildirim de artık
değişmez commit'teki yukarı akış 7.1.0 sürüm arşiviyle
`cross-spawn` geçersiz kılınıyor. Açıklamalı sürüm etiketi
`515dc55a97592a3d96745b8ed47d084baff00f1f`GitHub üzerinden kontrol edildi; etiketi GPG ile doğrulanmış değil. npm kilit girdilerini ve
SHA-512 bütünlük değerlerini oluşturdu ve
arşivi doğruladı. `npm ci` Her örnekte yalnızca 7.1.0 raporlanıyor. Her iki derleme ve TypeScript'in on testinin tümü `npm ls cross-spawn`
yeniden geçti. MCP SDK sürüm sabitlemeleri değişmedi.
Daha sonraki bir

denetim, yapılandırılmış denetim proxy'sinde HTTP 429 hatasıyla `npm audit --json` başarısız oldu. Bu hız sınırına ulaşıldıktan sonra ikinci örneğin yinelenen denetimi
yapılmadı. Bu nedenle güncel tam npm denetimi
DOĞRULANMADI; **sıfır güvenlik açığı olduğu**, iddia edilmiyor. Belirli iki uyarı aralığı ve yamalanmış yukarı akış sürümü
GitHub üzerinden bağımsız olarak doğrulandı.
Özellik PR'ı açıldıktan sonraki CI kanıtı

### 47389520063 çalıştırması

[ayrı cross-spawn takibinden önceki revizyonda](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
başarıyla tamamlandı. Altı yeni örnek işinin tümü geçti. `271314b463f09e460101b68ab10130c1373491f5`,
Python durumsuz örnek işi
kurdu `145239511138` ve geçti: `httpx2==2.17.0` 5.978 saniyede beş test; MRTR işi
aynı tam sürüm sabitlemesini kurdu ve `145239511018` 9.536 saniyede beş test
geçti. Böylece bu değişmemiş Python kaynaklarının tam sürümle çalıştırılması doğrulanıyor; yerel yansı sınırlaması
gizlenmiyor.
Paylaşılan Python işi `145239515462` dotenv 1.2.2'yi kurdu ve 47 testi geçti.
Yalnızca bağımlılıkları etkileyen sonraki TypeScript değişiklikleri yerel olarak yeniden derlendi ve test edildi;
bu önceki CI çalıştırması, son kilit dosyaları için kanıt değildir.

### 3. katmanın yeniden oluşturulması için İngilizce kaynaklar

- `README.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/17-stateless-core/README.md`
- `03-GettingStarted/17-stateless-core/solution/python/README.md`
- `03-GettingStarted/17-stateless-core/solution/typescript/README.md`
- `03-GettingStarted/17-stateless-core/solution/dotnet/README.md`
- `03-GettingStarted/18-multi-round-trip/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/python/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/typescript/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/dotnet/README.md`
- `study_guide.md`
- `changelog.md`

Çalışma raporu ve kod/yapılandırma/test dosyalarının çevrilmesi gerekmez.
Kaldırma katmanı PR 1353 ile zaten birleştirildi; özellik PR'ı main dalını hedefliyor
yeniden taban oluşturmadan veya bu silmeleri yeniden eklemeden.

## PR'ların ayrılması ve çevirilerin yeniden oluşturulması

1. `chore(samples): migrate to MCP spec 2026-07-28`: bu envanter, kalan
   taşıma işlemleri, bağımlı testler/belgeler ve gerçek doğrulama kanıtları.
2. `chore(content): remove samples invalid under MCP 2026-07-28`: onaylanmış kapsam
   kaldırmalar, değiştirme notları, bağlantılar ve test paketi kayıtları; gerekçeleri belirtin.
3. `feat(samples): add MCP 2026-07-28 samples`: önce P1 örnekleri, her biri için bir commit
   yeni örnek, çalıştırılabilir dil eşliği, ardından yalnızca desteklenen ve doğrulanan durumlarda P2.

Her PR ilgili tabloları, gerçek sürüm değişikliklerini (şunlar
sabitlenmiş sürümler zaten eşleşiyorsa “yok” ifadesi de), yürütme kanıtlarını, çözülmemiş eksikleri ve
çevirilerin yeniden oluşturulmasını gerektiren İngilizce dosyaların tam listesini içermelidir.
Sonraki PR'lar önceki katmana bağlıdır;
kaldırma katmanı incelenmeden yeni içerikleri birleştirmeyin. Hiçbir PR'ı otomatik olarak birleştirmeyin.

Katman 1'in gerçek İngilizce kaynak listesi şu başlık altında:
[Katman 1 sonuçları](#english-files-needing-translation-regeneration); Katman 2'nin
listesi şu başlık altında: [Katman 2 sonuçları](#english-sources-for-layer-2-regeneration).
Katman 3 kendi `git diff --name-only` listesini eklemelidir. Eşleşen oluşturulmuş
diller şunlardır: ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

Bu anlık görüntüden önceki İngilizce taşıma işlemleri için de çevirileri yeniden oluşturmak gerekebilir:
Eşleşen 2.896 çeviride hâlâ protokol terminolojisi bulunuyor. Bu sayı,
bir envanter uyarısıdır; bu çevirilerin tümünün yanlış olduğunun kanıtı değildir.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->