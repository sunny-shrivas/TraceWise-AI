from docx import Document


def parse_docx(file_path):

    try:

        document = Document(file_path)

        paragraphs = []

        for paragraph in document.paragraphs:

            text = paragraph.text.strip()

            if text:
                paragraphs.append(text)

        return {
            "file_name": file_path,
            "file_type": "DOCX",
            "content": paragraphs
        }

    except Exception as e:

        return {
            "error": str(e)
        }