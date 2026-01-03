import os
import google.generativeai as genai
import time

# Cấu hình API Key
genai.configure(api_key="YOUR_API_KEY_HERE")

def translate_markdown_files():
    # Cấu hình model (Thay đổi tên model tại đây)
    # model = genai.GenerativeModel('gemini-3-pro-preview') 
    model = genai.GenerativeModel('gemini-2.5-flash') 

    # System prompt để đảm bảo định dạng
    system_instruction = (
        "Bạn là một biên dịch viên chuyên nghiệp. Hãy dịch nội dung Markdown sau đây sang tiếng Việt. "
        "Yêu cầu: "
        "1. Giữ nguyên tất cả định dạng Markdown (headers, bold, code blocks, tables...). "
        "2. GIỮ NGUYÊN HOÀN TOÀN các đường dẫn ảnh dạng ![Image](...). Không được thay đổi hay dịch nội dung trong ngoặc đơn của ảnh. "
        "3. Không thêm lời dẫn giải, chỉ trả về nội dung đã dịch."
    )

    for i in range(1, 14):
        # Tạo tên file theo định dạng document_01.md
        input_filename = f"document_{i:02d}.md"
        output_filename = f"translated_{i:02d}.md"

        if not os.path.exists(input_filename):
            print(f"Bỏ qua: {input_filename} không tồn tại.")
            continue

        print(f"Đang xử lý: {input_filename}...")

        with open(input_filename, 'r', encoding='utf-8') as f:
            content = f.read()

        # Gọi API
        try:
            response = model.generate_content(f"{system_instruction}\n\nNội dung cần dịch:\n{content}")
            
            # Ghi file kết quả
            with open(output_filename, 'w', encoding='utf-8') as f_out:
                f_out.write(response.text)
            
            print(f"Đã lưu: {output_filename}")
            
            # Nghỉ một chút để tránh dính Rate Limit nếu tài khoản là Free
            time.sleep(10) 

        except Exception as e:
            print(f"Lỗi khi xử lý {input_filename}: {e}")

if __name__ == "__main__":
    translate_markdown_files()
    # genai.Lis