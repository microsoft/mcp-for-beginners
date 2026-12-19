# Tích hợp MCP với các dịch vụ AI doanh nghiệp

Bài học này hướng đến [Đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Dùng Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, và
`azure-ai-ml` **1.35.2**, được ghim trong [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Giai đoạn 5 · Nâng cao · Ước tính 60–120 phút**, không tính thời gian thiết lập, tải xuống
và cấp phát tài nguyên đám mây. Hoàn thành [Mô-đun 09](../../09-CaseStudy/README.md)
trước khi quay lại bài học này. Để thiết lập môi trường kiểm thử cục bộ, hãy làm theo
[hướng dẫn thiết lập mô-đun](../README.md#run-and-validate).
Kiểm soát truy cập dựa trên vai trò (RBAC) cấp quyền thông qua các vai trò được chỉ định.
Microsoft Foundry cung cấp dịch vụ xây dựng ứng dụng AI. Azure
Machine Learning (Azure ML) cung cấp dịch vụ quản lý tác vụ và mô hình ML.

## Mục tiêu học tập

- Gọi một mô hình Azure OpenAI/Foundry đã cấu hình từ một công cụ MCP.
- Kết nối một tác tử Microsoft Foundry với các công cụ thông qua ứng dụng khách MCP chính thức.
- Gửi một pipeline Azure ML do người vận hành cấu hình và cung cấp siêu dữ liệu mô hình.
- Không để thông tin xác thực đám mây và lựa chọn tài nguyên trở thành đầu vào do mô hình kiểm soát.

## Chọn một ví dụ

Các tệp mã nguồn này sử dụng SDK hiện hành. Kiểm thử dùng các nhà cung cấp được mô phỏng và
ứng dụng khách MCP chính thức:

| Tích hợp | Nguồn | Ranh giới |
| --- | --- | --- |
| Tạo nội dung trực tiếp bằng mô hình | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Công cụ MCP gọi một deployment Responses API đã cấu hình |
| Điều phối tác tử Foundry | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Máy chủ ánh xạ các lệnh gọi hàm được phê duyệt sang MCP hiện đại |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Máy chủ cục bộ cung cấp một tác vụ đã được xem xét và phiên bản mô hình đã đăng ký chính xác |

MCP truyền tải các yêu cầu, lược đồ và kết quả. Suy luận mô hình, trạng thái hội thoại của tác tử
và năng lực tính toán ML vẫn là các dịch vụ nằm ngoài giao thức.
Việc khám phá hay chú thích công cụ đều không cấp quyền sử dụng chúng.

## Thiết lập mô hình và tác tử trực tiếp

Làm theo hướng dẫn [tạo nội dung trực tiếp qua nhà cung cấp](../mcp-sampling/README.md) cho
điểm cuối tương thích với OpenAI và [tích hợp Foundry](../mcp-foundry-agent-integration/README.md)
cho điểm cuối của dự án. Dùng tên deployment thực tế từ tài nguyên của bạn,
không dùng tên mô hình chép từ hướng dẫn. Các loại điểm cuối không thể thay thế cho nhau.

`DefaultAzureCredential` sử dụng danh tính phát triển được cấp quyền của bạn hoặc
danh tính được quản lý của deployment. Chỉ cấp các vai trò mà từng dịch vụ yêu cầu.
Mã thông báo bearer của dịch vụ mô hình không phải mã thông báo truy cập MCP; đừng chuyển tiếp mã này
đến tài nguyên khác.

## Cấu hình Azure ML

Ví dụ ML không chấp nhận subscription, mô hình, đường dẫn hệ thống tệp
hay tác vụ thực thi tùy ý nào trong các đối số của công cụ. Người vận hành thiết lập:

| Biến | Giá trị |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | Subscription chứa workspace |
| `AZURE_RESOURCE_GROUP` | Nhóm tài nguyên của workspace |
| `AZURE_ML_WORKSPACE` | Workspace hiện có |
| `AZURE_ML_JOB_FILE` | Đường dẫn tuyệt đối đến tệp tác vụ đã được xem xét/YAML pipeline |
| `AZURE_ML_MODEL_NAME` | Tên mô hình đã đăng ký hiện có |
| `AZURE_ML_MODEL_VERSION` | Phiên bản chính xác của mô hình đã đăng ký |

Từ `05-AdvancedTopics`, khi đã cài đặt các gói phụ thuộc được ghim và có một
danh tính được cấp quyền:

```powershell
python samples\ml_server.py
```

Cấu hình máy chủ MCP để chạy lệnh stdio đó. `model_metadata` đọc
danh tính và phiên bản của mô hình đã cấu hình. `submit_pipeline` gọi
`MLClient.jobs.create_or_update` với tác vụ được tải bởi `load_job`; công cụ
trả về tên, ID và trạng thái của lần gửi, chứ không khẳng định tác vụ đã hoàn tất.
YAML đã được xem xét phải tham chiếu đến năng lực tính toán, môi trường và dữ liệu đầu vào được cấp quyền.

**Gửi pipeline là một thao tác gây tác động và có thể phát sinh chi phí.** Yêu cầu máy chủ
phê duyệt và RBAC của Azure trước khi thực thi. Các chú thích có tính phá hoại/và không có tính lũy đẳng
chỉ là gợi ý, không phải cơ chế thực thi. Đừng cung cấp tiến trình cục bộ này
như một dịch vụ từ xa không xác thực hoặc tự động thử lại một lần gửi
không rõ kết quả. Triển khai một điểm cuối mô hình trực tuyến mới được cố ý
để người vận hành thực hiện, chứ không phải thao tác gây tác động ẩn bên trong việc khám phá mô hình.

## Xác thực và thực hành

```powershell
python -m pytest tests\test_providers.py -q
```

Các bài kiểm thử sử dụng kiểu mô hình SDK hiện hành và mô phỏng cho các thao tác/đám mây có tính phí.
Chúng không kiểm thử việc tạo nội dung Foundry trực tiếp, tạo tác tử, gửi tác vụ Azure ML,
truy cập mô hình hay triển khai. Hãy kiểm thử những việc này bằng thông tin xác thực và
tài nguyên đã cấp phát; hành vi mô phỏng không chứng minh quyền truy cập thực tế hoặc tính
khả dụng của mô hình.

Chọn một tích hợp và xác định ranh giới về danh tính, sự đồng thuận, lưu giữ dữ liệu và
chi phí. Kiểm thử lỗi của nhà cung cấp và thao tác bị từ chối trước khi chạy
bài thực hành trực tiếp. Lưu lại ID tác vụ được trả về để người vận hành có thể kiểm tra hoặc
hủy tác vụ mà không gửi lại.

## Kiểm tra và ôn tập

Nếu `submit_pipeline` trả về ID tác vụ thì quá trình huấn luyện đã hoàn tất chưa? Chưa. ID đó
xác nhận việc gửi tác vụ, không phải việc hoàn tất; hãy kiểm tra riêng trạng thái tác vụ. Máy chủ
phải phê duyệt thao tác gây tác động, và thông tin xác thực đám mây vẫn tách biệt với
quyền xác thực MCP.

## Tài liệu tham khảo

- [Azure ML SDK 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Gọi hàm Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Hỗ trợ SDK Azure OpenAI](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## Tiếp theo là gì

**Trước:** [Nghiên cứu tình huống Mô-đun 09](../../09-CaseStudy/README.md) ·
**Tiếp:** [nội dung đa phương thức](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->