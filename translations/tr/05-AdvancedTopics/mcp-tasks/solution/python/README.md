# Python'daki Görevler

Bu ders, [MCP belirtimi 2026-07-28'i](https://modelcontextprotocol.io/specification/2026-07-28).

Şu uzantıyı etkinleştirin: `io.modelcontextprotocol/tasks` bir görev tanıtıcısı kaydedin,
yeniden başlatın ve aynı tanıtıcıyı sonuç alınana kadar sorgulayın. Önce
[dersin genel görünümünü](../../README.md) okuyun.

## Ön koşullar ve kurulum

Python 3.13.17 kullanın. Bu dizinde:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS'ta/Linux'ta, şu komutla etkinleştirin: `source .venv/bin/activate` yerine.
Tek sabitlenen bağımlılık MCP SDK 2.3.0'dır. SQLite, Python ile birlikte gelir.

## Dosyalar

| Dosya | Ne işe yarar |
| --- | --- |
| `server.py` | Rapor sunucusu. `TasksExtension` Tasks iletişim sözleşmesini sunar ve görevleri SQLite'ta depolar. |
| `client.py` | Tasks modelleri, `TaskClient`, `TasksClientExtension`, ve görev ortasında yeniden başlayan bir stdio demosu. |
| `wire_trace.py` | Sunucuyu, iki demo çağırıcısıyla bellek içi Streamable HTTP üzerinden çalıştırır ve iletişim trafiğini kaydeder. |
| `fixtures/wire-trace-2026-07-28.json` | Depoya eklenmiş iletişim izi. |
| `test_tasks.py` | Dersteki her davranış için bir tane olmak üzere 21 test [ders](../../README.md#verify-the-behavior). |

## Çalıştır

```powershell
python -W error client.py
```

İstemci, `server.py` stdio üzerinden üç kez başlatılır. Her sunucu işlemi
aynı SQLite dosyasını paylaşır; böylece üçüncü işlem, ikinci işlemin oluşturduğu bir görevi
sürdürebilir. İstemci bir JSON raporu yazdırır. Bunu
[beklenen çıktıyla](../../README.md#run-the-lab).

İstemci, durum dizinini (`.task-state`) çıkış yaparken siler. İnceleyebilmeniz için bunları korumak üzere
`tasks.db` ve `handle.json` şu komutu çalıştırın:
`python -W error client.py --keep-state`.

## İletişim izini denetleyin

```powershell
python -W error wire_trace.py --check
```

Şununla başlayan `Checked 8 exchanges` ve şununla biten bir satır bekleyin
`every request sent 2026-07-28.` Denetim ayrıca her
`tasks/*` isteğin görev kimliğini `Mcp-Name` üstbilgide taşıdığını da doğrular.

Fikstür, SDK'nın kendi istemci adını ve sürümünü kaydeder. SDK'yı yükselttikten sonra
şu komutla yeniden oluşturun: `python -W error wire_trace.py` ve göndermeden önce
farkı inceleyin.

## Doğrulayın

```powershell
python -W error -m unittest -v test_tasks
```

21 testin geçtiğini görmeyi bekleyin. Testlerin çoğu, sahte saat kullanan bellek içi bir Streamable HTTP sunucusuna karşı çalışır;
bu nedenle hiçbir şey bekletilmez ve hiçbir bağlantı noktası dinlenmez. Yeniden başlatma testi bir sunucuyu ve istemciyi kapatır, ardından aynı SQLite dosyasında
yeni bir sunucu ve istemci açar. Belgelenmiş istemci testi,
komutunu bir `client.py` alt süreç olarak çalıştırır.
alt süreç.

Aynı testleri pytest ile de çalıştırabilirsiniz:

```powershell
python -m pytest -q -p no:cacheprovider
```

Şunu bekleyin: `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->