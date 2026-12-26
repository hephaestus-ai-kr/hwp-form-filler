import zipfile
import tempfile
import pathlib
from hwp_form_filler import fill_hwpx, find_placeholders


def make(path):
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("mimetype", "application/hwp+zip", compress_type=zipfile.ZIP_STORED)
        z.writestr("Contents/section0.xml",
                   "<t>{{name}} & {{ other }} {{missing}}</t>", compress_type=zipfile.ZIP_DEFLATED)


def test_fill():
    d = pathlib.Path(tempfile.mkdtemp())
    make(d / "a.hwpx")
    assert find_placeholders(d / "a.hwpx") == ["missing", "name", "other"]
    fill_hwpx(d / "a.hwpx", d / "b.hwpx", {"name": "홍길동 <A>", "other": 1})
    with zipfile.ZipFile(d / "b.hwpx") as z:
        assert z.namelist()[0] == "mimetype"
        assert z.getinfo("mimetype").compress_type == zipfile.ZIP_STORED
        xml = z.read("Contents/section0.xml").decode("utf-8")
    assert xml == "<t>홍길동 &lt;A&gt; & 1 {{missing}}</t>"
