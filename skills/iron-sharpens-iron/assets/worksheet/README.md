# The worksheet

The printable Iron Sharpens Iron worksheet: Before Week One, Prepare (two pages), and Discuss and Commit. Letter size.

- `../iron-sharpens-iron-worksheet.pdf` is the blank sheet. Every answer box is a fillable PDF field and has lines for writing by hand.
- `worksheet.yaml` is the answer template. Its fields follow the log. Leave an answer as `""` and it prints as an empty, fillable box. Fill it and it prints the member's words.
- `words.yaml` is the guide's text, which the sheet quotes. Never edit it to change a question.
- `build_worksheet.py` builds the PDF. It needs Python 3 with `weasyprint`, `jinja2` and `pyyaml`.

## Printing a member's week

1. Copy `worksheet.yaml`. Fill it from the log, in the member's own words. Set `brand: arcqus-ai`, because a member's own record carries the Arcqus.AI mark.
2. Run `python3 build_worksheet.py their-week.yaml --pdf <output folder>/iron-sharpens-iron-worksheet-YYYY-MM-DD.pdf` from this folder. Write the PDF to a folder you can write to, never inside the skill.
3. Hand over the PDF. If the builder can't run where you are, hand over the blank worksheet to fill in on screen, with the prep card beside it.

Dates are YYYY-MM-DD. Done is yes or no, never partly.
