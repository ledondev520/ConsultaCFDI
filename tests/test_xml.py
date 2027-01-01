import importlib.util
from pathlib import Path

SPEC = importlib.util.spec_from_file_location(
    "consulta_cfdi", Path(__file__).parents[1] / "request-cancelacion-optimizado.py"
)
module = importlib.util.module_from_spec(SPEC)
# The legacy script asks for the CSV at import time, so avoid touching files.
import builtins
original_input = builtins.input
builtins.input = lambda _prompt: "ignored.csv"
try:
    SPEC.loader.exec_module(module)
finally:
    builtins.input = original_input


def test_construir_xml_encodes_reserved_rfc_characters():
    xml = module.construir_xml("ABC&123", "XYZ<456", "12.30", "folio&id")

    assert "re=ABC%26123" in xml
    assert "rr=XYZ%3C456" in xml
    assert "id=folio%26id" in xml
    assert "re=ABC&123" not in xml
