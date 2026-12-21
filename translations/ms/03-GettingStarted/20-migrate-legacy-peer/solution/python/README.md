# Migrasikan peer November dalam Python

> Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uji peer MCP lama dan baharu yang dibekukan, dan gunakan versi sandaran 2025-11-25 hanya jika anda membenarkannya
untuknya, serta buktikan melalui trafik rangkaian semakan mana yang dijalankan. Baca
[gambaran keseluruhan pelajaran](../../README.md) dahulu.

## Prasyarat dan persediaan

Gunakan Python 3.13.17. Dalam direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Pada macOS/Linux, aktifkan dengan `source .venv/bin/activate` sebaliknya. Satu-satunya
pin ialah MCP SDK 2.3.0. Ujian juga menggunakan `jsonschema`, yang sudah disertakan sebagai kebergantungan SDK.
Untuk menjalankannya dengan pytest, pasang `"pytest>=9.2.0,<10"` juga.

## Kandungan folder ini

| Fail | Peranan |
| --- | --- |
| `modern_peer.py` | Pelayan yang telah dimigrasikan. `MCPServer` daripada SDK 2.3.0 menyediakan 2026-07-28 dan masih menerima `initialize` jabat tangan. |
| `legacy_peer.py` | Pelayan 2025-11-25 yang dibekukan. `--discover-error` menentukan cara ia menjawab `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, atau `silent`. |
| `broken_peer.py` | Peer yang tidak pernah menjawab (`--mode silent`) atau menulis data bukan JSON (`--mode garbage`). |
| `auth_error_peer.py` | Peer 2026-07-28 yang ketat dan menolak panggilan dengan -32010 melainkan `WEATHER_TOKEN=let-me-in` ditetapkan. `--guard-discover` juga menolak semakan. |
| `http_peer.py` | Peer HTTP Streamable setempat yang menjawab semakan dengan 401, 403 atau 400 kosong. Untuk ujian sahaja. |
| `frozen_wire.py` | Pembantu JSON-RPC pustaka standard untuk peer yang dibekukan. Ia tidak mengimport SDK, jadi peningkatan tidak dapat mengubah baitnya. |
| `probe_client.py` | Klien: pengangkutan yang merekodkan, dasar sandaran dan `prove_revision`. |
| `observe_learn.py` | Pemerhatian `--live` pilihan dan eksplisit pada titik akhir Learn awam: penemuan atau penyenaraian katalog legasi yang dipilih secara berasingan, bukan panggilan alat. |
| `traces/*.jsonl` | Jejak sebelum, selepas dan sandaran yang dikomitkan. |
| `test_migration.py` | 25 ujian luar talian, termasuk tafsiran bukti jauh bertarikh. |

## Jalankan

Cuba setiap peer. Tamat masa semakan lalai ialah 10 saat, kerana
`MCPServer` yang baharu dimulakan boleh mengambil masa beberapa saat.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Output yang dijangka, mengikut turutan:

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

Arahan kedua dan keempat keluar dengan kod 1. Tambahkan `--trace my-run.jsonl` pada
mana-mana arahan untuk mengekalkan jejak JSON Lines-nya.

Untuk menulis semula jejak yang dikomitkan, jalankan `python -W error probe_client.py --record-traces`.
Outputnya stabil pada peringkat bait, jadi `git diff traces` kekal kosong melainkan SDK atau
peer mengubah apa yang dihantar melalui rangkaian.

Pemerhatian [jauh](../../remote-observations/README.md) membandingkan
peer yang dibekukan dengan titik akhir awam bertarikh. Arahan rangkaiannya memerlukan
`--live`; tiada satu pun ujian di bawah menghubungi perkhidmatan itu.

## Sahkan

```powershell
python -W error -m unittest -v test_migration
```

Atau, jika pytest dipasang, `python -m pytest -q`. Jangkakan
`Ran 25 tests` dan `OK`. Set
ujian mengambil masa kira-kira 20–60 saat, kebanyakannya untuk memulakan proses peer. Setiap peer
berjalan secara setempat, jadi tidak memerlukan rangkaian. Ujian yang menunggu peer senyap menggunakan
tamat masa 0.5 saat yang diberikan oleh ujian, dan tiada jeda berlaku.

| Ujian | Perkara yang dibuktikannya |
| --- | --- |
| `test_discover_success_runs_modern` | (a) Klien `DiscoverResult` memilih 2026-07-28, dan satu-satunya permintaan sebelum penggunaan alat ialah `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) Ralat `-32022` yang dikenali `data.supported` mencuba semula sekali dengan versi yang dipersetujui bersama dan tidak pernah menghantar `initialize`. Ujian ini dijalankan terhadap peer SDK dan peer yang ketat. |
| `test_no_mutual_version_never_falls_back` | (b) Klien `-32022` tanpa versi yang dipersetujui bersama menimbulkan `NoMutualVersionError`, bukannya menggunakan versi sandaran. |
| `test_other_modern_errors_never_fall_back` | `-32020` dan `-32021` membuktikan peer itu moden, jadi kedua-duanya tidak pernah mencetuskan penggunaan versi sandaran. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 dan hasil bukan penemuan semuanya menyebabkan penggunaan versi sandaran, jadi tindakan itu bukan berdasarkan satu kod ralat sahaja. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) Tiada balasan dalam tempoh tamat masa yang disuntik menyebabkan penggunaan versi sandaran jika dibenarkan, dan ditolak jika tidak. |
| `test_dead_peer_fails_within_the_bound` | Peer yang tidak menjawab semakan mahupun `initialize` gagal dalam had masa, dan jejaknya kekal tanpa bukti. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | Penurunan taraf secara senyap gagal: klien yang memerlukan 2026-07-28 menimbulkan `DowngradeRefusedError`, dan `require_modern` menimbulkan `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` tidak menghantar semakan. Peer lama menjalankan `tools/call`, kemudian SDK menolak balasan itu dan pengawal jejak menandainya. |
| `test_permission_error_on_the_probe_never_falls_back` | Ralat kebenaran -32010 pada semakan tidak pernah mencetuskan `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Panggilan yang ditolak ialah kegagalan dalam era moden, bukannya alasan untuk menurunkan taraf. Dengan token, panggilan yang sama berjaya. |
| `test_http_401_and_403_never_trigger_downgrade` | HTTP 401 dan 403 pada semakan menimbulkan `PermissionDeniedError` walaupun penggunaan versi legasi dibenarkan. |
| `test_http_empty_400_falls_back_only_when_allowed` | HTTP 400 kosong ialah bukti legasi, jadi penggunaan versi sandaran hanya berlaku jika dibenarkan. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Menerangkan sebab dasar makmal lebih ketat: SDK 2.3.0 `mode="auto"` menurunkan taraf apabila menerima 401 tanpa butiran lain. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` mengesahkan kesahihan terhadap yang diiklankan `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Kes negatif. Kandungan yang melanggar skema ditolak dalam kedua-dua era. |
| `test_unsupported_feature_is_reported_not_failed` | Keupayaan atau alat yang tiada dilaporkan sebagai `unsupported` dan tiada apa-apa dihantar. |
| `test_committed_traces_prove_old_and_new` | Jejak yang dikomitkan membuktikan 2025-11-25 (sebelum), 2026-07-28 (selepas), serta penggunaan versi sandaran yang disengajakan. |
| `test_fresh_captures_match_the_committed_traces` | Tangkapan baharu sepadan dengan jejak yang dikomitkan, jadi perubahan senyap pada trafik rangkaian akan menyebabkan CI gagal. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` pada `float` parameter menimbulkan `InvalidSignature` semasa anda mendaftarkan alat itu. |
| `test_observer_refuses_legacy_without_sending_initialize` | Pemerhatian moden yang gagal tidak pernah memulakan jabat tangan legasi secara senyap. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Pilihan legasi yang berasingan merekodkan versi yang dirundingkan dan menyenaraikan halaman katalog tanpa melaksanakan alat. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 dan 403 kekal sebagai ralat, bukannya pemerhatian keserasian yang berjaya. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Tidak menyertakan `--live` menyebabkan kegagalan sebelum sebarang sambungan rangkaian atau fail output dibuat. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | Tangkapan Learn bertarikh tidak dapat melepasi gerbang bukti wayar Julai. |

Untuk menyemak kompilasi folder ini, jalankan `python -m compileall -q .`.

Kembali ke [gambaran keseluruhan pelajaran](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->