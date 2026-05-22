# reader-view

Extract readable text from a URL — like Firefox Reader View — and generate titles from text.

Uses Mozilla's [readability-lxml](https://github.com/buriy/python-readability) under the hood.

## Setup

```bash
pip install -r requirements.txt
```

## Tools

### `reader.py` — extract article text from a URL

```bash
python reader.py <url>
python reader.py https://example.com/article > output.txt
```

### `gen_title.py` — generate a headline from plain text

```bash
python gen_title.py <file>
python reader.py https://example.com/article > article.txt
python gen_title.py article.txt
```
