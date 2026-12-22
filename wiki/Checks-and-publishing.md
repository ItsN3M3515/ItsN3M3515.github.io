# Checks and publishing

`python3 test/check_site.py` runs on every push. It fails when:

- a text outside the scene explanations is longer than 10 words,
- a link points to a file that does not exist,
- an external link does not use https,
- the footer holds anything but my name,
- a page asks for an old version of a stylesheet or script.

It does not check whether a fact is true. Each number comes from a test, a log or a measurement in my home lab notes, with its date on the page where it matters.

GitHub Pages serves the `main` branch as it is. There is no build step. I approve the content before it goes public.
