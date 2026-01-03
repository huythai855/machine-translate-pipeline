import os
os.environ['DYLD_LIBRARY_PATH'] = '/opt/homebrew/lib/:' + os.environ.get('DYLD_LIBRARY_PATH', '')

import markdown
from weasyprint import HTML, CSS

def convert_md_to_pdf(input_md, output_pdf):
    with open(input_md, 'r', encoding='utf-8') as f:
        md_content = f.read()

    # Hỗ trợ đầy đủ Table of Content, Tables, và Code Highlight
    html_content = markdown.markdown(
        md_content, 
        extensions=['extra', 'codehilite', 'toc', 'sane_lists']
    )

    css = CSS(string='''
        @page {
            size: A4;
            margin: 2.54cm; /* Chuẩn 1 inch cho lề sách */
            @bottom-right {
                content: counter(page);
                font-family: "Charter", serif;
                font-size: 10pt;
            }
        }

        /* Lệnh ngắt trang thủ công */
        .page-break {
            page-break-before: always;
        }

        body {
            /* Charter là font "vàng" cho in ấn sách trên Mac */
            font-family: "Charter", "Georgia", "Times New Roman", serif;
            line-height: 1.75; /* Khoảng cách dòng rộng rãi để dễ đọc */
            font-size: 11.5pt;
            color: #1a1a1a;
            text-align: justify; /* Căn đều hai bên */
            margin: 0;
            padding: 0;
        }

        /* Tinh chỉnh tiêu đề */
        h1, h2, h3, h4 {
            font-family: "Helvetica Neue", "Arial", sans-serif;
            font-weight: bold;
            line-height: 1.2;
            margin-top: 1.5em;
            margin-bottom: 0.5em;
            text-align: left;
            page-break-after: avoid;
        }

        h1 { font-size: 26pt; border-bottom: 2px solid #000; padding-bottom: 10px; }
        h2 { font-size: 20pt; margin-top: 2em; }
        h3 { font-size: 16pt; color: #333; }

        /* Paragraph và khoảng cách */
        p {
            margin-bottom: 1.2em;
            orphans: 3; /* Tránh để 1 dòng lẻ loi ở cuối trang */
            widows: 3;  /* Tránh để 1 dòng lẻ loi ở đầu trang mới */
        }

        /* Hình ảnh chuyên nghiệp */
        img {
            max-width: 85%;
            height: auto;
            display: block;
            margin: 2em auto;
            border-radius: 4px;
            box-shadow: 0 2px 5px rgba(0,0,0,0.1);
            page-break-inside: avoid;
        }

        /* Khối code (Code Block) */
        pre {
            background-color: #f6f8fa;
            padding: 15px;
            border-radius: 6px;
            font-family: "Menlo", "Monaco", monospace;
            font-size: 9.5pt;
            line-height: 1.4;
            border: 1px solid #e1e4e8;
            overflow: hidden; /* Tránh tràn lề */
            white-space: pre-wrap;
        }

        /* Trích dẫn (Blockquote) */
        blockquote {
            margin: 1.5em 0;
            padding: 0 1em;
            color: #6a737d;
            border-left: 0.25em solid #dfe2e5;
            font-style: italic;
        }
    ''')

    print(f"🎨 Đang áp dụng style 'Charter Book' cho {input_md}...")
    HTML(string=html_content, base_url=".").write_pdf(output_pdf, stylesheets=[css])
    print(f"✔️ Thành công! Hãy mở {output_pdf} để kiểm tra.")

if __name__ == "__main__":
    convert_md_to_pdf('translated.md', 'output.pdf')