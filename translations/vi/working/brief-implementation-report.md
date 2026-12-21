# Báo cáo triển khai: khoảng trống đưa vào sản xuất

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Ngày báo cáo:** 2026-12-05.
**Tóm tắt:** “MCP cho người mới bắt đầu: những điểm khóa học hiện tại chưa đáp ứng để đưa vào sản xuất”,
được kiểm tra `063e064` so với bản ổn định 2026-07-28.
**Nhánh nền:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Phạm vi:** Các nguồn tiếng Anh trong mô-đun 00–12, tài liệu gốc và CI. Không chỉnh sửa tệp nào trong
`translations/` hoặc `translated_images/` .

> [!NOTE]
> Báo cáo này thay thế các tuyên bố về khoảng trống chưa được giải quyết trong
> [bản kiểm kê di trú 2026-07-28](mcp-2026-07-28-migration.md) khi hai tài liệu
> không thống nhất. Bản kiểm kê đó được giữ nguyên như lịch sử kiểm toán có ghi ngày.

## Cách đọc kết quả

**Cổng kiểm tra client/server còn thiếu hiện đã được triển khai.** Đối chiếu kế hoạch
vào ngày 5 tháng 12 cho thấy cổng kiểm tra ban đầu chỉ kiểm tra server. Phần tiếp theo
bổ sung toàn bộ 32 kịch bản client bắt buộc từ upstream và một client âm tính, với
bằng chứng được lưu lại. 36 hàng trong ma trận đạt OK theo tiêu chí/fixture
giáo dục bên dưới, không phải chứng nhận sẵn sàng đưa vào sản xuất. Năm lỗi server chuẩn tắc
đã được khắc phục; **29 lỗi vẫn được ghi nhận rõ ràng là chưa
được triển khai trong phạm vi bài học**.

- **Đã kiểm thử** nghĩa là có kiểm thử được lưu trong kho mã để kiểm tra hành vi và kiểm thử đó đã đạt trong
  môi trường bên dưới.
- **Được giảng dạy** nghĩa là bài học giải thích quy tắc, nhưng không có ví dụ nào trong khóa học cung cấp bề mặt
  có thể thực thi. Lý do được nêu rõ.
- **CHƯA XÁC MINH** nghĩa là một lượt kiểm tra chưa được chạy, kèm theo lý do.
- Trạng thái OK trong ma trận khoảng trống nghĩa là hành động được đề xuất trong bản tóm tắt đã
  được thực hiện và fixture hoặc kiểm thử tương ứng đã đạt. Điều đó không chứng nhận mọi
  triển khai trong khóa học.

## Môi trường

| Công cụ | Phiên bản đã dùng | Mục tiêu của kho mã |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (không có trên máy dựng; CHƯA XÁC MINH trên bản vá chính xác) |
| `mcp` (SDK Python) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| SDK .NET | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Kiểm tra tính phù hợp upstream | `@modelcontextprotocol/conformance@0.2.0-alpha.12` tại `c37eec8` | Xem [ghim phiên bản tương thích](#open-decisions-and-defaults) |

Tất cả lượt chạy cục bộ đều dùng Windows 11. Việc khôi phục gói dùng một mirror nội bộ, vì vậy
việc khôi phục công khai từ npm hoặc PyPI CHƯA ĐƯỢC XÁC MINH.

Môi trường cục bộ nêu trên khác với
[các lượt chạy GitHub Actions đã quan sát](#observed-github-actions). Các
[quan sát từ xa có ghi ngày](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
dùng cùng một client Python, không có thông tin xác thực hay lời gọi công cụ.

## Tái hiện Mục 10

| Lệnh | Kết quả |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 kiểm thử đạt, bao gồm chấp nhận Origin localhost/127.0.0.1 và từ chối Origin bên ngoài |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 kiểm thử đạt |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 lượt đạt |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 lượt đạt |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 lượt đạt |

Cả năm lệnh đều được chạy lại vào ngày 5 tháng 12 sau các thay đổi về quan sát từ xa.
Sau thay đổi về Origin vòng lặp cục bộ, các kiểm thử giao thức 3.17 và cả hai lượt chạy server
upstream đều được chạy lại: server bài học có 29 lỗi đã biết, 0 lỗi ngoài dự kiến và 0 kiểm tra nền cũ
bị lỗi; fixture tham chiếu đạt toàn bộ 37 kịch bản bắt buộc
mà không cần đường nền. Bộ kiểm thử di trú mở rộng cũng đạt riêng **25 kiểm thử,
21 kiểm thử con**; năm kiểm thử quan sát chỉ dùng vòng lặp cục bộ hoặc khung dữ liệu đã cố định.

Phép thăm dò mức sẵn sàng HTTP 3.18 không còn hết thời gian chờ trong lần chạy đầu tiên khi máy chưa khởi động nóng. Bản sửa
nằm trong [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
không có xác nhận nào bị nới lỏng.

### CI mẫu và bộ kiểm thử ngôn ngữ

Bộ chạy mẫu là [`samples_ci.py`](../../../.github/scripts/samples_ci.py), được điều khiển
bởi [`samples.json`](../../../.github/samples.json). Các kiểm thử đơn vị của chính nó đều đạt (55 lượt OK,
bao gồm việc chọn bộ kiểm thử di trú ngoại tuyến khi bản chụp từ xa thay đổi).
Đây là kết quả theo từng bộ kiểm thử, không phải tỷ lệ đạt của toàn khóa học.

| Hệ sinh thái | Kết quả | Chưa chạy và lý do |
| --- | --- | --- |
| npm (TypeScript) | Đạt | Không có |
| pip (Python) | Đạt | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` CHƯA XÁC MINH (cần máy chủ AI Toolkit). Lệnh chạy bộ kiểm thử của Mô-đun 05 đạt (33 lượt đạt), nhưng chưa xác minh cài đặt CI vì mirror chậm cập nhật `openai==3.61.0`, một ghim phiên bản Dependabot upstream |
| NuGet (.NET) | Đạt | Không có |
| Maven (Java) | Đạt | Không có |
| Cargo (Rust) | Đạt | `03-llm-client` và `06-http-streaming` máy chủ HTTP cần trình biên dịch C để chạy `ring`/`aws-lc-sys`; CHƯA XÁC MINH trên máy này |
| Kiểm tra tính phù hợp upstream | Các lượt chạy cục bộ tiếp theo: 32 kịch bản client bắt buộc đạt (402 lượt kiểm tra); 37 kịch bản máy chủ fixture bắt buộc đạt; cả hai phép kiểm soát âm tính đều thất bại đúng như dự kiến; server chuẩn tắc có 29 lỗi đã biết, 0 lỗi ngoài dự kiến, 0 lỗi cũ | GitHub Actions trước đó tại `def2bac38` chỉ kiểm tra server và 34 lỗi chuẩn tắc; lượt chạy này không xác nhận phần tiếp theo |

Một lệnh `pytest` trần `05-AdvancedTopics` trong
trước đây thu thập các thư mục lab `client.py` một cách đệ quy, nơi `server.py` và
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) tên bị trùng.
giờ giới hạn phạm vi
`unittest` ở bộ kiểm thử của mô-đun, khớp với lệnh CI. Các lab vẫn giữ lệnh riêng.

### GitHub Actions đã quan sát

Lượt chạy [kiểm tra tính phù hợp](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
hoàn tất thành công vào **2026-12-05 lúc 01:58:02 UTC** cho
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. Nhật ký cho thấy:

- Server chuẩn tắc: 34 lỗi đã biết được ghi nhận làm đường nền, 0 lỗi ngoài dự kiến, 0 lỗi cũ.
- Server fixture: không có kiểm tra bắt buộc nào thất bại.
- Fixture âm tính: mã thoát 1 đúng ở ba lượt kiểm tra phiên bản được dự kiến.

Lượt chạy [CI mẫu](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
cho cùng bản sửa đổi đó hoàn tất thành công vào **2026-12-05 lúc 02:08:12 UTC**:
toàn bộ **58 tác vụ** đều thành công (phần chọn cộng thêm 57 tác vụ mẫu). Bao gồm
các kiểm thử xác thực TypeScript, trình điều khiển wire, Python/các hợp đồng .NET và bộ kiểm thử Java/Rust.
Quy trình chạy trên `ubuntu-24.04`; năm tác vụ ngôn ngữ của bài học 3.20, bao gồm
các kiểm thử quan sát từ xa ngoại tuyến mới, đều đạt. Đây là kết quả của các tác vụ trong quy trình
chứ không phải tỷ lệ đạt của các trường hợp kiểm thử trên toàn khóa học.

Các lượt chạy này thay thế bằng chứng trước đó tại `da9ffd081`, bao gồm cả
lưu ý trước đây về việc chờ xác minh trên Linux. Chúng chỉ xác nhận bản sửa đổi đã nêu;
một tác vụ đang chờ hoặc lượt đạt của bản sửa đổi trước đó đều không chứng nhận một commit mới hơn.

### Tiếp tục kiểm tra tính phù hợp, ngày 5 tháng 12

Cổng kiểm tra [client mới](../.github/conformance/README.md#sdk-client-and-negative-client)
không có đường nền lỗi. Cả 32 kịch bản bắt buộc đều đạt, bao gồm các trường hợp
issuer âm tính, nâng cấp phạm vi, siêu dữ liệu, phản chiếu tiêu đề và MRTR.
Bảy kịch bản thông tin bổ sung được ghi rõ là không được trình điều khiển này hỗ trợ,
và các lỗi upstream tương ứng được lưu riêng.

Client thiếu siêu dữ liệu chỉ thất bại ở
`request-metadata:sep-2575-client-populates-meta`. Bảy kiểm thử runner bao quát
kết quả bị thiếu, lượt đạt ngoài dự kiến và lỗi sai. Hai kiểm thử gateway thực
bao quát luồng subscription đã sửa và siêu dữ liệu danh tính. Cả năm lệnh §10
vẫn giữ nguyên số lượt đạt đã ghi nhận sau các thay đổi.

Đường nền chuẩn tắc giảm từ 34 xuống 29 sau khi sửa phản hồi listen có đệm
, bổ sung siêu dữ liệu phiên bản replica và chỉ cho phép Origin vòng lặp cục bộ
trong các cổng ngôn ngữ HTTP 3.17.
Mỗi mục còn lại đều được đánh dấu `not implemented in lesson scope`;
ví dụ gồm hai công cụ không cung cấp các khả năng fixture upstream đó.
Riêng fixture tham chiếu đầy đủ đạt cả 37 kịch bản server bắt buộc
mà không cần đường nền. Kết quả fixture đó không chứng nhận ví dụ trong bài học.

Bản giả lập client `json-schema-ref-no-deref` được ghim phiên bản yêu cầu một vòng đời cũ hơn được
chọn rõ ràng. Việc đạt kiểm thử chứng minh khả năng `$ref` xử lý an toàn, không chứng minh hỗ trợ wire tháng Bảy
. Trình điều khiển ghi lại ngoại lệ đó cùng với các bằng chứng wire khác.

## Ma trận khoảng trống đã cập nhật

Mỗi hàng giữ nguyên cách diễn đạt của bản tóm tắt về lĩnh vực đó. Số dòng trong bản tóm tắt đề cập
đến commit đã được kiểm toán.

| Lĩnh vực đặc tả | Trước đây | Hiện tại | Bằng chứng | Phần còn lại hoặc điểm nghẽn |
| --- | --- | --- | --- | --- |
| Phong bì yêu cầu hiện đại và lỗi phiên bản | OK | OK | Phong bì có chú thích trong [server đầu tiên](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) kiểm tra `-32022` cùng `supported`/`requested` | Không có |
| Client có phải khám phá trước không? | SAI | OK | [Inspector](../03-GettingStarted/13-mcp-inspector/README.md) giờ ghi “client này khám phá trước” và hiển thị hai yêu cầu đầu tiên hợp lệ; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) gửi `tools/list` làm yêu cầu hiện đại đầu tiên trong năm ngôn ngữ | Không có |
| Trường nhận dạng so với xác thực | KHÔNG NHẤT QUÁN | OK | [Bảo mật](../02-Security/README.md) và [Các khái niệm cốt lõi](../01-CoreConcepts/README.md) đều thống nhất: danh tính là SHOULD và là quy ước của ví dụ. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Không có |
| Tương thích stdio và cơ chế dự phòng | HỜI HỢT | OK | Các peer đã cố định trong [bài học 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 kiểm thử, bao gồm các biện pháp bảo vệ quan sát từ xa) cùng các cổng TypeScript, C#, Rust và Java. Lỗi quyền được tách riêng khỏi cơ chế dự phòng | Quan sát từ xa không chứng nhận hỗ trợ July trên môi trường lưu trữ |
| Không có session; handle do server cấp | OK | OK | Cách diễn đạt “vé xác nhận quyền” trong [3.17](../03-GettingStarted/17-stateless-core/README.md); handle của bên gọi A bị từ chối khi bên gọi B sử dụng [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Không có |
| Tiêu đề HTTP bắt buộc và GET lỗi thời | OK | OK | Các trường hợp tiêu đề âm tính được dùng lại trong [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), bao gồm `test_tools_list_without_mcp_name_passes` | Không có |
| Phản chiếu tham số tùy chỉnh và chính sách gateway | HỜI HỢT | OK | [Lab gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md): không có bí mật, có chú thích `region`,/chú thích hợp lệ và không hợp lệ, phần thân không khớp; Python (44 kiểm thử) và [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | Chính sách APIM tùy chọn chưa được áp dụng lên gateway đang hoạt động (CHƯA XÁC MINH; không có tài nguyên trả phí) |
| Phản hồi SSE bị loại bỏ, thử lại | HỜI HỢT | OK | Các kiểm thử phản hồi bị loại bỏ của gateway (ID yêu cầu mới không lặp lại thao tác ghi); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [dấu vết realtime](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Dấu vết realtime dùng các phương tiện truyền tải trong bộ nhớ |
| Subscription so với thông báo yêu cầu | HỜI HỢT | OK | [Bài học 3.19](../03-GettingStarted/19-subscriptions/README.md): xác nhận, bộ lọc, ID subscription, ngắt rồi lắng nghe lại, `test_graceful_close_then_relisten_and_refetch`; [trình ghi wire](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | chỉ Python |
| Trường cache và thứ tự công cụ ổn định | OK | OK | Các kiểm tra 3.17; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Không có |
| Cache riêng tư, phân trang, hiệu quả kinh tế của prompt cache | HỜI HỢT | OK | [Lab caching](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: bộ đếm khi chưa có cache/khi có cache/và khi hết hạn, con trỏ khác nhau, chuyển đổi bên gọi, một lần `listChanged` vô hiệu hóa, MRTR không bao giờ được lưu vào cache, độ ổn định tiền tố prompt được đo riêng); [Bản chuyển thể TypeScript](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Độ ổn định tiền tố prompt được đo bằng byte, không phải lượt cache hit của nhà cung cấp |
| Lỗi tài nguyên và lỗi dành riêng | OK | OK | Bảng tham khảo nhanh về lỗi trong [hướng dẫn ngày 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) bao quát `-32021`, máy chủ cũ `-32002` và dải dành riêng | Không có |
| Các phương thức đã bị xóa và Logging đã lỗi thời | OK | OK | Ghi chú về cấp độ nhật ký trên thẻ tham khảo; `ping` và `logging/setLevel` trả về `404` kèm `-32601` trong [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Không có |
| Truyền dấu vết qua chặng MCP | SƠ SÀI | OK | W3C `traceparent`/`tracestate`/`baggage` các xác nhận trong kiểm thử gateway; dấu vết được tương quan qua hai tiến trình trong [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Không chạy backend xuất dữ liệu |
| MRTR và `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) từ chối giá trị không xác định và giới hạn phạm vi của “không có nghĩa là đầy đủ” cho các peer đời cũ hơn | Không có |
| Gợi ý URL-mode | SƠ SÀI | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): đích đến chính xác, sự đồng ý, không tải trước, không có bí mật trong các khung, thử lại để xác định kết quả, không `elicitation/complete`; tương đương Java [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Không khởi chạy trình duyệt; đích đến là một fixture loopback |
| Roots/Sampling dưới dạng các khái niệm tương thích | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) giữ nguyên URL và chuyển hướng; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) đưa ra các đối số tường minh trước; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) là “Gọi trực tiếp một mô hình” | Không có |
| Thương lượng tiện ích mở rộng tổng quát | SƠ SÀI | OK | Cùng một yêu cầu, có và không có tiện ích mở rộng trong [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) và [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); phương án dự phòng khi EMA không hỗ trợ | Không có |
| Chính sách phát hành tiện ích mở rộng | LỖI THỜI | OK | Experimental, Beta và Stable, cùng mức hỗ trợ ở cấp gói, giao thức và host, trong [hướng dẫn ngày 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Không có |
| Async Tasks | SƠ SÀI | OK | [phòng thực hành Tasks](../05-AdvancedTopics/mcp-tasks/README.md): tùy chọn tham gia, tác vụ tức thời so với tác vụ nền, khởi động lại, thăm dò với độ lệch ngẫu nhiên, `tasks/update`, kết quả cuối cùng, ý định hủy, gọi sai; Python (21 bài kiểm thử) và C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Đặc tả Tasks được cố định tại `ext-tasks@cc9aaac`; không có phòng thực hành Tasks cho TypeScript hoặc Rust |
| MCP Apps | OK | OK | So sánh host không có giao diện người dùng trong [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Không có |
| Xác thực do doanh nghiệp quản lý và tiện ích mở rộng M2M | THIẾU | OK | [Nội dung tự chọn cho doanh nghiệp](../05-AdvancedTopics/mcp-enterprise-auth/README.md): bảy bản ghi HTTP, Python (33 bài kiểm thử) và TypeScript (13); ba đối tượng người dùng riêng biệt, từ chối đối tượng sai và phương án dự phòng khi không hỗ trợ | Chỉ có issuer cục bộ: Entra và Okta thực, xác nhận SAML và fixture của `server/discover` CHƯA ĐƯỢC XÁC MINH |
| Skills, Server Cards, Events | THIẾU | OK | [Trang so sánh](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) kèm giai đoạn và ngày; một nội dung tự chọn có phạm vi giới hạn trong [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 bài kiểm thử); kiểm tra card và skill trong [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Skills chỉ được kiểm thử phía host |
| OAuth, metadata tài nguyên, CIMD/DCR | OK | OK | Thứ tự đăng ký được nêu trong [Bảo mật](../02-Security/README.md); kiểm thử dự phòng DCR được giữ lại | Không có |
| Kiểm tra nhầm lẫn RFC 9207 | OK | OK | Bài học liên kết đến trường hợp `flow.test.ts` và nêu tên ba issuer | Không có |
| Phạm vi và xác thực tăng cường | SƠ SÀI | OK | Hợp nhất các phạm vi, số lần thử lại có giới hạn, từ chối thì giữ quyền truy cập hiện có: kiểm thử xác thực tăng cường ở gateway | Không có luồng trình duyệt PKCE (CHƯA ĐƯỢC XÁC MINH) |
| Refresh token và khám phá issuer dựa trên đường dẫn | SƠ SÀI | OK | Thứ tự khám phá issuer theo đường dẫn và refresh token bị từ chối trong các kiểm thử doanh nghiệp; cả hai đều không mở rộng quyền truy cập | Không có |
| Chuyển tiếp token, deputy, SSRF, đánh cắp handle | OK | OK | “Chiếm quyền state-handle” cho các endpoint hiện đại trong [Bảo mật](../02-Security/README.md) | Không có |
| Đầu độc công cụ, đầu ra công cụ bị chèn nội dung, chuỗi cung ứng | SƠ SÀI | OK | Cổng kiểm tra ngoại tuyến trong [khám phá-so-với-tin cậy](../06-CommunityContributions/discover-vs-trust/README.md): mô tả bị thay đổi thì cần phê duyệt mới, đầu ra vẫn là dữ liệu; các kiểm tra thiết kế công cụ | Không có |
| Đăng ký/khám phá/xuất bản | SƠ SÀI | OK | Cục bộ `server.json` được xác thực theo lược đồ đã ghim; danh tính gói và namespace được đối chiếu; không gửi lên công khai | Không có |
| Inspector, hợp đồng và hồi quy | SƠ SÀI | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) hiện bao gồm 32 tình huống bắt buộc cho client SDK và 37 tình huống bắt buộc cho máy chủ fixture, bản ghi giao thức được lưu giữ và các kiểm soát âm xác nhận lỗi chính xác cho cả hai vai trò; [kết quả theo dõi](#conformance-follow-up-december-5) | Máy chủ chuẩn vẫn giữ 29 kiểm tra được gắn nhãn `not implemented in lesson scope`; kết quả sạch của fixture không chứng nhận máy chủ đó. Một mock client upstream được ghi rõ là phiên bản cũ; driver này không hỗ trợ bảy tình huống chỉ mang tính thông tin. Inspector 2.17.0 vẫn CHƯA ĐƯỢC XÁC MINH |
| Mở rộng quy mô, serverless và chi phí/độ trễ | SƠ SÀI | OK | [Phòng thực hành hai bản sao](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): các tiến trình riêng biệt, kho lưu trữ dùng chung, bản sao được tái sử dụng, độ trễ và dấu vết được tương quan (7 bài kiểm thử) | Việc triển khai ACA là nội dung tự chọn, không được chạy (CHƯA ĐƯỢC XÁC MINH; có phí) |
| Thiết kế công cụ và kết quả có cấu trúc | SƠ SÀI | OK | [Thiết kế công cụ](../08-BestPractices/tool-design/README.md) (37 bài kiểm thử): đầu ra dạng mảng và vô hướng, lỗi lược đồ, kết hợp có giới hạn, chỉ cục bộ `$ref` | Việc chọn công cụ của mô hình dùng stub xác định, không dùng mô hình trực tiếp |
| Con trỏ phân trang rỗng | OK | OK | Con trỏ rỗng và con trỏ bị lược bỏ được kiểm thử riêng trong [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Không có |
| Di chuyển giữa các ngôn ngữ | KHÔNG NHẤT QUÁN | OK | Một [bản ghi giao thức dùng chung](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [thẻ](../../../03-GettingStarted/20-migrate-legacy-peer/cards) cho mỗi ngôn ngữ; [ma trận khả năng](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) với [các bản ghi Learn có ngày](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) và một phép thăm dò hiện đại dự kiến là không được hỗ trợ | Go và Ruby chỉ có ghi chú tham khảo; các bản sửa đổi được lưu trữ trên Foundry vẫn CHƯA ĐƯỢC XÁC MINH |
| Hướng dẫn cộng tác viên và tính mới của bằng chứng | LỖI THỜI | OK | [AGENTS.md](../AGENTS.md) dùng các mục 00–12, hàng C# 2.4.1 và quy tắc thay thế rõ ràng | Không có |

## Mức độ bao phủ của danh sách kiểm tra chuẩn tắc

| Mục trong danh sách kiểm tra | Bài học | Kiểm thử | Kết quả |
| --- | --- | --- | --- |
| M1 Không có session; handle không phải là thông tin xác thực | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Bảo mật](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (caller B bị từ chối handle của caller A); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Đã kiểm thử |
| M2 Không khởi tạo; mỗi yêu cầu `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [máy chủ đầu tiên](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Đã kiểm thử |
| M3 `server/discover`; quy tắc thăm dò stdio | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) và cổng | Đã kiểm thử |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Đã kiểm thử (Python) |
| M5 Không có `ping`/`logging/setLevel`; mỗi yêu cầu `logLevel` | [hướng dẫn ngày 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Đã kiểm thử |
| M6 Tasks tùy chọn tham gia; lấy/cập nhật/hủy | [phòng thực hành Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Đã kiểm thử |
| M7 MRTR `input_required`, ID mới, trạng thái ràng buộc dạng opaque | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Đã kiểm thử |
| M8 `resultType`; giá trị không xác định bị từ chối; chỉ chấp nhận giá trị vắng mặt với peer đời cũ hơn | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Đã kiểm thử |
| M9 Không tiếp tục SSE; ID mới; an toàn phát lại ở cấp ứng dụng | [Phòng thực hành gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sidecar](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Đã kiểm thử |
| m1 Thương lượng tiện ích mở rộng | [phòng thực hành Tasks](../05-AdvancedTopics/mcp-tasks/README.md), [nội dung tự chọn Beta](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Đã kiểm thử |
| m2 Khóa dấu vết W3C trong `_meta` | [Phòng thực hành gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md), [hai bản sao](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Đã kiểm thử |
| m3 Thứ tự `tools/list` xác định | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Đã kiểm thử |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; không phải thông tin xác thực | [Phòng thực hành gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Đã kiểm thử |
| m5 `ttlMs`/`cacheScope`; bộ nhớ đệm riêng tư; TTL không phải là thăm dò | [Phòng thực hành bộ nhớ đệm](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Đã kiểm thử |
| m6 Tài nguyên bị thiếu `-32602`; chấp nhận phiên bản cũ `-32002` | [hướng dẫn ngày 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` đã kiểm thử; việc chấp nhận `-32002` được hướng dẫn (không có fixture máy chủ tài nguyên cũ) |
| m7 RFC 9207 `iss` | [Bảo mật](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; các kiểm thử doanh nghiệp | Đã kiểm thử |
| m8 DCR `application_type` | [Bảo mật](../02-Security/README.md), [bản ghi doanh nghiệp 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` kiểm thử DCR; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Đã kiểm thử |
| m9 Thông tin xác thực được khóa theo issuer | [Bảo mật](../02-Security/README.md) | `flow.test.ts`; kiểm thử Python và TypeScript cho doanh nghiệp | Đã kiểm thử |
| m10 JSON Schema 2020-12; mọi giá trị JSON; không dùng mạng `$ref`; thành phần kết hợp có giới hạn | [Thiết kế công cụ](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); kiểm thử lược đồ đầu ra 3.20 | Đã kiểm thử |
| m11 Không `elicitation/complete`; chế độ URL cho đầu vào nhạy cảm | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Đã kiểm thử |
| m12 Phân bổ lỗi | [hướng dẫn ngày 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` gateway, `-32021` Tasks, `-32022` 3.17 | Đã kiểm thử; hướng dẫn “không bao giờ phát ra `-32002` hoặc `-32042`” |
| D1 Roots, Lấy mẫu, Ghi nhật ký giao thức | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Đã kiểm thử các phương án thay thế: từ chối rõ ràng handle trong `test_advanced.py`; theo từng yêu cầu `logLevel` trong [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Đã kiểm thử các phương án thay thế; hướng dẫn ngày đủ điều kiện 2027-07-28, không hứa sẽ gỡ bỏ |
| D2 HTTP+SSE cũ | [hướng dẫn ngày 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Legacy trần `404` trong `05-AdvancedTopics/tests/conftest.py` | Đã kiểm thử |
| D3 Lấy mẫu `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Không có | Được hướng dẫn: hiện không có mẫu nào gửi Sampling |
| D4 Chỉ tương thích DCR | [Bảo mật](../02-Security/README.md) | Giữ lại kiểm thử dự phòng DCR | Đã kiểm thử |
| Giới hạn số của PR 2710 | [hướng dẫn ngày 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Không có | Được hướng dẫn: sửa lỗi trình tạo lược đồ, không ảnh hưởng bề mặt runtime |
| Vòng đời SEP-2596, quy trình SEP-1850 | [hướng dẫn ngày 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Không có | Được trình bày như một quy trình, không phải RPC |
| Token làm mới SEP-2207 | [Tự chọn cho doanh nghiệp](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Từ chối kiểm thử token làm mới | Đã kiểm thử |
| Tích lũy scope SEP-2350 | [Phòng thực hành gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Kiểm thử nâng cấp xác thực | Đã kiểm thử |
| Thứ tự metadata AS SEP-2351 | [Tự chọn cho doanh nghiệp](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Kiểm thử issuer có đường dẫn | Đã kiểm thử |
| Danh sách trong PR 2463 = tập hợp được ủy quyền, có thể rỗng | [hướng dẫn ngày 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [phòng thực hành caching](../04-PracticalImplementation/caching/README.md) | Chuyển đổi caller trong `test_caching.py` | Được hướng dẫn; kiểm thử danh sách theo từng caller, nhưng không kiểm thử danh sách được ủy quyền rỗng |
| Phân trang: cursor rỗng, một scope, jitter/backoff | [Phân trang](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Đã kiểm thử |
| Hủy và đóng khung HTTP | [Tính năng giao thức](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` rỗng) | Đã kiểm thử |
| Tín hiệu duy trì kết nối SSE, `X-Accel-Buffering: no` | [Tính năng giao thức](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Đã kiểm thử |
| Vòng đời stdio, tắt máy, tính duy nhất của request ID | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [realtime](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | Kiểm thử đóng stdin; kiểm thử request ID trong [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Đã kiểm thử |
| Không để lộ bí mật trong biểu mẫu; Roots không thực thi; completions giới hạn ở 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Kiểm thử bí mật trong frame trong `test_url_mode.py` | Đã kiểm thử biểu mẫu; giới hạn 100 được hướng dẫn (không có mẫu khóa học nào triển khai completion) |
| SEP-2484 là một cổng SEP | [README về tính phù hợp](../.github/conformance/README.md) | Không có | Được hướng dẫn |
| Phần mở rộng: Apps (Ổn định) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Dự án host Apps hiện có | Được hướng dẫn cùng phần so sánh host không có giao diện người dùng |
| Phần mở rộng: EMA, Client Credentials (Ổn định) | [Tự chọn cho doanh nghiệp](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Đã kiểm thử (issuer cục bộ) |
| Phần mở rộng: Tasks (Beta) | [Phòng thực hành Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` là task ID; hủy không đồng nghĩa với hoàn tất | Đã kiểm thử |
| Phần mở rộng: Skills, Server Cards, Events (Beta) | [Trang so sánh](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Đã kiểm thử (tự chọn) |
| Phần mở rộng: Thử nghiệm | [Trang so sánh](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Không có | Được hướng dẫn: ghim bản sửa đổi, chỉ dành cho nội dung tự chọn |

## Tóm tắt thay đổi

| Mục ngắn | Hạng mục | Nội dung thay đổi | Tệp | Kiểm thử | Kết quả |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Khoảng trống 1: caching riêng tư | Client cache hai principal; một lần `listChanged` vô hiệu hóa; MRTR không bao giờ được cache | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Đạt |
| §1, §6.2 | Khoảng trống 2: lắng nghe và khôi phục | Bài học 3.19 với hai luồng đã ghi lại, lắng nghe lại và khóa thao tác | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Đạt |
| §1, §6.3 | Khoảng trống 3: Tasks bền vững | Phòng thực hành Tasks bằng Python và C# (gói Tasks 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Đạt |
| §1, §6.5 | Khoảng trống 4: gateway | `x-mcp-header` phản chiếu, chính sách xác thực, nâng cấp xác thực và trace W3C | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Đạt |
| §1, §6.7 | Khoảng trống 5: cổng di trú | Bài học 3.20 với các peer được cố định phiên bản bằng năm ngôn ngữ | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Đạt |
| §2 | Thẻ di trú SDK | Thẻ TypeScript, Python, C#, Rust và Java; Go/ghi chú tham khảo Ruby; ghi chú về bậc và công cụ | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | Các bộ kiểm thử bài học 3.20 | Đạt |
| §2, §4 | C# 2.4.1 | Các phiên bản ghim được chuyển từ 2.4.0 sau các lượt chạy hồi quy; đã thêm gói Tasks | `.csproj` các tệp trong mô-đun 03–05 | Bộ kiểm thử NuGet | Đạt |
| §3 | Các hàng trong ma trận khoảng trống | Cả 36 hàng hiện đều OK, kèm ghi chú về các điểm còn lại | Xem [ma trận khoảng trống](#updated-gap-matrix) | Như đã liệt kê | Đạt |
| §4 | Kiểm tra mức độ sẵn sàng 3.18 | Kiểm tra chờ phản hồi thực; không nới lỏng khẳng định nào | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | chạy §10 | Đạt |
| §4 | Tương đương Java và Rust | Java 3.17 chỉ có phần lõi/fixture 3.18 và bản chuyển cổng peer cũ Java 3.20; Rust 3.17 với lựa chọn Discover | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Bộ kiểm thử Maven và Cargo | Đạt |
| §4 | Các lưu ý về dịch vụ hosted | Các trang Foundry nêu rõ rằng không có xác nhận về bản sửa đổi của endpoint hosted | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Không có (văn xuôi) | Hoàn tất |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Đã loại bỏ nhãn điều hướng cũ, giữ nguyên URL; viết lại các câu về vòng đời | README bài học | Không có (văn xuôi) | Hoàn tất |
| §5 | Realtime và sidecar | “Hỏi lại sau”, “báo tôi khi có thay đổi”, “cho tôi biết tiến độ” được đặt cạnh nhau, mỗi trường hợp có một trace lỗi | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Đạt |
| §6.4 | Sự đồng ý trong chế độ URL | Chế độ biểu mẫu so với URL, đích chính xác, sự đồng ý, không prefetch, thử lại để biết kết quả | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Đạt |
| §6.6 | Discover không đồng nghĩa với đáng tin cậy | Registry, Server Cards, `server/discover` và `tools/list` được so sánh; cục bộ `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Đạt |
| §6.8 | Tự chọn cho doanh nghiệp | Ủy quyền của người dùng, M2M, EMA ID-JAG, ba đối tượng nhận, phương án dự phòng | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Đạt |
| §6.9 | Hai bản sao | Các tiến trình riêng biệt, kho dùng chung, bản sao được tái sử dụng, độ trễ và trace | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Đạt; ACA CHƯA ĐƯỢC XÁC MINH |
| §3 | Thiết kế công cụ | Kết quả có cấu trúc và an toàn lược đồ | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Đạt |
| §3 | Phần mở rộng beta | So sánh có nhãn giai đoạn và một nội dung Events tự chọn | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Đạt |
| §3, §7 | Cổng kiểm tra tính phù hợp | Bộ kiểm thử client và server đã ghim phiên bản; đối chứng âm; streaming/danh tính/sửa lỗi origin trong server chuẩn | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [gateway](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 tình huống client, 37 tình huống fixture-server, cả hai đối chứng âm và kiểm thử hồi quy gateway | Fixture chạy đạt; ví dụ bài học giữ lại 29 kiểm tra cơ sở có phạm vi rõ ràng |
| §7 Sau này | Các quan sát từ xa có ghi ngày | Ghi lại một lần thăm dò discovery tháng 7 bị từ chối và một kết nối legacy được chọn độc lập, thương lượng phiên bản 2025-06-18; không có thông tin xác thực hay lời gọi công cụ | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Năm `RemoteObservationTests` trong bộ kiểm thử di trú 25 kiểm thử; chỉ dùng peer cục bộ và các frame được giữ lại | Đạt; không khẳng định hỗ trợ từ xa vào tháng 7 |
| §8 | Mức độ bao phủ | Đã ánh xạ mọi mục trong danh sách kiểm tra | Xem [mức độ bao phủ](#coverage-of-the-normative-checklist) | Như đã liệt kê | Hoàn tất |
| §0.7 | Hướng dẫn cho người đóng góp | Phạm vi 00–12, bảng SDK có ghi ngày, quy tắc thay thế | [AGENTS.md](../AGENTS.md), [nhật ký thay đổi](../changelog.md) | Không có (văn xuôi) | Hoàn tất |
| §10 | Sửa lỗi bộ sưu tập | Trần `pytest` trong mô-đun 05 chỉ chạy bộ kiểm thử của mô-đun | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 kiểm thử đạt | Đạt |

## Các tiêu chí hoàn tất trong lộ trình

| Giai đoạn | Tiêu chí hoàn tất | Trạng thái |
| --- | --- | --- |
| Hiện tại | Không đưa ra tuyên bố phổ quát nào về bắt tay hoặc lời gọi đầu tiên trong luồng học viên | Đạt: đã viết lại các bài học về Inspector và client; transcript dùng chung gửi `tools/list` đầu tiên |
| Hiện tại | Kiểm thử cache thất bại nếu khóa được dùng chéo giữa các principal | Đạt: `test_caching.py` kiểm thử phân vùng và chuyển caller |
| Hiện tại | CI nêu chính xác phiên bản upstream, bản sửa đổi và tình huống; fixture âm khiến job thất bại | Đạt: `conformance.yml` ghim phiên bản, bản sửa đổi và bộ yêu cầu; `broken_server.py` thất bại `sep-2575`. [bằng chứng GitHub Actions](#observed-github-actions) tại bản sửa đổi đã nêu |
| Hiện tại | Đã đánh giá bản vá .NET | Đạt: đã rà soát 2.4.1 và cập nhật các phiên bản ghim |
| Tiếp theo | Đã ghi lại hai luồng riêng biệt | Đạt: bộ ghi wire 3.19 |
| Tiếp theo | Một tác vụ vẫn tồn tại sau khi máy khách khởi động lại; Tasks không được dùng nếu chưa bật tùy chọn | Đạt: `test_tasks.py` |
| Tiếp theo | Tiêu đề/đã xác minh tính nhất quán với phần nội dung và danh tính | Đạt: các bài kiểm thử gateway |
| Tiếp theo | Không bài kiểm thử nào cần thông tin xác thực production | Đạt: chỉ dùng các nhà phát hành cục bộ, peer loopback và dữ liệu cố định |
| Sau | Ma trận khả năng kèm bằng chứng hoặc lý do CHƯA XÁC MINH cho từng ô | Đạt: [ma trận khả năng](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Sau | Các quan sát từ xa có ghi ngày | Đạt đối với endpoint Learn công khai: [các khung hình có dấu thời gian UTC và hướng dẫn tái hiện](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) tách riêng phép thăm dò tháng 7 dự kiến không được hỗ trợ khỏi danh mục ngày 2025-06-18. Foundry và các máy chủ tương tác vẫn CHƯA XÁC MINH |
| Sau | Kiểm tra lại các phần mở rộng Beta và mục tiêu tháng 3 năm 2027 sau khi phát hành | Hoãn cho đến khi có bản sửa đổi ổn định được gắn thẻ, theo yêu cầu của bản mô tả |

### Đối chiếu nghiệm thu triển khai

Cổng kiểm tra nhanh máy chủ của giai đoạn Hiện tại không bao quát toàn bộ khuyến nghị §3. Phần
tiếp theo bổ sung SDK client nhận biết kịch bản, toàn bộ 32 kịch bản client
bắt buộc, một tác vụ CI client riêng biệt và các kết quả được lưu giữ. Các
[giới hạn về tính phù hợp](../.github/conformance/README.md#read-the-results-with-care)
vẫn phân biệt mức độ bao phủ bộ fixture đầy đủ với máy chủ giỏ chuẩn, và
các kịch bản thông tin không được hỗ trợ với các lỗi bắt buộc.

Các mục triển khai trước đây còn để ngỏ đã được đối chiếu với các commit
và bằng chứng thực thi. Theo yêu cầu của người dùng, không đưa việc theo dõi bản dịch vào
vì bản dịch được tạo tự động.

## Các quyết định còn mở và giá trị mặc định

Người bảo trì nên xác nhận các giá trị mặc định này.

1. **Cổng tương tác bắt buộc:** Python cùng TypeScript. Mục tiêu
   tương thích chuẩn là máy chủ Python của bài học 3.17.
2. **Các phần mở rộng được đảm bảo:** Apps (Ổn định) và Tasks (Beta). Mọi thứ khác là
   tùy chọn.
3. **Triển khai đám mây trả phí:** là tùy chọn, không phải kết quả được đánh giá.
4. **Không cam kết cho mọi ô:** Các giới hạn phần mở rộng của Java, hai
   lưu ý về dịch vụ lưu trữ và module Go còn thiếu được nêu trong ma trận khả năng.
5. **Phiên bản ghim để kiểm tra tính phù hợp:** bản mô tả nêu v0.1.16, phiên bản có trước bộ yêu cầu tháng 7
   Cổng kiểm tra ghim phiên bản `0.2.0-alpha.12` ở `c37eec8` với
   `--requirements 2026-07-28`. Hãy thay bằng bản phát hành ổn định đầu tiên có
   bộ yêu cầu tháng 7.

### Ghi chú cho người bảo trì

- TypeScript, C# và Rust `Auto` chuyển về `initialize` sau một phiên stdio
  `-32010`. Các bài thực hành giúp tránh việc hạ cấp đó; đây là quy tắc thực hành, không phải quy tắc
  đặc tả. Chưa có vấn đề nào được gửi lên dự án upstream.
- Proxy npm nội bộ xuất hiện trong URL của một số tệp lock. `resolved` URL.
- Các ví dụ Aspire và Foundry vẫn kéo theo các gói MCP cũ hơn.
- `openai==3.61.0` (một phiên bản ghim từ Dependabot upstream) không có trên
  mirror của máy build; không thể tái hiện cục bộ bước cài đặt CI của module 05.
- markdownlint (các quy tắc mặc định) không phát hiện quy tắc vi phạm mới nào so với
  commit nền, ngoại trừ độ dài dòng (MD013, vốn đã có từ trước) và một MD034 trong
  `08-BestPractices/tool-design/README.md`. Email trần đó được giữ nguyên có chủ ý:
  `test_lesson_readme_lists_every_fixture_request` kiểm tra xem README
  có chứa nguyên văn từng yêu cầu fixture hay không.

## Các mục CHƯA XÁC MINH

| Mục | Lý do |
| --- | --- |
| Các lần chạy Windows cục bộ trên Python 3.13.17 | Chỉ có sẵn 3.13.14 ở môi trường cục bộ; workflow Linux được quan sát cấu hình dùng 3.13.17 |
| Khôi phục gói từ npm và PyPI công khai | Các lần khôi phục gói dùng mirror nội bộ |
| Các kịch bản thông tin trong cổng kiểm tra client | Bảy phần mở rộng chưa được triển khai/các trường hợp sau phát hành được giữ lại dưới dạng không được hỗ trợ, không tính điểm cho tháng 7. Các kịch bản bắt buộc được kiểm thử |
| Inspector 2.17.0 | Cần có phiên trình duyệt tương tác |
| Chính sách APIM | Chưa áp dụng; cần một gateway trả phí |
| Triển khai ACA hai bản sao | Tùy chọn trả phí |
| Entra hoặc Okta thực, luồng trình duyệt SAML, PKCE | Theo thiết kế, chỉ dùng các nhà phát hành cục bộ |
| Các ví dụ Rust cục bộ trên Windows cần trình biên dịch C | Máy cục bộ không có trình biên dịch; các tác vụ CI mẫu của chúng đã chạy thành công trên Linux ở bản sửa đổi đã nêu |
| Tích hợp máy chủ AI Toolkit của module 10 | Tác vụ CI mẫu ngoại tuyến của nó đã chạy thành công; điều đó không kiểm thử máy chủ AI Toolkit thực tế |
| Các bản sửa đổi Foundry được lưu trữ và khả năng tương tác với máy chủ tương tác | Quan sát từ xa có ghi ngày chỉ bao quát endpoint Learn công khai và SDK client Python; không sử dụng endpoint tenant, thông tin xác thực thực, Inspector hay VS Code |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` từ một peer thực | Bộ kiểm thử sử dụng trực tiếp SDK; không có peer cố định nào gửi các lỗi đó, vì vậy một transport giả lập sẽ bao phủ chúng |
| Đặc tả Tasks ngoài `ext-tasks@cc9aaac` | Phần mở rộng Beta có thể thay đổi |
| Tasks của TypeScript hoặc Rust; Rust 3.18; các gói đăng ký không phải Python | Nằm ngoài các ngôn ngữ bắt buộc trong bản mô tả |

## Theo dõi tiếp bản dịch

Theo yêu cầu của người dùng, nội dung này được loại trừ: bản dịch được tạo tự động.
Không có tệp đã dịch hoặc cấu hình bản dịch nào bị thay đổi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->