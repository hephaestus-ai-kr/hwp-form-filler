"""Fill {{placeholders}} in .hwpx (Hancom Office open format) templates. stdlib only."""
import re
import sys
import json
import zipfile
from xml.sax.saxutils import escape

__all__ = ["fill_hwpx", "find_placeholders"]

_PH = re.compile(r"\{\{\s*([^{}\s]+)\s*\}\}")
_SECTION = re.compile(r"^Contents/.*\.xml$")  # section*.xml, header.xml etc.


def find_placeholders(path):
    """Return the sorted set of placeholder names found in a .hwpx file."""
    names = set()
    with zipfile.ZipFile(path) as z:
        for n in z.namelist():
            if _SECTION.match(n):
                names.update(_PH.findall(z.read(n).decode("utf-8")))
    return sorted(names)


def fill_hwpx(src, dst, values):
    """Copy src to dst, replacing {{key}} with values[key] (XML-escaped).

    Unknown placeholders are left untouched.
    shortcut: a placeholder split across several text runs by the editor is not
    matched; retype it in one go in Hancom Office, or upgrade to run merging.
    """
    def sub(m):
        k = m.group(1)
        return escape(str(values[k])) if k in values else m.group(0)

    with zipfile.ZipFile(src) as zi, zipfile.ZipFile(dst, "w") as zo:
        for item in zi.infolist():
            data = zi.read(item.filename)
            if _SECTION.match(item.filename):
                data = _PH.sub(sub, data.decode("utf-8")).encode("utf-8")
            # keep original entry (mimetype must stay first and uncompressed)
            zo.writestr(item, data, compress_type=item.compress_type)


def main(argv=None):
    a = sys.argv[1:] if argv is None else argv
    if len(a) == 1:
        print("\n".join(find_placeholders(a[0])))
    elif len(a) == 3:
        with open(a[2], encoding="utf-8") as f:
            fill_hwpx(a[0], a[1], json.load(f))
    else:
        print("usage: python -m hwp_form_filler template.hwpx            # list placeholders\n"
              "       python -m hwp_form_filler template.hwpx out.hwpx values.json")
        return 2


if __name__ == "__main__":
    sys.exit(main())
