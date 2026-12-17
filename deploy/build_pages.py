import argparse
from html import escape
from pathlib import Path
from urllib.parse import urlsplit


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--api-origin", required=True, help="HTTPS origin of the Cloudflare Worker")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    api = urlsplit(args.api_origin)
    if (api.scheme != "https" or not api.hostname or api.netloc != api.hostname or
            not api.hostname.endswith(".workers.dev") or api.path not in ("", "/") or api.query or api.fragment):
        parser.error("--api-origin must be an HTTPS workers.dev origin without a path")

    origin = escape(f"https://{api.hostname}", quote=True)
    args.output.mkdir()
    (args.output / ".nojekyll").touch()
    (args.output / "index.html").write_text(f"""<!doctype html>
<html lang="ru">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta http-equiv="Content-Security-Policy" content="default-src 'none'; frame-src {origin}; style-src 'unsafe-inline'; base-uri 'none'">
  <meta name="referrer" content="no-referrer">
  <title>Оптимизация аватаров</title>
  <style>
    body {{ margin: 0; height: 100dvh; background: #101725; }}
    iframe {{ display: block; width: 100%; height: 100%; border: 0; }}
  </style>
</head>
<body>
  <iframe src="{origin}/" title="Оптимизация аватаров"></iframe>
</body>
</html>
""", encoding="utf-8")


if __name__ == "__main__":
    main()
