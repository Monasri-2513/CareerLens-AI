
import pymupdf as fitz
import subprocess


TESSERACT_PATH = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


def extract_text_from_pdf(uploaded_file):
    """
    Extract text from a PDF.
    Uses direct extraction first and Tesseract OCR
    for scanned pages.
    """

    try:
        pdf_bytes = uploaded_file.getvalue()

        extracted_text = []

        with fitz.open(
            stream=pdf_bytes,
            filetype="pdf"
        ) as document:

            for page in document:

                page_text = page.get_text().strip()

                if len(page_text) >= 30:
                    extracted_text.append(page_text)

                else:
                    # Convert PDF page into PNG image bytes
                    pix = page.get_pixmap(
                        matrix=fitz.Matrix(2, 2),
                        alpha=False
                    )

                    image_bytes = pix.tobytes("png")

                    # Run Tesseract directly without pytesseract
                    result = subprocess.run(
                        [
                            TESSERACT_PATH,
                            "stdin",
                            "stdout",
                            "-l",
                            "eng"
                        ],
                        input=image_bytes,
                        capture_output=True,
                        check=True,
                        timeout=60
                    )

                    ocr_text = result.stdout.decode(
                        "utf-8",
                        errors="replace"
                    )

                    extracted_text.append(ocr_text)

        final_text = "\n".join(extracted_text).strip()

        if not final_text:
            return None, "No readable text found in the PDF."

        return final_text, None

    except Exception as error:
        return None, f"Resume extraction failed: {error}"
