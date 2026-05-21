import gzip
import io
import sys
import urllib.error
import urllib.request
from readability import Document
from lxml import html


def fetch_html(url: str) -> bytes:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/130.0.0.0 Safari/537.36"
            )
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = resp.read()
            encoding = resp.headers.get("Content-Encoding", "")
            if "gzip" in encoding:
                with gzip.GzipFile(fileobj=io.BytesIO(data)) as f:
                    data = f.read()
            return data
    except urllib.error.URLError as e:
        raise SystemExit(f"Error fetching {url}: {e}")


def extract_text(clean_html: str) -> str:
    root = html.fromstring(clean_html)
    parts: list[str] = []
    for el in root.xpath("//p | //h1 | //h2 | //h3 | //h4 | //h5 | //h6 | //li | //blockquote | //pre"):
        text = el.text_content().strip()
        if text:
            parts.append(text)
    return "\n\n".join(parts)


def url_to_text(url: str) -> tuple[str, str]:
    raw = fetch_html(url)
    html_str = raw.decode("utf-8", errors="replace")
    doc = Document(html_str, url=url)
    title = doc.title() or ""
    clean_html = doc.get_clean_html()
    text = extract_text(clean_html)
    return title, text


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python reader.py <url>", file=sys.stderr)
        sys.exit(1)

    url = sys.argv[1]
    title, text = url_to_text(url)
    output = ""
    if title:
        output += f"# {title}\n\n"
    output += text

    try:
        sys.stdout.write(output)
        sys.stdout.write("\n")
    except UnicodeEncodeError:
        sys.stdout.buffer.write(output.encode("utf-8", errors="replace"))
        sys.stdout.buffer.write(b"\n")


if __name__ == "__main__":
    main()
