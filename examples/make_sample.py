"""Build a tiny sample template (examples/sample.hwpx) for trying the tool."""
import zipfile

SECTION = ('<?xml version="1.0" encoding="UTF-8"?><hs:sec xmlns:hs="s" xmlns:hp="p">'
           '<hp:p><hp:run><hp:t>Company: {{company}}</hp:t></hp:run></hp:p>'
           '<hp:p><hp:run><hp:t>Date: {{date}} / Amount: {{amount}}</hp:t></hp:run></hp:p></hs:sec>')

with zipfile.ZipFile("examples/sample.hwpx", "w") as z:
    z.writestr("mimetype", "application/hwp+zip", compress_type=zipfile.ZIP_STORED)
    z.writestr("Contents/section0.xml", SECTION, compress_type=zipfile.ZIP_DEFLATED)
