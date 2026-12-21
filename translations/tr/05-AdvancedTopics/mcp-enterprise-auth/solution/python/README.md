# Python'da kurumsal kimlik doğrulama

> Bu ders şu sürümü hedefler: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kullanıcı yetkilendirmesini, istemci kimlik bilgileri uzantısını ve Kurum Tarafından Yönetilen
Yetkilendirmeyi yerel bir IdP'ye, yerel bir MCP yetkilendirme sunucusuna ve iki
yerel MCP sunucusuna karşı çalıştırın. Önce [dersin genel bakışını](../../README.md) okuyun.

> [!CAUTION]
> Bunlar üretim kodu değil, eğitim amaçlı düzeneklerdir. Bellekte oluşturulan
> geçici ES256 anahtarlarıyla belirteç imzalar, sabit bir saat kullanır ve
> "HTTP" isteklerini işlev çağrıları üzerinden yönlendirirler. JWKS yayımlamaz, anahtarları döndürmez,
> gizli bilgileri güvenli biçimde saklamaz veya bir soket açmazlar. Gerçek dağıtımlarda kimlik sağlayıcınızı ve
> MCP SDK'sının OAuth desteğini kullanın.

## Ön koşullar ve kurulum

Python 3.13.17 kullanın. Bu dizinde:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS'te/Linux'ta `source .venv/bin/activate` komutuyla etkinleştirin.
Tek sabitlenen bağımlılık MCP SDK 2.3.0'dır. Bu sürüm ayrıca PyJWT ve `cryptography`paketini de yükler; bu paket
düzeneklerin belirteç imzalamak için kullandığı pakettir. Testleri pytest ile çalıştırmak için ayrıca
`"pytest>=9.2.0,<10"`paketini yükleyin. Standart kitaplığın `unittest` çalıştırıcısı da iş görür.

## Çalıştırma

```powershell
python -W error demo.py
```

Demo sekiz senaryoyu çalıştırır ve tek bir JSON raporu yazdırır. Raporda hiçbir zaman
belirteç bulunmaz. Raporu şu
[beklenen çıktıyla](../../README.md#expected-output).

karşılaştırın. HTTP dökümlerini yeniden oluşturmak için `../../transcripts`, şu komutu çalıştırın:

```powershell
python -W error demo.py --write-transcripts
```

Bir test, sürüm denetimindeki dökümleri yeni çıktıyla karşılaştırır; bu nedenle bir düzenekte değişiklik yaptığınızda
dökümleri yeniden oluşturun.

## Doğrulama

```powershell
python -W error -m pytest -q
```

Ya da pytest olmadan:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

33 testin başarıyla geçmesini bekleyin. Testler ağ gerektirmez: Bir test soketleri devre dışı bırakır ve
tüm senaryoları çalıştırır. Her test, verilen veya kabul edilen her belirteci
yapılandırmadan alınan sınırlarla denetleyen bir incelemeyle sona erer; dolayısıyla erişimi genişleten bir akış,
onu çalıştıran testin başarısız olmasına neden olur. Bkz.
[Davranışı doğrulama](../../README.md#verify-the-behavior) bölümünde testlerin her ölçüte
nasıl eşlendiği açıklanır.

## Bu dizinde neler var?

| Dosya | Görevi |
| --- | --- |
| `idp.py` | Kurumsal IdP. Kullanıcıların oturumunu açar, ardından bir ID token'ını bir ID-JAG (RFC 8693) ile grup ilkesi kapsamında değiş tokuş eder. |
| `authorization_server.py` | Yol içeren bir issuer'a sahip MCP yetkilendirme sunucusu. Şunları destekler: `authorization_code` PKCE ile `refresh_token`, `client_credentials`ve ID-JAG'ler için JWT bearer grant. Yapılandırılmadıkça yenileme belirteçlerini reddeder. |
| `resource_server.py` | MCP sunucusunun HTTP katmanı. Şunları denetler: `typ`, `iss`, `aud`, kapsamı ve `Mcp-Method` ile `Mcp-Name` başlıklarını; ayrıca korumalı kaynak meta verilerini sunar. |
| `discovery.py` | Meta veri URL'lerini SEP-2351 sırasına göre oluşturur ve meta verileri denetler `issuer`. |
| `client.py` | Üç istemci: kullanıcı yetkilendirmesi, hizmet ve EMA aracısı. Ayrıca RFC 9207 denetimi, uzantı anlaşması, geri dönüş ve issuer'a göre anahtarlanan kimlik bilgileri. |
| `world.py` | Tarafları tek bir bellek içi dünyada bir araya getirir, istekleri ana makine ve yola göre yönlendirir ve sahibi olmadığı tüm ana makineleri reddeder. |
| `tokens.py` | Yalnızca eğitim amacıyla kullanılan JWT imzalama ve doğrulama yardımcıları. |
| `wire.py` | HTTP benzeri küçük istek ve yanıt türleri. |
| `asgi.py` | MCP SDK'sının OAuth sağlayıcılarının düzenekleri süreç içinde çağırabilmesi için bir ASGI bağdaştırıcısı. |
| `demo.py` | Senaryoları çalıştırır, raporu yazdırır ve dökümleri oluşturur. |
| `test_enterprise_auth.py` | Testler. |

## Farklı bir düzenek ayarını deneyin

`world.build_world()` tek seferde bir şeyi değiştiren anahtar sözcük bağımsız değişkenleri alır.
Örneğin, yetkilendirme sunucusu meta verilerinde ID-JAG profilini devre dışı bırakın
ve EMA aracısına bir geri dönüş istemcisi verin. Bu dizinden:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

Beklenen çıktı:

```text
200 ['fallback:authorization_code']
```

olmadan `fallback=`, aracı `ExtensionUnavailable` herhangi bir belirteç isteği göndermeden önce hata verir. Diğer ayarlar için bkz.
bölümündeki `build_world` gibi `world.py` ayarlar
örneğin `metadata_location`, `issue_refresh_tokens`, `include_iss`.
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->