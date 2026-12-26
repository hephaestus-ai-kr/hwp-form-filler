# hwp-form-filler

Fill `{{placeholders}}` in `.hwpx` (Hancom Office open document format) templates. Pure Python standard library, no dependencies.

한 줄 설명: 한글(.hwpx) 서식의 `{{항목}}`을 값으로 채워 주는 작은 도구입니다.

## Usage

```bash
python -m hwp_form_filler template.hwpx                       # list placeholders
python -m hwp_form_filler template.hwpx out.hwpx values.json  # fill
```

```python
from hwp_form_filler import fill_hwpx
fill_hwpx("template.hwpx", "out.hwpx", {"company": "Example Co."})
```

Try it: `python examples/make_sample.py && python -m hwp_form_filler examples/sample.hwpx out.hwpx examples/values.json`

## Notes
- Values are XML-escaped; unknown placeholders are left as-is.
- A placeholder that the editor split across several text runs will not match. Retype it in one go.
- Legacy binary `.hwp` is not supported (convert to `.hwpx` first).

## Test
`python -m pytest`

MIT License.
