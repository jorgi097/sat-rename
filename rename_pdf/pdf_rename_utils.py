import os
import re
import uuid
from PyPDF2 import PdfReader
from pdf_rename_constants import ERROR_FILE_IN_USE, ERROR_CLOSE_PROGRAM


def print_file_in_use(file_name):
    print(ERROR_FILE_IN_USE.format(file_name=file_name))
    print(ERROR_CLOSE_PROGRAM)


def normalize_directory(directory):
    return os.path.normpath(directory)


def get_files(directory, extension=".pdf", full_path=True):
    files = [
        name
        for name in os.listdir(directory)
        if name.lower().endswith(extension.lower())
    ]
    if full_path:
        return [os.path.join(directory, name) for name in files]
    return files


def get_pdf_text(file_path):
    reader = PdfReader(file_path)
    page = reader.pages[0]
    text = page.extract_text() or ""
    return text.lower()


def contains_all(text, *phrases):
    return all(phrase in text for phrase in phrases)


def search_group(text, pattern, group):
    """Search `pattern` in `text` and return the requested capture group.

    `group` must be provided by the caller. Use `group=0` to get the full
    match, or `group=1` (or higher) to get a specific capture group.
    Returns None when there is no match or the requested group doesn't exist.
    """
    match = re.search(pattern, text)
    if not match:
        return None
    try:
        return match.group(group).strip()
    except IndexError:
        return None


def rename_with_uuid(source_path, extension=".pdf"):
    directory = os.path.dirname(source_path)
    target_path = os.path.join(directory, f"{uuid.uuid4()}{extension}")
    os.rename(source_path, target_path)
    return target_path


def rename_with_collision_counter(source_path, desired_target_path):
    root, extension = os.path.splitext(desired_target_path)
    target_path = desired_target_path
    counter = 1
    while os.path.exists(target_path):
        target_path = f"{root} ({counter}){extension}"
        counter += 1
    os.rename(source_path, target_path)
    return target_path


def replace_months(text, months_dict):
    value = text
    for month, number in months_dict.items():
        value = value.replace(month, number)
    return value