def is_text_file(filename: str) -> bool:
    return filename.endswith(('.txt', '.log', '.md', '.py', '.json', '.csv'))

from mimetypes import guess_type as _guess_type

def guess_type(path: str):
    return _guess_type(path)
