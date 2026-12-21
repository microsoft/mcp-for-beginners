# MCP App örneğini çalıştırın

Bu ders şu belirtimi hedefler: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Etkileşimli uygulama arayüzleri sağlayan yerel bir MCP sunucusunu uyumlu bir
ana makinede çalıştırın.

## Öğrenecekleriniz

Sunucuyu başlatın, bir ana makineye bağlanın ve bir araç sonucunu ve arayüzünü inceleyin.

## Ön koşullar

Şu dersi [MCP Apps dersini](../../README.md)tamamlayın, Node.js 26.14.0 LTS kullanın ve
tam bir depo klonuyla başlayın. Copilot içeren VS Code'a veya birlikte sunulan temel ana makineye ve bir tarayıcıya ihtiyacınız olacak.
ve bir tarayıcı.

## Yükleme

1. Şu klasöre *my-app* gidin
1. Şunu çalıştırın `npm ci` kilitlenmiş ön uç ve arka uç bağımlılıklarını yüklemek için.

Sunucuyu başlatmadan önce arka uç bildirimlerini ve ön uç arayüzünü derleyin:

```sh
npm run build
```

Derleme, arka uçta tür denetimi yapar ve arayüz paketini şu konuma yazar: `dist/mcp-app.html`.
Oluşturulan çıktı depoya kaydedilmez. Şunu çalıştırın `npm test` UI özellikli bir ana makine olmadan sunucuyu yeniden derlemek ve çalıştırmak için
sunucuyu.

## Arka ucu çalıştırma

`npm start` iki süreç çalıştırır: Vite uygulama arayüzünü yeniden derler (`mcp-app.html`)
değişikliklerde, `tsx` ise sunucuyu çalıştırır (`main.ts`). Betik ayrıca şu işletim sisteminde de çalışır:
Windows.

Bu uygulamanın iki bölümü vardır: bir arka uç ve bir ana makine bölümü.

Şunu çağırarak arka ucu başlatın:

```sh
npm start
```

Bu, arka ucu şu adreste başlatır: `http://127.0.0.1:3001/mcp`. Şunları kullanıma sunar: `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`, ve uygulama
adlı aracı `ping` ((kaldırılmış protokol ping yöntemi değil)). Şunlar dışındaki tümü `ping`
bir UI kaynağına bağlantı verir (`ui://...`) ve ana makine bu kaynağı görüntüler.

Örnek yalnızca döngüsel arayüzde çalışır ve şu tarayıcı kaynaklarına izin verir: `http://127.0.0.1:8080`
ve `http://localhost:8080`. Yönlendirilen bir bağlantı noktasını herkese açık hâle getirmeyin. Uzak
dağıtımda açıkça güvenilen Host ve Origin/ayarları, HTTPS ve kimlik doğrulama gerekir; dağıtım bu yerel alıştırmanın kapsamında değildir.
kimlik doğrulama gerekir; dağıtım bu yerel alıştırmanın kapsamında değildir.

## 1. seçenek: Uygulamayı Visual Studio Code'da test edin

Arka uç çalışırken, **Copilot'u** VS Code oturum hedefi olarak seçin.
Şunu çalıştırın: **MCP: Add Server**, seçeneğini belirleyin, **HTTP**, seçin ve şunu girin:
`http://127.0.0.1:3001/mcp`. Sunucuya bir ad verin, **Global** >
**seçeneğini belirleyin ve**, güven uyarılarını inceleyin.

Copilot'tan sunucunun `get-faq` aracını kullanmasını ve araç sonucunu incelemesini isteyin.
MCP Apps destekleyen bir ana makine, ilişkili arayüzü aşağıdaki gibi görüntüleyebilir:
önceki VS Code örneği:

![Garanti yanıtı ve sorgu alanı gösteren SSS arayüzü.](../../../../../../translated_images/tr/vscode-ui.f2771dcfce25ca0f.webp)

## 2. seçenek: Uygulamayı bir ana makineyle test edin

Bu derste, temel ana makinenin bir kopyası bulunur:
<https://github.com/modelcontextprotocol/ext-apps> şuradaki
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
Kendi başına yüklenip derlenir; bu nedenle üst depoyu klonlamanız gerekmez.
Bu depoda başka ana makineler de bulunur; isterseniz onları da deneyebilirsiniz.

Önceki adımda başlattığınız arka ucu çalışır durumda bırakın, ardından ayrı bir terminalde:

1. Şu dizine *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. Bağımlılıkları yükleyin:

    ```sh
    npm ci
    ```

1. Ana makineyi derleyip başlatın:

    ```sh
    npm start
    ```

    Bu, ana makineyi şu adreste sunar: `http://localhost:8080` (ve korumalı alanını şu bağlantı noktasında sunar:
    8081). Tarayıcınızda açın; arka uca şu adresten bağlanır:
    `http://127.0.0.1:3001/mcp`. Ana makinede sunucu ve araç seçicisi görüntülenir:

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/tr/mcp-app.50dd20a779bea32f.webp)

Birlikte sunulan ana makine, `2026-07-28` bağlantı noktasını sabitler ve eski SSE aktarımını yeniden denemez.
Node.js 26.14.0 LTS ve bu protokol sürümünü destekleyen bir MCP Apps ana makinesi kullanın.
protokol sürümünü.

## Uygulamayı deneyin

Uygulamayı şu şekilde deneyin:

- Şu **Call Tool** düğmesine `get-time` seçiliyken tıklayın. Döndürülen
  zaman damgası değişkenlik gösterir:

    ![Zaman damgası ve arayüz için yükleniyor göstergesi gösteren araç sonucu.](../../../../../../translated_images/tr/tool-result.cfec4814ce8e0146.webp)

Devam etmeden önce araç sonucunu ve görüntülenen arayüzü kontrol edin.

## Sorun giderme

Ana makine bağlanamıyorsa arka ucun hâlâ şu adreste çalıştığını kontrol edin:
`http://127.0.0.1:3001/mcp`. Arayüz görünmüyorsa,
ana makinenizin MCP Apps'i desteklediğini doğrulayın ve araç sonucunu inceleyin.

## Anladıklarınızı kontrol edin

Yerel uygulama örneği üretim ortamına yönelik kimlik doğrulama sağlıyor mu? Hayır. Uygulama
döngüsel arayüz adresine bağlanır ve uzaktan dağıtım öncesinde ek denetimler gerektirir.

## Özet

Bir MCP Apps ana makinesi, bir araçla ilişkili UI kaynağını görüntüleyebilir.

## Sırada ne var?

Şunu inceleyin: [basic host](../../ext-apps/examples/basic-host/README.md) uygulama arayüzlerini
nasıl görüntülediğini öğrenmek için.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->