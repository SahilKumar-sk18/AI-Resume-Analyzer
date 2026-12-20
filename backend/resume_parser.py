from pypdf import PdfReader


def extract_resume_text(pdf_path):

    try:
        # Open the PDF file
        reader = PdfReader(pdf_path)

        # Check whether PDF is encrypted
        if reader.is_encrypted:
            return None, "This PDF is password protected."

        # Store extracted text
        extracted_text = ""

        # Read every page
        for page_number, page in enumerate(reader.pages, start=1):

            page_text = page.extract_text()

            if page_text:
                extracted_text += f"\n--- Page {page_number} ---\n"
                extracted_text += page_text

        # Check whether any text was extracted
        if not extracted_text.strip():
            return None, "No readable text found in this PDF."

        return extracted_text, None

    except Exception as error:

        return None, f"PDF extraction failed: {error}"
