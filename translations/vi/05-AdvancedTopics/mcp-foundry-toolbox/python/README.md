# Mẫu Python: tác tử được lưu trữ với Foundry Toolbox

**Tùy chọn – cần có đám mây.** Mẫu này thuộc về
[bài học 5.18](../README.md), nằm ngoài lộ trình nhập môn miễn phí.

> [!WARNING]
> **Cần Azure (tài nguyên trả phí).** Bạn cần có gói đăng ký Azure, một
> dự án Microsoft Foundry có toolbox và một mô hình đã triển khai. Những
> tài nguyên này có thể phát sinh chi phí trong thời gian chúng còn tồn tại. Hãy làm theo hướng dẫn
> [Dọn dẹp](#clean-up) khi hoàn tất.

<!-- Separate callouts. -->

> Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Lưu ý về endpoint được lưu trữ:** Mục tiêu đó áp dụng cho mã cục bộ
và công cụ của khóa học này, chứ không áp dụng cho endpoint Foundry Toolbox được lưu trữ. Mẫu này không
xác nhận endpoint đó sử dụng phiên bản MCP nào. Đọc lưu ý trong
[bài học 5.18](../README.md) trước khi dựa vào bất kỳ `2026-07-28` hành vi nào, và
theo dõi tiến độ trong [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Nội dung ở đây

| Tệp | Mục đích |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | Tác tử được lưu trữ trên `http://localhost:8088`. Lấy các công cụ từ một toolbox có `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | Gửi câu hỏi đến tác tử và hỏi bạn trước khi chạy bất kỳ công cụ nào cần được phê duyệt. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | Kiểm tra phê duyệt: chỉ dùng thư viện chuẩn nên dễ kiểm thử. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | Kiểm thử ngoại tuyến cho bước kiểm tra phê duyệt. Không cần Azure. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | Mẫu cho các thiết lập của bạn. Sao chép vào `.env`; đừng bao giờ commit `.env`. |

## Điều kiện tiên quyết

- Python 3.13 trở lên.
- Gói đăng ký Azure, dự án Foundry, mô hình chat đã triển khai và một
  toolbox. Để minh họa việc phê duyệt, hãy đánh dấu một công cụ trong toolbox
  `require_approval=always`. Xem
  [Lấy endpoint của toolbox](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Bạn cần [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  đã đăng nhập bằng `az login`, với quyền truy cập vào dự án.

## Thiết lập

Chạy các lệnh sau từ `python` thư mục này:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Chỉnh sửa `.env` và thiết lập:

- `FOUNDRY_PROJECT_ENDPOINT`: endpoint dự án của bạn,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: tên triển khai mô hình của bạn.
- `TOOLBOX_NAME`: tên toolbox của bạn. Tác tử sử dụng phiên bản mặc định của toolbox
  .
- Tùy chọn `TOOLBOX_ENDPOINT`: đặt giá trị này thành endpoint có phiên bản
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) để cố định một
  phiên bản. Giá trị này được ưu tiên hơn `TOOLBOX_NAME`.

## Chạy kiểm thử ngoại tuyến

Các kiểm thử này kiểm tra quy tắc phê duyệt mà không cần Azure:

```bash
python -m pytest -q
```

## Chạy tác tử và chương trình gọi

1. Khởi động tác tử được lưu trữ trong một cửa sổ terminal:

   ```bash
   python main.py
   ```

2. Trong cửa sổ terminal thứ hai (khi cùng môi trường ảo đang được kích hoạt), hãy đặt một
   câu hỏi cần đến công cụ phê duyệt của bạn:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Khi tác tử muốn dùng một công cụ cần được phê duyệt, chương trình gọi sẽ hiển thị tên công cụ
   và các đối số, rồi hỏi bạn `Approve this MCP tool call? (y/N):`. Nhập `n`
   (hoặc nhấn Enter) và xác nhận rằng công cụ không chạy. Chạy lại chương trình gọi
   và nhập `y` để cho phép công cụ chạy.

Nếu bạn chuyển dữ liệu đầu vào bằng pipe cho chương trình gọi hoặc chạy chương trình mà không có terminal, chương trình sẽ từ chối mọi yêu cầu
phê duyệt mà không hỏi. Chương trình gọi không bao giờ gửi `"store": false`,
vì máy chủ cần trạng thái được lưu để đối chiếu câu trả lời của bạn với yêu cầu tương ứng. Xem
[Phê duyệt là việc mã của bạn phải xử lý](../README.md#approval-is-your-codes-job).

## Dọn dẹp

1. Dừng tác tử bằng Ctrl+C, xóa `.env`, và
   hủy kích hoạt rồi xóa `.venv` nếu bạn không cần nữa.
2. Xóa toolbox và mọi tài nguyên khác mà bạn đã tạo. Làm theo hướng dẫn
   [Dọn dẹp khi hoàn tất](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->