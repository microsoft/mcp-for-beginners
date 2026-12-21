# Üretim açığı özeti: uygulama raporu

Bu dersin hedefi [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Rapor tarihi:** 2026-12-05.
**Özet:** "Yeni Başlayanlar İçin MCP: mevcut kursun üretime geçişte eksik kaldığı noktalar",
şu tarihte `063e064` kararlı 2026-07-28 revizyonuna göre denetlendi.
**Dal tabanı:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Kapsam:** 00–12 modüllerindeki, kök belgelerdeki ve CI'daki İngilizce kaynaklar. Şu konumların altındaki hiçbir dosya
`translations/` veya `translated_images/` düzenlenmedi.

> [!NOTE]
> Bu rapor, açık kalan boşluklara ilişkin ifadelerin yerine geçer:
> [2026-07-28 geçiş envanteri](mcp-2026-07-28-migration.md) iki kaynağın
> farklılaştığı yerlerde. Bu envanter, tarihli denetim geçmişi olarak değiştirilmeden korunur.

## Sonuçlar nasıl okunmalı

**Eksik istemci/sunucu kapısı artık uygulanmış durumda.** Planın uzlaştırılması
5 Aralık'ta yapılan incelemede, ilk kapının yalnızca sunucuları sınadığı belirlendi. Sonraki çalışma
gerekli 32 üst akış istemci senaryosunun tümünü ve bir negatif istemciyi ekler;
kanıtlar korunmuştur. Matrisin 36 satırı, aşağıdaki öğretim/fikstürü
ölçütlerine göre OK durumundadır; ancak bu, üretime hazır olunduğunun belgesi değildir. Beş kanonik
sunucu hatası giderildi; **29 hata ise açıkça
ders kapsamına alınmamış olarak temel çizgiye işlendi**.

- **Test edildi** demektir: depoya alınmış bir test davranışı sınar ve aşağıdaki
  ortamda başarılı olur.
- **Öğretiliyor** demektir: derste kural açıklanır ancak kurs örneklerinde bunun için
  çalıştırılabilir bir yüzey yoktur. Nedeni belirtilir.
- **DOĞRULANMADI** demektir: nedeni belirtilerek çalıştırılmamış bir denetim.
- Boşluk matrisindeki OK durumu, özette önerilen eylemin
  gerçekleştirildiği ve fikstürünün ya da testinin geçtiği anlamına gelir. Kurstaki her
  uygulamanın onaylandığı anlamına gelmez.

## Ortam

| Araç | Kullanılan sürüm | Depo hedefi |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (derleme makinesinde mevcut değil; tam yama için DOĞRULANMADI) |
| `mcp` (Python SDK'sı) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Üst akış uyumluluğu | `@modelcontextprotocol/conformance@0.2.0-alpha.12` şu sürümde `c37eec8` | Bkz. [uyumluluk sabitlemesi](#open-decisions-and-defaults) |

Tüm yerel çalıştırmalar Windows 11'de yapıldı. Paket geri yüklemelerinde dahili bir yansıtma sunucusu kullanıldığından,
genel npm veya PyPI geri yüklemesi DOĞRULANMADI.

Yukarıdaki yerel ortam,
[gözlemlenen GitHub Actions çalıştırmalarından](#observed-github-actions)farklıdır. Bu
[tarihli uzak gözlemler](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
aynı Python istemcisini kullandı; kimlik bilgisi ya da araç çağrısı kullanılmadı.

## Bölüm 10'un yeniden üretimi

| Komut | Sonuç |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 test OK; localhost/127.0.0.1 Origin kabulü ve harici Origin'in reddedilmesi dahil |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 test OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 başarılı |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 başarılı |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 başarılı |

Beş komutun tümü, uzak gözlem değişikliklerinden sonra 5 Aralık'ta yeniden çalıştırıldı.
Döngüsel bağlantı Origin değişikliğinden sonra 3.17 protokol testleri ve her iki üst akış
sunucu çalıştırması yeniden yapıldı: ders sunucusunda 29 bilinen, 0 beklenmeyen ve 0 eski
temel çizgi denetimi var; referans fikstürü ise temel çizgi olmaksızın gerekli 37 senaryonun tümünü geçiyor.
Genişletilmiş geçiş paketi ayrıca **25 test,
21 alt test**; başarılı oldu; beş gözlem testi yalnızca döngüsel bağlantı veya dondurulmuş çerçeveler kullanıyor.

3.18 HTTP hazırlık yoklaması artık ilk soğuk çalıştırmada zaman aşımına uğramıyor. Düzeltme
şurada [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
yer alıyor; hiçbir doğrulama koşulu gevşetilmedi.

### Örnek CI ve dil paketleri

Örnek çalıştırıcı [`samples_ci.py`](../../../.github/scripts/samples_ci.py); şu bileşen tarafından yönlendiriliyor
tarafından [`samples.json`](../../../.github/samples.json). Kendi birim testleri başarılı (55 OK;
uzak yakalama değiştiğinde çevrimdışı geçiş paketinin seçilmesi de dahil).
Bunlar paket bazındaki sonuçlardır; kurs genelinde geçme oranı değildir.

| Ekosistem | Sonuç | Çalıştırılmadı ve nedeni |
| --- | --- | --- |
| npm (TypeScript) | Başarılı | Yok |
| pip (Python) | Başarılı | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` DOĞRULANMADI (AI Toolkit ana bilgisayarını gerektiriyor). Modül 05'in paket komutu başarılı (33 başarılı); ancak yansıtma sunucusu geride kaldığından CI kurulumu DOĞRULANMADI `openai==3.61.0`, üst akıştaki bir Dependabot sabitlemesi |
| NuGet (.NET) | Başarılı | Yok |
| Maven (Java) | Başarılı | Yok |
| Cargo (Rust) | Başarılı | `03-llm-client` ve `06-http-streaming` HTTP sunucusu için C derleyicisi gerekiyor `ring`/`aws-lc-sys`; bu makinede DOĞRULANMADI |
| Üst akış uyumluluğu | Sonraki yerel çalıştırmalar: gerekli 32 istemci senaryosunun tümü başarılı (402 denetim); gerekli 37 fikstür-sunucu senaryosunun tümü başarılı; her iki negatif kontrol de beklendiği gibi başarısız; kanonik sunucuda 29 bilinen, 0 beklenmeyen ve 0 eski hata | Daha önceki GitHub Actions çalıştırmaları şu tarihte `def2bac38` yalnızca sunucuları ve 34 kanonik hatayı kapsıyordu; sonraki çalışmayı doğrulamaz |

Çıplak bir `pytest` ile `05-AdvancedTopics` laboratuvar klasörlerini toplamak için kullanılırdı
özyinelemeli olarak; burada `client.py` ve `server.py` adları çakışıyor.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) şimdi kapsamı sınırlıyor
modül paketine; böylece CI komutuyla eşleşiyor. Laboratuvarların kendi
`unittest` komutları var.

### Gözlemlenen GitHub Actions

Şu [uyumluluk çalıştırması](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
başarıyla tamamlandı **2026-12-05 01:58:02 UTC** için
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. Günlüklerde şunlar görülüyor:

- Kanonik sunucu: temel çizgide bilinen 34 hata, 0 beklenmeyen, 0 eski.
- Fikstür sunucusu: gerekli denetimlerde başarısızlık yok.
- Negatif fikstür: tam olarak beklenen üç sürüm denetiminde çıkış kodu 1.

Aynı revizyona ait [örnek CI çalıştırması](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
başarıyla tamamlandı **2026-12-05 02:08:12 UTC**:
tüm **58 iş** başarılı oldu (seçim ve 57 örnek iş). Buna şunlar dahildir:
TypeScript kimlik doğrulama testleri, wire sürücüleri, Python/.NET sözleşmeleri ve Java/paketleri.
İş akışı şu tarihte çalıştı `ubuntu-24.04`; yeni çevrimdışı uzak gözlem testleri dahil beş ders 3.20 dil işi
başarılı oldu. Bunlar iş akışındaki işlerin
sonuçlarıdır; kurs genelindeki test senaryosu geçme oranı değildir.

Bu çalıştırmalar, şu konumdaki önceki kanıtların yerine geçer `da9ffd081`, rapordaki
eski bekleyen Linux doğrulaması uyarısı dahil. Yalnızca belirtilen revizyonu doğrularlar;
kuyruğa alınmış bir iş veya eski bir revizyonun başarısı daha yeni bir commit'i doğrulamaz.

### Uyumluluk takibi, 5 Aralık

Yeni [istemci kapısının](../.github/conformance/README.md#sdk-client-and-negative-client)
hata temel çizgisi yoktur. Gerekli 32 senaryonun tümü,
verenin negatif durumları, kapsam yükseltme, meta veriler, başlık yansıtma ve MRTR dahil, başarılıdır.
Yedi ek bilgilendirme senaryosu bu sürücü tarafından açıkça desteklenmiyor; bunların
üst akış hataları ayrı olarak korunmuştur.

Eksik meta verili istemci yalnızca şu durumda başarısız olur:
`request-metadata:sep-2575-client-populates-meta`. Yedi çalıştırıcı testi; eksik sonuçları, beklenmeyen başarıları ve yanlış hataları kapsar.
İki gerçek ağ geçidi testi, düzeltilmiş abonelik akışını ve kimlik meta verilerini
kapsar. §10'daki beş komutun tümü, değişikliklerden sonra kaydedilen geçme sayılarını korur.
değişikliklerden sonra da kaydedilmiş geçme sayılarını korur.

Kanonik temel çizgi, arabelleğe alınmış listen
yanıtlarının düzeltilmesi, çoğaltıcı sürüm meta verilerinin eklenmesi ve 3.17 HTTP dil bağlantı noktalarında
yalnızca döngüsel bağlantı Origin'lerine izin verilmesi sonucunda 34'ten 29'a indi.
Kalan her kayıt şu şekilde etiketlenmiştir: `not implemented in lesson scope`;
iki araçlı sepet örneği bu üst akış fikstür yeteneklerini sunmuyor.
Ayrıca, tam referans fikstürü gerekli 37 sunucu senaryosunun tümünü temel çizgi olmaksızın geçiyor.
Bu fikstür sonucu, ders örneğinin onaylandığı anlamına gelmez.

Sabitlenmiş `json-schema-ref-no-deref` istemci sahte nesnesi, açıkça
seçilmiş daha eski bir yaşam döngüsünü gerektirir. Başarısı güvenli `$ref` işlemeyi kanıtlar; Temmuz wire
desteğini değil. Sürücü bu istisnayı diğer wire kanıtlarının yanında kaydeder.

## Güncellenmiş boşluk matrisi

Her satırda özetin ilgili alana ilişkin ifadesi korunur. Özetteki satır numaraları
denetlenen commit'e aittir.

| Belirtim alanı | Önce | Şimdi | Kanıt | Kalan durum veya engel |
| --- | --- | --- | --- | --- |
| Modern istek zarfı ve sürüm hataları | OK | OK | Açıklamalı zarf [ilk sunucu](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) denetimleriyle `-32022` birlikte `supported`/`requested` | Yok |
| İstemci önce keşif yapmak zorunda mı? | YANLIŞ | OK | [Inspector](../03-GettingStarted/13-mcp-inspector/README.md) artık "bu istemci önce keşif yapar" diyor ve ilk iki geçerli isteği gösteriyor; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) gönderiyor `tools/list` beş dilde ilk modern istek olarak | Yok |
| Kimlik alanları ve kimlik doğrulama | TUTARSIZ | OK | [Security](../02-Security/README.md) ve [Core Concepts](../01-CoreConcepts/README.md) aynı fikirde: kimlik bir SHOULD'dur ve örneklerde kullanılan bir kuraldır. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Yok |
| Stdio uyumluluğu ve geri dönüş | YÜZEYSEL | OK | Dondurulmuş eşler [ders 3.20'de](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (uzak gözlem güvenlik önlemleri dahil 25 test) ve TypeScript, C#, Rust ve Java bağlantı noktaları. İzin hataları geri dönüşten ayrı tutulur | Uzak gözlemler, barındırılan Temmuz desteğini doğrulamaz |
| Oturum yok; tanıtıcıları sunucu verir | OK | OK | "Talep bileti" ifadesi [3.17](../03-GettingStarted/17-stateless-core/README.md); A çağrısının tanıtıcısı B çağrısına reddediliyor [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Yok |
| Gerekli HTTP başlıkları ve eski GET | OK | OK | Negatif başlık durumları yeniden kullanıldı [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), şunlar dahil `test_tools_list_without_mcp_name_passes` | Yok |
| Özel parametre yansıtma ve ağ geçidi politikası | YÜZEYSEL | OK | [Ağ geçidi laboratuvarı](../05-AdvancedTopics/mcp-gateway-policy/README.md): gizli olmayan, açıklamalı `region`, geçerli/geçersiz açıklamalar, gövde uyuşmazlığı; Python (44 test) ve [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | İsteğe bağlı APIM politikası canlı bir ağ geçidine uygulanmıyor (DOĞRULANMADI; ücretli kaynak yok) |
| Bırakılan SSE yanıtı, yeniden denemeler | YÜZEYSEL | OK | Ağ geçidi bırakılan yanıt testleri (yeni bir istek kimliği yazma işlemini tekrarlamaz); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [gerçek zamanlı izler](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Gerçek zamanlı izler bellek içi aktarımları kullanıyor |
| Abonelikler ve istek bildirimleri | YÜZEYSEL | OK | [Ders 3.19](../03-GettingStarted/19-subscriptions/README.md): onay, filtre, abonelik kimliği, bağlantıyı kesip yeniden dinleme, `test_graceful_close_then_relisten_and_refetch`; [wire kaydedici](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | yalnızca Python |
| Önbellek alanları ve kararlı araç sıralaması | OK | OK | 3.17 denetimleri; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Yok |
| Özel önbellek, sayfalama, istem önbelleği ekonomisi | YÜZEYSEL | OK | [Önbellekleme laboratuvarı](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: soğuk/sıcak/süresi dolmuş sayımlar, farklı imleçler, çağıran değişimi, bir `listChanged` geçersizleştirme; MRTR hiçbir zaman önbelleğe alınmaz; istem öneki kararlılığı ayrıca ölçülür); [TypeScript bağlantı noktası](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | İstem öneki kararlılığı, sağlayıcı önbellek isabetleriyle değil bayt cinsinden ölçülür. |
| Kaynak ve ayrılmış hatalar | Tamam | Tamam | Hata hızlı başvuru tablosu [2026-07-28 kılavuzunda](../01-CoreConcepts/mcp-2026-07-28.md) şunları kapsar: `-32021`eski sunucu `-32002` ve ayrılmış aralık | Yok |
| Kaldırılan yöntemler ve kullanımdan kaldırılan Logging | Tamam | Tamam | Başvuru kartındaki günlük düzeyi notu; `ping` ve `logging/setLevel` return `404` ile `-32601` içinde [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Yok |
| MCP geçişinde iz yayılımı | YÜZEYSEL | Tamam | W3C `traceparent`/`tracestate`/`baggage` ağ geçidi testlerindeki iddialar; iki süreç arasındaki korelasyonlu izler [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Dışa aktarıcı arka ucu çalıştırılmıyor |
| MRTR ve `resultType` | Tamam | Tamam | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) bilinmeyen bir değeri reddeder ve “yok, tamamı anlamına gelir” kuralını önceki eşlerle sınırlar | Yok |
| URL modu aracılığıyla bilgi isteme | YÜZEYSEL | Tamam | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): tam hedef, onay, önceden getirme yok, çerçevelerde gizli bilgi yok, sonuç için yeniden deneme, `elicitation/complete`; Java eşliği [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Tarayıcı başlatılmaz; hedef, döngü geri beslemeli bir fikstürdür |
| Kökler/Uyumluluk kavramları olarak örnekleme | Tamam | Tamam | [3.14](../03-GettingStarted/14-sampling/README.md) URL'sini ve yönlendirmesini korur; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) açık argümanları öne çıkarır; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) “Bir modeli doğrudan çağır”dır | Yok |
| Genel uzantı müzakeresi | YÜZEYSEL | Tamam | Uzantıyla ve uzantı olmadan aynı istek [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) ve [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); EMA'nın desteklememe geri dönüşü | Yok |
| Uzantı sürüm politikası | GÜNCEL DEĞİL | Tamam | Deneysel, Beta ve Kararlı; paket, kablo ve ana bilgisayar desteği [2026-07-28 kılavuzunda](../01-CoreConcepts/mcp-2026-07-28.md) | Yok |
| Eşzamansız Görevler | YÜZEYSEL | Tamam | [Görevler laboratuvarı](../05-AdvancedTopics/mcp-tasks/README.md): isteğe bağlı katılım, anında işlem ve görev, yeniden başlatma, aralıklı bekleme eklenmiş yoklama, `tasks/update`, sonlandırıcı sonuç, iptal niyeti, yanlış çağıran; Python (21 test) ve C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Görevler belirtimi şu tarihte sabitlendi: `ext-tasks@cc9aaac`; TypeScript veya Rust Görevler laboratuvarı yok |
| MCP Uygulamaları | Tamam | Tamam | Kullanıcı arayüzü olmayan ana bilgisayar karşılaştırması [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Yok |
| Kurumsal yönetilen kimlik doğrulama ve M2M uzantısı | EKSİK | Tamam | [Kurumsal isteğe bağlı çalışma](../05-AdvancedTopics/mcp-enterprise-auth/README.md): yedi HTTP dökümü, Python (33 test) ve TypeScript (13); birbirinden farklı üç hedef kitle, yanlış hedef kitleyi reddetme ve desteklememe geri dönüşü | Yalnızca yerel verenler: gerçek Entra ve Okta, SAML iddiaları ve fikstürün `server/discover` DOĞRULANMADI |
| Beceriler, Sunucu Kartları, Olaylar | EKSİK | Tamam | [Karşılaştırma sayfası](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) aşama ve tarihle birlikte; tek bir sınırlandırılmış isteğe bağlı çalışma [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 test); kart ve beceri denetimleri [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Beceriler yalnızca ana bilgisayar tarafında test edilir |
| OAuth, kaynak meta verileri, CIMD/DCR | Tamam | Tamam | Kayıt sırası şurada belirtilmiştir: [Güvenlik](../02-Security/README.md); DCR geri dönüş testi korunmuştur | Yok |
| RFC 9207 karışıklık denetimleri | Tamam | Tamam | Ders, şu `flow.test.ts` durumu ele alır ve üç vereni adlandırır | Yok |
| Kapsamlar ve ek kimlik doğrulama | YÜZEYSEL | Tamam | Kapsamların birleşimi, sınırlandırılmış yeniden denemeler, mevcut erişimi koruyan ret: ağ geçidi ek kimlik doğrulama testleri | PKCE tarayıcı akışı yok (DOĞRULANMADI) |
| Yenileme belirteçleri ve yola dayalı veren keşfi | YÜZEYSEL | Tamam | Kurumsal testlerde yola dayalı veren keşif sırası ve reddedilmiş yenileme belirteci; ikisi de erişimi genişletmez | Yok |
| Belirteç aktarımı, vekil, SSRF, tanıtıcı hırsızlığı | Tamam | Tamam | Modern uç noktalar için “Durum tanıtıcısının ele geçirilmesi” [Güvenlik](../02-Security/README.md) | Yok |
| Araç zehirleme, araca enjekte edilen çıktı, tedarik zinciri | YÜZEYSEL | Tamam | Çevrimdışı geçit [keşfet-güven](../06-CommunityContributions/discover-vs-trust/README.md): değiştirilmiş açıklama yeni onay gerektirir, çıktı veri olarak kalır; araç tasarımı denetimleri | Yok |
| Kayıt defteri/keşfi/yayımlama | YÜZEYSEL | Tamam | Yerel `server.json` sabitlenmiş bir şemaya göre doğrulandı; paket kimliği ve ad alanı uzlaştırıldı; herkese açık gönderim yok | Yok |
| Inspector, sözleşmeler ve regresyon | YÜZEYSEL | Tamam | [`conformance.yml`](../../../.github/workflows/conformance.yml) artık her iki rol için 32 zorunlu SDK istemci senaryosu ve 37 zorunlu fikstür sunucusu senaryosu, saklanan kablo kayıtları ve tam hata durumlarını sınayan negatif denetimler içeriyor; [izleme sonuçları](#conformance-follow-up-december-5) | Kanoni̇k sunucu, şu etiketli 29 denetimi koruyor: `not implemented in lesson scope`; fikstürün temiz sonucu sunucuyu belgelendirmez. Bir yukarı akış istemci taklidi açıkça eski sürümdür; yedi bilgilendirme senaryosu bu sürücü tarafından desteklenmiyor. Inspector 2.17.0 DOĞRULANMADI |
| Ölçek büyütme, sunucusuz mimari ve maliyet/gecikme | YÜZEYSEL | Tamam | [İki çoğaltmalı laboratuvar](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): ayrı süreçler, paylaşılan depo, yeniden kullanılan çoğaltma, gecikme ve korelasyonlu izler (7 test) | ACA dağıtımı isteğe bağlı bir çalışmadır; yürütülmedi (DOĞRULANMADI; ücretli) |
| Araç tasarımı ve yapılandırılmış sonuçlar | YÜZEYSEL | Tamam | [Araç tasarımı](../08-BestPractices/tool-design/README.md) (37 test): dizi ve skaler çıktılar, şema hatası, sınırlandırılmış birleştirme, yalnızca yerel `$ref` | Model araç seçimi canlı model yerine deterministik bir taklit kullanır |
| Boş sayfalama imleci | Tamam | Tamam | Boş ve atlanmış imleçler [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Yok |
| Diller arası geçiş | TUTARSIZ | Tamam | Bir [paylaşılan kablo dökümü](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [kart](../../../03-GettingStarted/20-migrate-legacy-peer/cards) dil başına; [özellik matrisi](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) şunlarla [tarihli Learn kayıtları](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) ve beklenen, desteklenmeyen modern bir yoklama | Go ve Ruby yalnızca başvuru notlarıdır; Foundry tarafından barındırılan sürümler DOĞRULANMADI |
| Katkıda bulunanlara yönelik kılavuz ve kanıtların güncelliği | GÜNCEL DEĞİL | Tamam | [AGENTS.md](../AGENTS.md) 00–12'yi, C'nin# 2.4.1 satırını ve açık bir geçersiz kılma kuralını kullanır | Yok |

## Normatif kontrol listesinin kapsamı

| Kontrol listesi öğesi | Ders | Test | Sonuç |
| --- | --- | --- | --- |
| M1 Oturum yok; tanıtıcılar yetkilendirme sağlamaz | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Güvenlik](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (B çağıranı, A çağıranının tanıtıcısı için reddedildi); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Test edildi |
| M2 Başlatma yok; istek başına `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [ilk sunucu](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Test edildi |
| M3 `server/discover`; stdio yoklama kuralları | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) ve bağlantı noktaları | Test edildi |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Test edildi (Python) |
| M5 Yok `ping`/`logging/setLevel`; istek başına `logLevel` | [2026-07-28 kılavuzu](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Test edildi |
| M6 Görevler isteğe bağlı katılım; al/güncelle/iptal | [Görevler laboratuvarı](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Test edildi |
| M7 MRTR `input_required`, yeni kimlik, opak ve bağlı durum | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Test edildi |
| M8 `resultType`; bilinmeyen reddedilir; yok değeri yalnızca eski eşler için geçerlidir | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Test edildi |
| M9 SSE devam ettirme yok; yeni kimlik; uygulama düzeyinde yeniden oynatma güvenliği | [Ağ geçidi laboratuvarı](../05-AdvancedTopics/mcp-gateway-policy/README.md), [yan bileşenleri](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Test edildi |
| m1 Uzantı müzakeresi | [Görevler laboratuvarı](../05-AdvancedTopics/mcp-tasks/README.md), [Beta isteğe bağlı çalışma](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Test edildi |
| m2 W3C iz anahtarları `_meta` | [Ağ geçidi laboratuvarı](../05-AdvancedTopics/mcp-gateway-policy/README.md), [iki çoğaltma](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Test edildi |
| m3 Deterministik `tools/list` sıralama | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Test edildi |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; kimlik bilgileri değil | [Ağ geçidi laboratuvarı](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Test edildi |
| m5 `ttlMs`/`cacheScope`; özel önbellekler; TTL yoklama değildir | [Önbelleğe alma laboratuvarı](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Test edildi |
| m6 Eksik kaynak `-32602`; eskiyi kabul et `-32002` | [2026-07-28 kılavuzu](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` kabul etme test edildi; `-32002` öğretiliyor (eski kaynak sunucusu fikstürü yok) |
| m7 RFC 9207 `iss` | [Güvenlik](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; kurumsal testler | Test edildi |
| m8 DCR `application_type` | [Güvenlik](../02-Security/README.md), [kurumsal döküm 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR testi; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Test edildi |
| m9 Veren bazında anahtarlanan kimlik bilgileri | [Güvenlik](../02-Security/README.md) | `flow.test.ts`; kurumsal Python ve TypeScript testleri | Test edildi |
| m10 JSON Schema 2020-12; herhangi bir JSON değeri; ağ yok `$ref`; sınırlandırılmış birleştirme | [Araç tasarımı](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); 3.20 çıktı şeması testleri | Test edildi |
| m11 Hayır `elicitation/complete`; hassas girdiler için URL modu | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Test edildi |
| m12 Hata dağılımı | [2026-07-28 kılavuzu](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` gateway, `-32021` Tasks, `-32022` 3.17 | Test edildi; "asla gönderme `-32002` veya `-32042`" öğretiliyor |
| D1 Kökler, Örnekleme, protokol günlüğü | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Değiştirmeler test edildi: açıkça belirtilen tanıtıcı reddi `test_advanced.py`; istek başına `logLevel` in [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Değiştirmeler test edildi; 2027-07-28 uygunluk tarihi öğretiliyor, kaldırma sözü verilmiyor |
| D2 Eski HTTP+SSE | [2026-07-28 kılavuzu](../01-CoreConcepts/mcp-2026-07-28.md) | Eski yalın `404` in `05-AdvancedTopics/tests/conftest.py` | Test edildi |
| D3 Örnekleme `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Yok | Öğretiliyor: mevcut hiçbir örnek Sampling göndermiyor |
| D4 Yalnızca DCR uyumluluğu | [Güvenlik](../02-Security/README.md) | DCR geri dönüş testi korundu | Test edildi |
| PR 2710 sayısal sınırları | [2026-07-28 kılavuzu](../01-CoreConcepts/mcp-2026-07-28.md) | Yok | Çalışma zamanı yüzeyi olmayan bir şema oluşturucu düzeltmesi öğretiliyor |
| SEP-2596 yaşam döngüsü, SEP-1850 süreci | [2026-07-28 kılavuzu](../01-CoreConcepts/mcp-2026-07-28.md) | Yok | RPC'ler olarak değil, süreç olarak öğretiliyor |
| SEP-2207 yenileme belirteçleri | [Kurumsal seçmeli ders](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Yenileme belirteci testi reddedildi | Test edildi |
| SEP-2350 kapsam birikimi | [Gateway laboratuvarı](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Yükseltme testleri | Test edildi |
| SEP-2351 AS meta veri sırası | [Kurumsal seçmeli ders](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Yol içeren veren test edildi | Test edildi |
| PR 2463 listesi = yetkilendirilmiş küme; boş olabilir | [2026-07-28 kılavuzu](../01-CoreConcepts/mcp-2026-07-28.md), [önbelleğe alma laboratuvarı](../04-PracticalImplementation/caching/README.md) | Çağıran değişimi `test_caching.py` | Öğretiliyor; çağıran başına listeler deneniyor, boş yetkilendirilmiş liste denenmiyor |
| Sayfalandırma: boş imleç, tek kapsam, jitter/geri çekilme | [Sayfalandırma](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Test edildi |
| İptal ve HTTP çerçeveleme | [Protokol özellikleri](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` boş) | Test edildi |
| SSE keep-alive'ları, `X-Accel-Buffering: no` | [Protokol özellikleri](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Test edildi |
| stdio ömrü, kapatma, istek kimliği benzersizliği | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [gerçek zamanlı](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | stdin-kapatma testleri; istek kimliği testi şurada [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Test edildi |
| Formlarda gizli bilgi yok; Roots uygulama yapmaz; tamamlamalar 100 ile sınırlandırılır | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Çerçevede gizli bilgi testleri şurada `test_url_mode.py` | Formlar test edildi; 100 sınırı öğretiliyor (hiçbir ders örneği tamamlamayı uygulamıyor) |
| SEP-2484 bir SEP geçididir | [Uyumluluk README'si](../.github/conformance/README.md) | Yok | Öğretiliyor |
| Uzantı: Apps (Kararlı) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Mevcut Apps ana makine projesi | UI'sız ana makine karşılaştırmasıyla öğretiliyor |
| Uzantı: EMA, İstemci Kimlik Bilgileri (Kararlı) | [Kurumsal seçmeli ders](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Test edildi (yerel verenler) |
| Uzantı: Tasks (Beta) | [Tasks laboratuvarı](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` görev kimliğidir; iptal, tamamlanma anlamına gelmez | Test edildi |
| Uzantı: Skills, Server Cards, Events (Beta) | [Karşılaştırma sayfası](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Test edildi (seçmeli ders) |
| Uzantı: Deneysel | [Karşılaştırma sayfası](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Yok | Öğretiliyor: revizyonları sabitleyin, yalnızca seçmeli dersler |

## Değişikliklerin özeti

| Kısa bölüm | Öğe | Neler değişti | Dosyalar | Testler | Sonuç |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Eksik 1: özel önbelleğe alma | İki asıl kimlikli önbellek istemcisi; bir `listChanged` geçersiz kılma; MRTR asla önbelleğe alınmıyor | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Başarılı |
| §1, §6.2 | Eksik 2: dinleme ve kurtarma | İki yakalanmış akış, yeniden dinleme ve işlem anahtarı içeren 3.19 dersi | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Başarılı |
| §1, §6.3 | Eksik 3: kalıcı Tasks | Python ve C'de Tasks laboratuvarı# (2.4.1 Tasks paketi) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Başarılı |
| §1, §6.5 | Eksik 4: gateway | `x-mcp-header` yansıtma, kimliği doğrulanmış politika, yükseltme ve W3C izi | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Başarılı |
| §1, §6.7 | Eksik 5: geçiş kapısı | Beş dilde dondurulmuş eşlerle 3.20 dersi | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Başarılı |
| §2 | SDK geçiş kartları | TypeScript, Python, C#, Rust ve Java kartları; Go/Ruby referans notu; katman ve araç notları | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | 3.20 dersi paketleri | Başarılı |
| §2, §4 | C# 2.4.1 | Gerileme testlerinden sonra sabitlemeler 2.4.0'tan taşındı; Tasks paketi eklendi | `.csproj` 03–05 modüllerindeki dosyalar | NuGet paketleri | Başarılı |
| §3 | Boşluk matrisi satırları | Artık notlarıyla birlikte 36 satırın tümü artık TAMAM | Bkz. [boşluk matrisi](#updated-gap-matrix) | Listelendiği gibi | Başarılı |
| §4 | 3.18 hazırlık yoklaması | Yoklama gerçek bir yanıtı bekliyor; hiçbir doğrulama gevşetilmedi | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | §10 çalıştırması | Başarılı |
| §4 | Java ve Rust eşliği | Yalnızca çekirdek Java 3.17/3.18 fikstürleri ve Java 3.20 eski eş bağlantı noktası; Discover seçimiyle Rust 3.17 | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maven ve Cargo paketleri | Başarılı |
| §4 | Barındırma uyarıları | Foundry sayfaları, barındırılan bir uç noktanın revizyonunun doğrulanmadığını belirtir | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Yok (düzyazı) | Tamamlandı |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Eski gezinme etiketleri kaldırıldı, URL'ler korundu; yaşam döngüsü cümleleri yeniden yazıldı | Ders README'leri | Yok (düzyazı) | Tamamlandı |
| §5 | Gerçek zamanlı ve yan süreçler | "Daha sonra yeniden sor", "değiştiğinde haber ver", "nasıl gittiğini anlat" yan yana; her biri için bir hata izi | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Başarılı |
| §6.4 | URL modu onayı | Form ve URL modu, tam hedef, onay, önceden getirme yok, sonuç için yeniden deneme | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Başarılı |
| §6.6 | Discover güven demek değildir | Registry, Server Cards, `server/discover` ve `tools/list` karşılaştırıldı; yerel `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Başarılı |
| §6.8 | Kurumsal seçmeli ders | Kullanıcı yetkilendirmesi, M2M, EMA ID-JAG, üç hedef kitle, geri dönüş | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Başarılı |
| §6.9 | İki çoğaltma | Ayrı süreçler, paylaşılan depo, yeniden kullanılan çoğaltma, gecikme ve izler | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Başarılı; ACA DOĞRULANMADI |
| §3 | Araç tasarımı | Yapılandırılmış sonuçlar ve şema güvenliği | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Başarılı |
| §3 | Beta uzantıları | Aşama etiketli karşılaştırma ve bir Events seçmeli dersi | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Başarılı |
| §3, §7 | Uyumluluk geçidi | Sabitlenmiş istemci ve sunucu paketleri; negatif kontroller; akış/kimliği/kanonik sunucuda kaynak onarımı | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [gateway](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 istemci senaryosu, 37 fikstür sunucusu senaryosu, her iki negatif kontrol ve gateway gerileme testleri | Fikstür sorunsuz geçiyor; ders örneğinde kapsamı açıkça belirtilmiş 29 temel kontrol korunuyor |
| §7 Sonrası | Tarihli uzak gözlemler | Temmuzdaki reddedilmiş bir keşif yoklaması ve 2025-06-18 görüşmesini yapan, bağımsız olarak seçilmiş eski bir bağlantı yakalandı; kimlik bilgisi veya araç çağrısı yok | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Beş `RemoteObservationTests` 25 testlik geçiş paketinde; yalnızca yerel eşler ve saklanan çerçeveler | Başarılı; Temmuzda uzaktan desteklendiğine dair iddia yok |
| §8 | Kapsam | Her kontrol listesi öğesi eşlendi | Bkz. [kapsam](#coverage-of-the-normative-checklist) | Listelendiği gibi | Tamamlandı |
| §0.7 | Katkıda bulunanlara yönelik kılavuz | 00–12 kapsamı, tarihli SDK tablosu, geçersiz kılma kuralı | [AGENTS.md](../AGENTS.md), [changelog](../changelog.md) | Yok (düzyazı) | Tamamlandı |
| §10 | Paket düzeltmesi | Yalın `pytest` in, 05 modülünde yalnızca modül paketini çalıştırır | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 başarılı | Başarılı |

## Yol haritası tamamlanma tanımları

| Aşama | Tamamlanma tanımı | Durum |
| --- | --- | --- |
| Şimdi | Öğrenen yolunda evrensel el sıkışma veya ilk çağrı iddiası yok | Karşılandı: Inspector ve istemci dersleri yeniden yazıldı; paylaşılan döküm gönderir `tools/list` ilk |
| Şimdi | Anahtarlar asıl kimlikler arasında paylaşılırsa önbellek testi başarısız olur | Karşılandı: `test_caching.py` bölümlendirme ve çağıran değiştirme testleri |
| Şimdi | CI tam üst sürümü, revizyonu ve senaryoyu belirtir; negatif fikstür işin başarısız olmasını sağlar | Karşılandı: `conformance.yml` sürümü, revizyonu ve gereksinim kümesini sabitler; `broken_server.py` başarısız olur `sep-2575`. [GitHub Actions kanıtı](#observed-github-actions) belirtilen revizyonda |
| Şimdi | .NET yaması değerlendirildi | Karşılandı: 2.4.1 incelendi ve sabitlemeler güncellendi |
| Sıradaki | İki ayrı akış yakalandı | Karşılandı: 3.19 kablo kaydedicisi |
| Sıradaki | Bir görev, istemci yeniden başlatıldıktan sonra da devam eder; açıkça etkinleştirilmediğinde Tasks kullanılmaz | Karşılandı: `test_tasks.py` |
| Sıradaki | Üstbilgi/gövde tutarlılığı ve kimliği doğrulandı | Karşılandı: ağ geçidi testleri |
| Sıradaki | Hiçbir test üretim kimlik bilgilerine ihtiyaç duymuyor | Karşılandı: yalnızca yerel verenler, loopback eşleri ve dondurulmuş veriler kullanıldı |
| Daha sonra | Her hücre için kanıt içeren veya UNVERIFIED gerekçesi belirten yetenek matrisi | Karşılandı: [yetenek matrisi](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Daha sonra | Tarihli uzak gözlemler | Herkese açık Learn uç noktası için karşılandı: [UTC tarihli çerçeveler ve yeniden üretim](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) beklenen desteklenmeyen Temmuz yoklamasını 2025-06-18 tarihli katalogdan ayrı tutun. Foundry ve etkileşimli ana bilgisayarlar UNVERIFIED olarak kalıyor |
| Daha sonra | Yayımlandıktan sonra Beta uzantılarını ve Mart 2027 hedefini yeniden kontrol edin | Brifin gerektirdiği üzere, etiketli kararlı bir sürüm bulunana kadar ertelendi |

### Mutabakatı sağlanmış uygulama kabulü

Şimdi aşamasındaki sunucu duman testi geçidi, §3'teki önerinin tamamı değildi. Bu
takip çalışması senaryoları dikkate alan SDK istemcisini, gerekli 32 istemci
senaryosunun tümünü, ayrı bir istemci CI işini ve saklanan sonuçları sağlıyor.
[uyumluluk sınırlamaları](../.github/conformance/README.md#read-the-results-with-care)
tam fikstür kapsamını standart sepet sunucusundan ve
desteklenmeyen bilgilendirici senaryoları gerekli hatalardan ayrı tutmaya devam ediyor.

Daha önce açık olan uygulama maddeleri, ilgili commit'ler
ve yürütme kanıtlarıyla karşılaştırılarak mutabakata bağlandı. Kullanıcının isteği üzerine çeviri takibi
hariç tutuldu; çünkü çeviriler otomatik olarak oluşturuluyor.

## Açık kararlar ve varsayılanlar

Bakımcılar bu varsayılanları onaylamalıdır.

1. **Gerekli birlikte çalışabilirlik geçidi:** Python ve TypeScript. Standart
   uyumluluk hedefi, 3.17. dersin Python sunucusudur.
2. **Garantili uzantılar:** Uygulamalar (Kararlı) ve Görevler (Beta). Diğer her şey
   isteğe bağlıdır.
3. **Ücretli bulut dağıtımı:** değerlendirilen bir sonuç değil, isteğe bağlı bir seçenektir.
4. **Her hücre için garanti yok:** Java'nın uzantı sınırları, barındırılan iki
   uyarı ve eksik Go modülü, yetenek matrisinde belirtilmiştir.
5. **Uyumluluk sabitlemesi:** brifte v0.1.16 belirtilmişti; bu sürüm Temmuz
   gereksinim kümesinden önceye ait. Geçit şu sürümü sabitler: `0.2.0-alpha.12` sürümünde `c37eec8` şunlarla birlikte
   `--requirements 2026-07-28`. Bunu, Temmuz kümesini içeren ilk kararlı sürümle değiştirin.
   sürümünü.

### Bakımcı notları

- TypeScript, C# ve Rust `Auto` şuna geri döner: `initialize` bir stdio
  `-32010`sonrasında. Laboratuvarlar bu gerilemeyi önlemeye yardımcı olur; bu koruma uygulamaya yöneliktir,
  bir belirtim kuralı değildir. Henüz üst projeye yönelik bir sorun kaydı açılmadı.
- Dahili npm proxy'si bazı lockfile'ların `resolved` URL'lerinde görünüyor.
- Aspire ve Foundry örnekleri hâlâ geçişli olarak eski MCP paketlerini alıyor.
- `openai==3.61.0` (üst projedeki bir Dependabot sabitlemesi) derleme makinesinin
  aynasında yoktu; 05. modülün CI kurulumu yerel olarak yeniden üretilemedi.
- markdownlint (varsayılan kuralları) temel commit'e kıyasla yeni kural ihlali göstermiyor; satır uzunluğu
  istisnası dışında: (mevcut temel çizgideki MD013) ve
  `08-BestPractices/tool-design/README.md`içindeki bir MD034. Bu yalın e-posta bilerek böyle bırakıldı:
  `test_lesson_readme_lists_every_fixture_request` README dosyasının
  her fikstür isteğini aynen içerdiğini doğrular.

## UNVERIFIED öğeler

| Öğe | Gerekçe |
| --- | --- |
| Python 3.13.17 ile yerel Windows çalıştırmaları | Yerelde yalnızca 3.13.14 kullanılabiliyordu; gözlemlenen Linux iş akışı 3.13.17 için yapılandırılmış |
| Herkese açık npm ve PyPI geri yüklemeleri | Geri yüklemelerde dahili bir ayna kullanıldı |
| İstemci geçidindeki bilgilendirici senaryolar | Uygulanmamış yedi uzantı/sürüm sonrası senaryoları desteklenmiyor olarak tutulur; Temmuz değerlendirmesine katılmaz. Gerekli senaryolar çalıştırılır |
| Inspector 2.17.0 | Etkileşimli bir tarayıcı oturumu gerektirir |
| APIM ilkesi | Uygulanmadı; ücretli bir ağ geçidi gerektirirdi |
| ACA iki çoğaltıcılı dağıtımı | İsteğe bağlı, ücretli bir seçenek |
| Gerçek Entra veya Okta, SAML, PKCE tarayıcı akışı | Tasarım gereği yalnızca yerel verenler |
| C derleyicisi gerektiren yerel Windows Rust örnekleri | Yerel makinede derleyici yok; örneklerin CI işleri belirtilen sürümde Linux'ta başarılı oldu |
| 10. modülün AI Toolkit ana bilgisayarıyla tümleştirmesi | Çevrimdışı örnek CI işi başarılı oldu; ancak bu, gerçek AI Toolkit ana bilgisayarını çalıştırmıyor |
| Foundry barındırılan sürümleri ve etkileşimli ana bilgisayarla birlikte çalışabilirlik | Tarihli uzak gözlem yalnızca herkese açık Learn uç noktasını ve Python SDK istemcisini kapsıyor; hiçbir kiracı uç noktası, gerçek kimlik bilgisi, Inspector veya VS Code kullanılmadı |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` gerçek bir eşten | Test paketi doğrudan SDK'yı kullanıyor; bu hataları gönderen dondurulmuş bir eş yok, bu nedenle bunları bir taklit taşıma katmanı kapsıyor |
| Tasks belirtimi, şunların ötesinde: `ext-tasks@cc9aaac` | Beta uzantısı değişebilir |
| TypeScript veya Rust Tasks; Rust 3.18; Python dışı abonelikler | Brifin gerekli dillerinin dışında |

## Çeviri takibi

Kullanıcının isteği üzerine hariç tutuldu: çeviriler otomatik olarak oluşturuluyor.
Çevrilmiş dosyalarda veya çeviri yapılandırmasında hiçbir değişiklik yapılmadı.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->