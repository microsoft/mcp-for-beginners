# Migrasikan peer November di Python

> Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uji peer MCP lama dan baru yang dibekukan, gunakan versi 2025-11-25 hanya jika Anda mengizinkannya
dan buktikan melalui lalu lintas wire revisi mana yang dijalankan. Baca
[ringkasan pelajaran](../../README.md) terlebih dahulu.

## Prasyarat dan penyiapan

Gunakan Python 3.13.17. Di direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Di macOS/Linux, aktifkan dengan `source .venv/bin/activate` sebagai gantinya. Satu-satunya
versi yang dipatok adalah MCP SDK 2.3.0. Pengujian juga menggunakan `jsonschema`, yang sudah menjadi dependensi SDK
. Untuk menjalankannya dengan pytest, instal `"pytest>=9.2.0,<10"` juga.

## Isi folder ini

| File | Peran |
| --- | --- |
| `modern_peer.py` | Server yang dimigrasikan. `MCPServer` dari SDK 2.3.0 melayani 2026-07-28 dan masih menerima jabat tangan `initialize` . |
| `legacy_peer.py` | Server 2025-11-25 yang dibekukan. `--discover-error` menentukan cara server merespons `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, atau `silent`. |
| `broken_peer.py` | Peer yang tidak pernah merespons (`--mode silent`) atau menulis data non-JSON (`--mode garbage`). |
| `auth_error_peer.py` | Peer 2026-07-28 yang ketat dan menolak panggilan dengan -32010 kecuali `WEATHER_TOKEN=let-me-in` diatur. `--guard-discover` juga menolak probe. |
| `http_peer.py` | Peer HTTP Streamable lokal yang menjawab probe dengan 401, 403, atau 400 kosong. Hanya untuk pengujian. |
| `frozen_wire.py` | Helper JSON-RPC pustaka standar untuk peer yang dibekukan. Helper ini tidak mengimpor SDK, jadi pemutakhiran tidak dapat mengubah byte yang dikirimnya. |
| `probe_client.py` | Klien: transport yang merekam, kebijakan fallback, dan `prove_revision`. |
| `observe_learn.py` | Opsional, pengamatan eksplisit `--live` terhadap endpoint Learn publik: penemuan atau pencantuman katalog lawas yang dipilih secara independen, bukan pemanggilan alat. |
| `traces/*.jsonl` | Trace sebelum, sesudah, dan fallback yang telah dikomit. |
| `test_migration.py` | 25 pengujian offline, termasuk interpretasi bukti jarak jauh bertanggal. |

## Jalankan

Coba setiap peer. Batas waktu probe default adalah 10 detik, karena proses yang baru dimulai
`MCPServer` dapat memerlukan beberapa detik untuk mulai berjalan.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Keluaran yang diharapkan, secara berurutan:

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)

PermissionDeniedError: server/discover was refused with -32010: Permission denied: set WEATHER_TOKEN
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (no reply to server/discover within 1s)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

Perintah kedua dan keempat keluar dengan kode 1. Tambahkan `--trace my-run.jsonl` ke
perintah mana pun agar trace JSON Lines-nya tetap disimpan.

Untuk menulis ulang trace yang telah dikomit, jalankan `python -W error probe_client.py --record-traces`.
Keluaran stabil pada tingkat byte, jadi `git diff traces` tetap kosong kecuali SDK atau sebuah
peer mengubah data yang dikirim melalui wire.

Pengamatan [jarak jauh](../../remote-observations/README.md) membandingkan
peer yang dibekukan dengan endpoint publik bertanggal. Perintah jaringan memerlukan
`--live`; tidak satu pun pengujian di bawah ini menghubungi layanan tersebut.

## Verifikasi

```powershell
python -W error -m unittest -v test_migration
```

Atau, jika pytest telah diinstal, `python -m pytest -q`. Harapkan
`Ran 25 tests` dan `OK`. Seluruh
rangkaian pengujian memerlukan sekitar 20–60 detik, terutama untuk memulai proses peer. Setiap peer
berjalan secara lokal, jadi tidak memerlukan jaringan. Pengujian yang menunggu peer yang diam menggunakan
batas waktu 0,5 detik yang diteruskan oleh pengujian, dan tidak ada jeda tidur.

| Pengujian | Hal yang dibuktikan |
| --- | --- |
| `test_discover_success_runs_modern` | (a) Sebuah `DiscoverResult` memilih 2026-07-28, dan satu-satunya permintaan sebelum penggunaan alat adalah `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) Sebuah `-32022` yang dikenali dengan `data.supported` mencoba lagi satu kali menggunakan versi yang disepakati bersama dan tidak pernah mengirim `initialize`. Pengujian ini dijalankan terhadap peer SDK dan peer ketat. |
| `test_no_mutual_version_never_falls_back` | (b) Sebuah `-32022` tanpa versi yang disepakati bersama memunculkan `NoMutualVersionError`, bukan fallback. |
| `test_other_modern_errors_never_fall_back` | `-32020` dan `-32021` membuktikan bahwa peer tersebut modern, sehingga keduanya tidak pernah memicu fallback. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000, dan hasil non-discover semuanya memicu fallback, jadi fallback tidak bergantung pada satu kode kesalahan saja. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) Tidak ada balasan dalam batas waktu yang disuntikkan akan memicu fallback jika diizinkan, dan ditolak jika tidak. |
| `test_dead_peer_fails_within_the_bound` | Peer yang tidak menjawab probe maupun `initialize` gagal dalam batas waktu, dan trace tetap belum terbukti. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | Penurunan versi diam-diam gagal: klien yang mewajibkan 2026-07-28 memunculkan `DowngradeRefusedError`, dan `require_modern` memunculkan `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` tidak mengirim probe. Peer lama menjalankan `tools/call`, lalu SDK menolak balasannya dan penjaga trace menandainya. |
| `test_permission_error_on_the_probe_never_falls_back` | Kesalahan izin -32010 pada probe tidak pernah memicu `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Panggilan yang ditolak merupakan kegagalan di era modern, bukan alasan untuk menurunkan versi. Dengan token, panggilan yang sama berhasil. |
| `test_http_401_and_403_never_trigger_downgrade` | HTTP 401 dan 403 pada probe memunculkan `PermissionDeniedError` meskipun versi lawas diizinkan. |
| `test_http_empty_400_falls_back_only_when_allowed` | HTTP 400 kosong merupakan bukti versi lawas, jadi hanya memicu fallback jika diizinkan. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Menjelaskan alasan kebijakan lab ini lebih ketat: SDK 2.3.0 `mode="auto"` menurunkan versi hanya karena menerima 401. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` memvalidasi terhadap skema yang diiklankan `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Kasus negatif. Konten yang melanggar skema ditolak di kedua era. |
| `test_unsupported_feature_is_reported_not_failed` | Kapabilitas atau alat yang tidak tersedia dilaporkan sebagai `unsupported` dan tidak mengirim apa pun. |
| `test_committed_traces_prove_old_and_new` | Trace yang telah dikomit membuktikan revisi 2025-11-25 (sebelum), 2026-07-28 (sesudah), serta fallback yang disengaja. |
| `test_fresh_captures_match_the_committed_traces` | Hasil tangkapan baru sama dengan trace yang telah dikomit, sehingga perubahan diam-diam pada wire akan menggagalkan CI. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` pada `float` parameter memunculkan `InvalidSignature` saat Anda mendaftarkan alat. |
| `test_observer_refuses_legacy_without_sending_initialize` | Pengamatan modern yang gagal tidak pernah diam-diam memulai jabat tangan versi lawas. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Opt-in lawas yang terpisah merekam revisi yang disepakati dan mencantumkan halaman katalog tanpa menjalankan alat. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 dan 403 tetap menjadi kesalahan, bukan pengamatan kompatibilitas yang berhasil. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Tidak menyertakan `--live` menyebabkan kegagalan sebelum koneksi jaringan atau berkas keluaran apa pun dibuat. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | Hasil tangkapan Learn bertanggal tidak dapat lolos pemeriksaan bukti wire bulan Juli. |

Untuk memeriksa kompilasi folder ini, jalankan `python -m compileall -q .`.

Kembali ke [ringkasan pelajaran](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->