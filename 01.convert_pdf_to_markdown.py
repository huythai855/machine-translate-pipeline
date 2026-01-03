from pathlib import Path

from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import PdfPipelineOptions
from docling.document_converter import DocumentConverter, PdfFormatOption

# Docling v2 thường có ImageRefMode ở docling_core
try:
    from docling_core.types.doc import ImageRefMode
except Exception:
    ImageRefMode = None


def extract_pdf_to_markdown(pdf_path: str, output_dir: str = "output_content"):
    pdf_path = Path(pdf_path)
    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    # Pipeline options: tạo ảnh và giữ mapping
    pipeline_options = PdfPipelineOptions()
    pipeline_options.images_scale = 2.0
    pipeline_options.generate_page_images = True
    pipeline_options.generate_picture_images = True

    # Nếu PDF là scan mới cần OCR (mặc định tắt cho nhanh)
    pipeline_options.do_ocr = False

    converter = DocumentConverter(
        format_options={InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_options)}
    )

    print(f"--- Converting: {pdf_path} ---")
    result = converter.convert(pdf_path)
    doc = result.document

    md_path = out_dir / f"{pdf_path.stem}.md"

    # Cách chuẩn: Docling tự xuất markdown + tạo thư mục images đúng vị trí
    if hasattr(doc, "save_as_markdown"):
        if ImageRefMode is not None:
            doc.save_as_markdown(md_path, image_mode=ImageRefMode.REFERENCED)
        else:
            # fallback nếu thiếu ImageRefMode
            doc.save_as_markdown(md_path)
    else:
        # fallback rất cũ: chỉ export string (có thể không map ảnh tốt như save_as_markdown)
        md_text = doc.export_to_markdown()
        md_path.write_text(md_text, encoding="utf-8")

    images_dir = out_dir / "images"
    print("--- Done ---")
    print("Markdown:", md_path)
    print("Images dir:", images_dir, "(tạo khi có hình)")


if __name__ == "__main__":
    extract_pdf_to_markdown("DMLS.pdf", output_dir="output_content")
