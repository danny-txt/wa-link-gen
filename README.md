# wa-link-gen

Generate WhatsApp click-to-chat (`wa.me`) links, with Indonesian
phone normalization.

A WhatsApp order link only works when the number is in full
international format with no `+`, spaces, or leading zero — which is
exactly how customers never write it. `wa-link-gen` accepts
`0812-3456-7890`, `+62 812 3456 7890`, or `81234567890` and produces
the correct link, with an optional prefilled message.

## Install

```bash
pip install .
```

## Usage

```bash
wa-link-gen 0812-3456-7890
# https://wa.me/6281234567890

wa-link-gen 0812-3456-7890 -m "Halo, mau order!"
# https://wa.me/6281234567890?text=Halo%2C%20mau%20order%21
```

Batch mode from a CSV with `name,phone` columns (the message may
contain `{name}`):

```bash
wa-link-gen --csv customers.csv -m "Halo {name}, pesananmu sudah siap"
```

Rows with invalid numbers are reported as errors without losing the
rest of the batch.

## Library use

```python
from wa_link_gen.core import wa_link, normalize_phone

normalize_phone("0812-3456-7890")  # "6281234567890"
wa_link("0812-3456-7890", "Halo!") # "https://wa.me/6281234567890?text=Halo%21"
```

## Tests

```bash
python -m unittest discover -s tests -v
```

MIT licensed.
