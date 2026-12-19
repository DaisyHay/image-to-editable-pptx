"""Report editable slide objects and direct-format coverage. Uses only Python stdlib."""
import argparse
from pathlib import Path
import posixpath
from zipfile import ZipFile
from xml.etree import ElementTree as ET

NS = {
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "c": "http://schemas.openxmlformats.org/drawingml/2006/chart",
    "m": "http://schemas.openxmlformats.org/officeDocument/2006/math",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}


def slide_parts(package):
    presentation = ET.fromstring(package.read("ppt/presentation.xml"))
    rels = ET.fromstring(package.read("ppt/_rels/presentation.xml.rels"))
    targets = {r.get("Id"): r.get("Target") for r in rels}
    for slide in presentation.findall("p:sldIdLst/p:sldId", NS):
        target = targets[slide.attrib["{" + NS["r"] + "}id"]]
        yield posixpath.normpath(posixpath.join("ppt", target)).lstrip("/")


def inspect(path):
    with ZipFile(path) as package:
        for page, part in enumerate(slide_parts(package), 1):
            root = ET.fromstring(package.read(part))
            tags = {"text_shapes": ".//p:sp/p:txBody", "tables": ".//a:tbl",
                    "charts": ".//c:chart", "equations": ".//m:oMath", "pictures": ".//p:pic"}
            counts = {key: len(root.findall(tag, NS)) for key, tag in tags.items()}
            missing = []
            total = 0
            for run in root.findall(".//a:p/a:r", NS):
                text = run.findtext("a:t", "", NS).strip()
                if not text:
                    continue
                total += 1
                props = run.find("a:rPr", NS)
                absent = [k for k in ("sz", "b") if props is None or k not in props.attrib]
                if absent:
                    missing.append((text[:50], ",".join(absent)))
            summary = " ".join(f"{key}={value}" for key, value in counts.items())
            print(f"Slide {page}: {summary} runs={total} missing_direct_size_or_bold={len(missing)}")
            for sample, attributes in missing[:4]:
                print(f"  [{attributes}] {sample}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pptx", type=Path)
    inspect(parser.parse_args().pptx)

