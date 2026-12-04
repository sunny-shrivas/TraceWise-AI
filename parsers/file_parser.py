from pathlib import Path
import os

from parsers.excel_parser import parse_excel
from parsers.docx_parser import parse_docx
from parsers.pdf_parser import parse_pdf


SUPPORTED_EXTENSIONS = {
    ".xlsx": parse_excel,
    ".xls": parse_excel,
    ".csv": parse_excel,
    ".docx": parse_docx,
    ".pdf": parse_pdf,
}


def parse_file(file_path):
    """
    Generic Engineering File Parser

    Returns:
    {
        filename,
        extension,
        size_kb,
        parser,
        status,
        content
    }
    """

    path = Path(file_path)

    extension = path.suffix.lower()

    result = {
        "filename": path.name,
        "extension": extension,
        "size_kb": round(os.path.getsize(file_path) / 1024, 2),
        "parser": None,
        "status": "Success",
        "content": None
    }

    if extension not in SUPPORTED_EXTENSIONS:

        result["status"] = "Unsupported File"

        return result

    try:

        parser = SUPPORTED_EXTENSIONS[extension]

        result["parser"] = parser.__name__

        result["content"] = parser(file_path)

    except Exception as e:

        result["status"] = "Parsing Failed"

        result["content"] = str(e)

    return result


def parse_multiple_files(file_paths):
    """
    Parse multiple engineering documents.
    """

    parsed_files = []

    for file in file_paths:

        parsed_files.append(
            parse_file(file)
        )

    return parsed_files


if __name__ == "__main__":

    file_path = input("Enter file path : ")

    parsed = parse_file(file_path)

    print("\nParsed Result\n")

    from pprint import pprint

    pprint(parsed)