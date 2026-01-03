# Machine Translate Pipeline

Với sự phát triển của các mô hình ngôn ngữ lớn, việc dịch các văn bản, tài liệu, sách vở, kể cả sách chuyên ngành đã trở nên dễ dàng và tiện lợi hơn. Các bản dịch đã và đang dần hoàn thiện và xóa bỏ khoảng cách giữa bản dịch của con người và máy móc.

Tôi đề xuất: Pipeline dịch máy đơn giản cho các tài liệu PDF với sự can thiệp thủ công của con người (human-in-the-loop), sử dụng docling và Gemini API. Quyển sách được dịch trong ví dụ này là quyển [**Design Machine Learning System**](https://www.amazon.com/Designing-Machine-Learning-Systems-Production-Ready/dp/1098107969?) của tác giả [**Chip Huyen**](https://huyenchip.com/).


### Quy trình

- **Bước 1 (human)**: Chuẩn bị tài liệu cần dịch, lược bỏ những trang không cần thiết.
- **Bước 2 (machine)**: Sử dụng [docling](https://github.com/docling-project/docling) để chuyển từ tài liệu PDF sang dạng Markdown giữ được định dạng gần đúng của văn bản gốc, kèm hình ảnh được sắp xếp đúng thứ tự trong thư mục. Xem `01.convert_pdf_to_markdown.py`.
- **Bước 3 (machine)**: Vì cửa sổ ngữ cảnh của các mô hình AI có giới hạn, chia nhỏ file markdown vừa chuyển thành các file markdown nhỏ (500 dòng/file). Xem `02.split_large_md_into_chunks.py`.
- **Bước 4 (machine)**: Gọi đến mô hình ngôn ngữ lớn Gemini để dịch nội dung từng file markdown, giữ nguyên định dạng và thứ tự các hình ảnh. Xem `03.translate_each_chunk.py`
- **Bước 5 (human)**: Gộp các file markdown nhỏ đã được dịch thành file markdown tổng, căn chỉnh đơn giản, thêm các đoạn ngắt trang `<div class="page-break"></div>` nếu cần.
- **Bước 6 (machine)**: Chuyển đổi file markdown tổng và các ảnh đã trích xuất thành định dạng PDF để sử dụng tiện lợi và tương thích với các ứng dụng đọc tài liệu, căn chỉnh css, font chữ,... . Xem `04.convert_translated_chunk_into_pdf.py`


### Lưu ý
1. Pipeline này chỉ được sử dụng để dịch sách chỉ với mục đích giáo dục, vui lòng không sử dụng cho mục đích thương mại.Hãy mua sách để ủng hộ tác giả và nhà xuất bản.

2. Mặc dù có nhiều lời khuyên về việc đọc các tài liệu chuyên ngành bằng tiếng Anh, tôi vẫn nhận thấy sự quan trọng của việc có một bản dịch ở ngôn ngữ mẹ đẻ hoàn chỉnh sẽ thuận tiện và giúp người đọc dễ dàng hơn trong việc hiểu kỹ và rõ ràng các kiến thức, nội dung được truyền tải trong sách, tránh được sự nhầm lẫn.

3. Hoàn toàn có thể xây dựng được pipeline tự động hoàn toàn mà không cần sự can thiệp của con người ở quy mô lớn. Tuy nhiên khi chỉ cần dịch một số lượng nhỏ, tôi ưu tiên việc xây dựng pipeline bán thủ công để dễ dàng can thiệp và đảm bảo chất lượng đầu ra tốt mà gần như cũng không cần can thiệp quá nhiều.
