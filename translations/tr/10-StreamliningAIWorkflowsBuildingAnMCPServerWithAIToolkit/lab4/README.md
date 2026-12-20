# Laboratuvar 4: GitHub ve VS Code iş akışını otomatikleştirin

Açıkça yetkilendirilmiş bir GitHub deposunu klonlayan ve
ortaya çıkan klasörü MCP SDK ile VS Code'da açan MCP araçları oluşturun **2.3.0**.
Bu dersin hedefi [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Düzey:** Orta düzey. **Süre:** Kurulum, indirmeler
ve bulut sağlama hariç 45–90 dakika.

## Öğrenme hedefleri

- Modelin niyetini operatörün yetkilendirmesinden ayırın.
- Bir ajana araç eklemeden önce dosya sistemi ve süreç erişimini kısıtlayın.
- Türü belirlenmiş sonuçlar ve açık yürütme hataları döndürün.
- Yan etki oluşturan araçları, yalıtılmış fikstürlerle gerçek MCP yolları üzerinden test edin.
- Yerel eğitim koduyla kimliği doğrulanmış bir üretim hizmetini birbirinden ayırt edin.

## Ön koşullar

Şunları tamamlayın: [Laboratuvarlar 1-3](../README.md#learning-path). CPython'ı yükleyin **3.13.17**
ve Git'i. Düzenleyicinin gerçekten başlatılması için ayrıca VS Code veya VS Code Insiders ve operatörün açık onayı gerekir. Hata ayıklama için isteğe bağlı olarak debugpy
kullanılır
**1.8.22** ve [Inspector **2.18.0**](../inspector/README.md).
Testler için model aboneliği gerekmez.

## Araçları tasarlayın

Şunu okuyun: [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py). Şunları sağlar:
`git_clone_repo` ve `open_in_vscode`; kopyalanan hava durumu aracı kaldırılmıştır.
Araçlar, istemcilerin makine tarafından okunabilir çıktı alması için Pydantic modelleri döndürür.

Operatör (sunucuyu çalıştıran kişi) önceden var olan özel bir
`MCP_WORKSPACE`yapılandırır. İzin listesi, izin verilen değerlerin açıkça belirtilmiş bir kümesidir.
İstenen her klasörün, çözümlemesiyle bu listenin kesin sınırları içinde kaldığı doğrulanmalıdır. Klonlama için ayrıca
içinde tam bir HTTPS GitHub URL'si `MCP_ALLOWED_REPOSITORIES`.
gerekir. Mevcut hedefler reddedilir. Git süreci alt modülleri yinelemeli olarak çekmez
ve zaman aşımı sınırı vardır. Kabuk kullanılmaz.

Bir projeyi açmak ayrı bir yan etkidir. Şunları zorunlu kılın: `MCP_ALLOW_EDITOR=1`
ve içinde güvenilen yerel bir yürütülebilir dosya `MCP_VSCODE_EXE` veya
`MCP_VSCODE_INSIDERS_EXE`. Araçlar, model tarafından sağlanan bir yolu
kabuk komutuna dönüştürmez veya Windows dosya ilişkilendirmelerine güvenmez.

Şu tür bir açıklama: `destructiveHint: false` açıklayıcı üstveridir;
yetkilendirme izni değildir. Kimliği doğrulanmış bir dağıtımda, depoyu klonlamadan veya düzenleyiciyi başlatmadan önce kullanıcı başına izinler ve bir onay akışı da gerekir.
depo klonlanmadan veya düzenleyici başlatılmadan önce kullanıcı başına izinler ve bir onay akışı gerekir.

## Örneği çalıştırın

Şuradaki [örneğe ait kurulum adımlarını ve komutları aynen izleyin](code/github_mcp_server/README.md).
Varsayılan olarak araç keşfi çalışır, ancak her iki araç da yan etkilere izin vermez. Şemaları ve hata sonuçlarını Inspector'da incelerken bu
varsayılanı koruyun.
Şunu deneyin: `git_clone_repo` HTTPS GitHub URL'si ve yeni bir göreli klasörle
bir izin listesi yapılandırmadan. Depoda bulunmadığını belirten bir hata
içinde `MCP_ALLOWED_REPOSITORIES`almanız beklenir; klonlama başlamamalıdır.

Masaüstü Agent Builder veya Copilot ajan modu için yerel
Streamable HTTP uç noktasını el ile ekleyin ya da stdio sürecini yapılandırın. Yalnızca hedef protokolü destekleyen bir ana makine
sürümünü kullanın ve yalnızca amaçlanan araçlara onay verin.
Hesabınızda kullanılabilir bir model seçin; eski atölyedeki bir model adına
bağlı kalmayın.

Operatör çalışma alanını, depo izin listesini ve düzenleyiciyi yapılandırdıktan sonra,
örnek bir istem şöyle olabilir:

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

Araç istemleri, ana bilgisayar tarafından zorunlu kılınan onayın yerini tutmaz. Kimlik bilgileri vermeyin veya bu istemi otomatik
doğrulama sırasında gerçek bir depoda yürütmeyin.
doğrulama sırasında yürütmeyin.

## Harici değişiklik yapmadan test edin

Şuradaki [modül kökü doğrulama ortamından](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Git testi geçici bir yerel depo oluşturup klonlar. Yalnızca uzak GitHub kaynağını değiştirir; böylece gerçek Git ve dosya sistemi davranışları
fikstür içinde çalışır. Düzenleyici testi, uygulama açmadan yerel süreç çağrısının tam biçimini yakalar.
Düzenleyici testi uygulama açmadan yerel süreç çağrısının tam biçimini yakalar.
Yinelenen hedef, geçersiz URL, yol sınırının dışına çıkma,
izin ve zaman aşımı durumları MCP üzerinden açık hatalar döndürür.

Bu testler, gerçek bir GitHub klonlamasının veya masaüstü GUI'sinin kanıtı değildir. Bu tür
kontrolleri yalnızca ayrı izinle ve özel bir dizinde gerçekleştirin. Dağıtımdan önce
[üretim sınırına](../README.md#connect-and-deploy-safely) bakın
süreç başlatan herhangi bir hizmeti.

## Kontrol edin ve sorunları giderin

Örnek istem neden yeterli yetkilendirme sağlamaz? Model bir araç isteyebilir,
ancak sunucu çalışma alanını, URL izin listesini ve düzenleyici seçimini uygular;
üretim ana bilgisayarı ayrıca kullanıcıya özel onay gerektirir. Bir çağrı
onaydan sonra reddedilirse tam URL'yi, mevcut çalışma alanını ve
göreli klasörü şu kaynaktaki [örnek talimatlarıyla](code/github_mcp_server/README.md#troubleshooting).

## Atölyeden kazanımlar

Model seçimi, modern araç keşfi, tarayıcı otomasyonu, türü belirlenmiş hava durumu yetenekleri
ve yetkilendirmeye duyarlı iş akışı araçları üzerinde uygulama yaptınız.
Önceki: [Laboratuvar 3: Hava durumu sunucusu oluşturun ve hata ayıklayın](../lab3/README.md).
Şuraya devam edin:
[Modül 11](../../11-MCPServerHandsOnLabs/README.md), ya da
[Modül 10 genel bakışını yeniden ziyaret edin](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->