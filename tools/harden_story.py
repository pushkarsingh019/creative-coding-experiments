"""Apply the reviewed engine edits to a new copy of the Twine story."""

import argparse
import hashlib
from pathlib import Path


STORY = Path(__file__).resolve().parents[1] / "dgt-story" / "index.html"
MARKER = b'<script title="Twine engine code" data-main="harlowe">'
EXPORTED = "ee9e59842bb298b081f9cacba0c04c76e56bb344491ef2cb07d469a8f5c3d91c"
REVIEWED = "bfa69b69ca3c9ab40c7e8175655088268f5ea5f60cd16ea652183bc34c4b31cb"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def harden(document):
    if document.count(MARKER) != 1:
        raise ValueError("Expected exactly one Harlowe engine.")
    prefix, marker, rest = document.partition(MARKER)
    engine, closing, suffix = rest.partition(b"</script>")
    if not closing:
        raise ValueError("Incomplete Harlowe export.")
    if digest(engine) == REVIEWED:
        return document
    if digest(engine) != EXPORTED:
        raise ValueError("Unrecognised engine. Review the export before applying edits.")

    # Modern browsers provide these APIs. Keep the module loader and jQuery.
    start = engine.index(b"/*!\n * https://github.com/paulmillr/es6-shim")
    end = engine.index(b"/*! jQuery v", start)
    engine = engine[:start] + b"\n" + engine[end:]

    # Escape user-visible text for the double-quoted icon label attribute.
    # The other three replacements operate on fixed grammar strings. Each
    # string in this exact engine has one relevant character.
    edits = (
        (
            b"""r.replace('"',"&quot;")""",
            b'r.replace(/&/g,"&amp;").replace(/"/g,"&quot;")'
            b'.replace(/</g,"&lt;").replace(/>/g,"&gt;")',
        ),
        (b'i.replace("*","+")', rb'i.replace(/\*/g,"+")'),
        (b'g.text.replace("*","*?")', rb'g.text.replace(/\*/g,"*?")'),
        (rb's.replace("[","[\\n\\r")', rb's.replace(/\[/g,"[\\n\\r")'),
    )
    for original, replacement in edits:
        if engine.count(original) != 1:
            raise ValueError("Expected one engine edit per pattern.")
        engine = engine.replace(original, replacement)
    if digest(engine) != REVIEWED:
        raise ValueError("Unexpected result. The export was left intact.")
    return prefix + marker + engine + closing + suffix


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify without writing")
    args = parser.parse_args()
    original = STORY.read_bytes()
    try:
        updated = harden(original)
    except ValueError as error:
        parser.error(str(error))
    if original != updated:
        if args.check:
            parser.error("The exported engine still needs the reviewed changes.")
        STORY.write_bytes(updated)
        print("Updated the embedded engine.")
    else:
        print("Verified the reviewed engine.")


if __name__ == "__main__":
    main()
