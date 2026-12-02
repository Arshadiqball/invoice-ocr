# Invoice OCR

Invoice OCR, after the page is text. Vendor, number, date, and total have to be present.

People look this up as `invoice ocr github` when they want source code they can run, read, and change.

## Features

- Required fields are vendor, number, date, total.
- Each field is a label and a value.
- Missing fields fail the parse.
- Blank values do not count.

## Quick start

```bash
python invoice_ocr.py
python test_invoice_ocr.py
```

## Example

```python
from invoice_ocr import parse
print(parse("""vendor: sample-vendor
number: sample-number
date: sample-date
total: sample-total"""))
```

## How it fits together

Pass the text of the document, one labeled line at a time. parse() returns the fields.

## Limits

The labels are the words on the left of the colon. A scan still needs a text layer or OCR before this step.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
