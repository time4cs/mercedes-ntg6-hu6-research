"""Localize known UI literals at build time, before any user files are read."""
import json
import re
from pathlib import Path

TERMS = json.loads(Path(__file__).with_suffix('.json').read_text())


def label(value):
    if value in TERMS:
        return TERMS[value]
    key = value.strip()
    return value.replace(key, TERMS[key]) if key in TERMS else value


def script(source):
    # Only complete quoted UI strings, never substrings of names or expressions.
    return re.sub(r"'([^'\n]*)'", lambda m: "'" + label(m[1]) + "'", source)


def fragment(source):
    def translate(m):
        if m[1]:
            return m[1] + script(m[2]) + m[3]
        if m[4]:
            return re.sub(r'((?:aria-label|placeholder|data-level)=")([^"]+)"',
                          lambda a: a[1] + label(a[2]) + '"', m[4])
        return label(m[0])

    result = re.sub(r'(<script\b[^>]*>)(.*?)(</script>)|(<[^>]+>)|[^<]+',
                    translate, source, flags=re.S)
    for resource in ('projection.js', 'hu6-projection-v0.3.zip', 'archive-review.html', 'hu6-registry.json'):
        result = result.replace('="' + resource + '"', '="../' + resource + '"')
    return result.replace('https://time4cs.github.io/mercedes-ntg6-hu6-research/projection-renderer.html',
                          'https://time4cs.github.io/mercedes-ntg6-hu6-research/ru/projection-renderer.html')
