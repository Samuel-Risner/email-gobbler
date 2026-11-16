import base64

def str_to_base64(s: str) -> str:
    return base64.b64encode(s.encode("utf-8")).decode("utf-8")

def b64_to_str(b64: str) -> str:
    return base64.b64decode(b64.encode("utf-8")).decode("utf-8")