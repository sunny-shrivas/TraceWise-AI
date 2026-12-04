import fitz


def parse_pdf(file_path):

    try:

        document = fitz.open(file_path)

        pages = []

        for page in document:

            pages.append(page.get_text())

        return {
            "file_name": file_path,
            "file_type": "PDF",
            "content": pages
        }

    except Exception as e:

        return {
            "error": str(e)
        }