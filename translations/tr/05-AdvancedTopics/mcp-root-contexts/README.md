# Açık bağlam ve sunucu tarafından oluşturulan tanıtıcılar

Bu dersin hedefi [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Örnekte Python **3.13.17** ve resmi `mcp` SDK **2.3.0**.

**Aşama 5 · İleri · Tahmini 60–120 dakika**, kurulum, indirmeler,
ve bulut sağlama işlemleri hariç. ... tamamlayın [Modül 09](../../09-CaseStudy/README.md)
ve [yerel test ortamını](../README.md#run-and-validate).
Bir tanıtıcı, sunucuda tutulan duruma başvurmak için kullanılan opak bir tanımlayıcıdır. OS,
işletim sistemi anlamına gelir.

## Öğrenme hedefleri

- Bağlamı araç bağımsız değişkenleri ve kaynak URI'leri üzerinden açıkça iletin.
- Bağlam seçimini verilere erişme izninden ayırt edin.
- Opak bir bağlam tanıtıcısı oluşturun, kullanın, süresinin dolmasını sağlayın ve iptal edin.
- Protokol oturumları olmadan çağrılar arası durum tasarlayın.

## Bu yaklaşım Roots'un yerini neden alıyor?

Bir uygulamanın çoğu zaman birden fazla çağrıda aynı belgeye başvurması gerekir. Bu,
istemcinin dos sistemi köklerini duyurmasını veya sunucunun
başlatılmış bir bağlantıyı hatırlamasını gerektirmez. Güncel üç örüntüden birini seçin:

| Gereksinim | Örüntü |
| --- | --- |
| Küçük bağlam | İzin verilenler listesindeki belge adını bağımsız değişken olarak iletin |
| Adreslenebilir içerik | Oku `lesson://documents/weather` |
| Çağrılar arası durum | Sunucu tarafından oluşturulan opak bir tanıtıcıyı bağımsız değişken olarak iletin |

Ne URI ne de tanıtıcı bir yetkilendirme kararıdır. Sağlanan bir dos sistemi
yolu, o yolu okuma izni vermez.

## Örneği çalıştırın

Şuradan `05-AdvancedTopics`, şunu yükleyin: [sabitlenmiş gereksinimleri](../../../../05-AdvancedTopics/requirements.txt)
bir sanal ortamda, ardından şunu çalıştırın:

```powershell
python samples\advanced_client.py
```

Şu [sunucu](../../../../05-AdvancedTopics/samples/advanced_server.py) küçük, herkese açık bir belge
izin verilenler listesini kullanır; rastgele dos sistemi yollarını kabul etmez. Şu
[istemci](../../../../05-AdvancedTopics/samples/advanced_client.py) açar `weather`, döndürülen
tanıtıcıyı şuraya iletir: `read_context`ve onu bir `finally` bloğunda kapatır. Şunu kullanır:
`Client(..., mode="2026-07-28")`; başlatma el sıkışması yoktur.

Şu `ContextStore` her tanıtıcıyı yerel OS kullanıcısına bağlar, süresini 60 saniye sonra
doldurur ve her okumada belge izin verilenler listesini yeniden denetler. İptal
işlemi tanıtıcıyı kaldırır. Bilinmeyen, süresi dolmuş, yanlış sahibin kullandığı ve iptal edilmiş tanıtıcılar
aynı hatayı verir; böylece çağıranlar başka bir kullanıcının tanıtıcısını ayırt edemez.

Bu bir **yalnızca stdio kullanan bağlam örneğidir**. OS kullanıcısına bağlama yöntemi, yerel olarak başlatılan bir alt süreç için uygundur;
paylaşılan bir uzak HTTP sunucusu için değil. Dağıtılmış bir sürüm, kimliği
bir araç bağımsız değişkeninden, istemci meta verilerinden veya keyfî bir istek başlığından değil,
doğrulanmış kimlik doğrulama ara yazılımından almalıdır.
Birden fazla çoğaltmanın tanıtıcılara ihtiyacı varsa, onları yetkilendirilmiş paylaşılan bir arka uçta saklayın.
Tanıtıcı kriptografik olarak tahmin edilemez olsa bile süre sonunu ve işlem başına
yetkilendirme denetimlerini koruyun.

## A çağırıcısının tanıtıcısının B çağırıcısına reddedildiğini kanıtlayın

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` şu dosyada:
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) tek bir paylaşılan
sunucuya karşı işlem içi iki istemci çalıştırır; kimlikler `ContextStore`şu şekilde: `alice` ve `bob`,
ile anlaşır `2026-07-28`. Alice bir bağlam açar ve tanıtıcı alır. Bob
aynı tanıtıcıyı yeniden gönderir ve şu hatanın aynısını alır: `Context unavailable` sahte bir tanıtıcıyla alınan
hata; böylece hata, tanıtıcının var olduğunu açığa çıkarmaz. Bob'un
`close_context` işlemi de başarısız olur ve Alice sonrasında hâlâ okuyabilir. Şu
`entry.principal != principal` denetimini şuradan kaldırın: `ContextStore.read` bu test
başarısız olur. Bir tanıtıcı durumu adlandırır; çağırana asla yetki vermez.

## MRTR bir oturum değildir

Bir araç hassas olmayan ek girdiye ihtiyaç duyduğunda, bir `InputRequiredResult`
döndürün ve istemcinin özgün işlemi şu bilgiyle yeniden denemesini sağlayın: `inputResponses`.
Şu [protokol dersi](../mcp-protocol-features/README.md) bu akışı uygular.
Şunu kullanıyorsanız: `requestState`, bütünlüğü korunan durumu kimliğe,
işleme, parametrelere ve kısa bir süre sonuna bağlayın; işlem gerektiriyorsa
sunucu tarafında tek kullanımlılığı zorunlu kılın. Bu örneğin `requestState` ihtiyacı yoktur; çünkü
hedef kitle seçimi yalnızca salt okunur bir özeti etkiler.

## Alıştırma

Bağlam testlerini çalıştırın, ardından sunucunun izin verilenler listesine üçüncü bir belge ekleyin.
Bilinmeyen bir adın, yol geçişi dizgesinin, yanlış sahibin, süresi dolmuş bir tanıtıcının
ve kapatılmış bir tanıtıcının başarısız olduğunu doğrulayın. Uzak bir dağıtımda kimlik doğrulamanın kimliği nereden sağlayacağını
açıklayın.

```powershell
python -m pytest tests\test_advanced.py -q
```

## Geçmiş: Roots eskiden nasıl çalışıyordu?

> [!NOTE]
> Önceden, `2026-07-28`sunucu, istemcinin hangi dizinleri kullanıma açtığını öğrenmek için istenmeden bir `roots/list` istek
> gönderebilirdi. Roots kullanımdan kaldırılmıştır ve 2027-07-28'de veya sonrasında kaldırılmaya uygun hâle gelir; bu
> `2026-07-28` tarih, kaldırılacağının garantisi değildir. Roots'a hâlâ ihtiyaç duyan bir sunucu,
> uyumluluk için bunları
> bir MRTR sonucunun içinde ister; `input_required` sunucu tarafından başlatılan bir istek olarak değil. Roots hiçbir zaman bir erişim denetimi sınırı değildi:
> istemci bunları uygulamaz, dolayısıyla sunucu her yol için yine yetkilendirme yapar.
> Bunun yerine, bu derste olduğu gibi açık bağımsız değişkenler, kaynak URI'leri ve sunucu tarafından oluşturulan tanıtıcıları öğretin.
> Bunun yerine, bu derste olduğu gibi açık bağımsız değişkenler, kaynak URI'leri ve sunucu tarafından oluşturulan tanıtıcıları öğretin.
> Bunun yerine, bu derste olduğu gibi açık bağımsız değişkenler, kaynak URI'leri ve sunucu tarafından oluşturulan tanıtıcıları öğretin.

## Kontrol ve özet

Bir tanıtıcıya sahip olmak, çağıranın bir belgeyi okuyabileceğini kanıtlar mı? Hayır. Sunucu
her okumada çağıranı ve süre sonunu denetlemelidir. Bu yerel örnek tanıtıcıları
işletim sistemi kullanıcısına bağlar; paylaşılan bir hizmetin kimliği doğrulanmış bir
kimliğe ve uygun paylaşımlı depolamaya ihtiyacı vardır.

## Kaynaklar

- [Kullanımdan kaldırılan özellikler ve alternatifleri](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Durumsuz yaşam döngüsü](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Çok turlu istekler](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## Sırada ne var?

**Önceki:** [çok modlu içerik](../mcp-multi-modality/README.md) ·
**Sonraki:** [yönlendirme](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->