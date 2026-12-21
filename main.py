"""Santa's late delivery excuse: one line, written to /output/entry.txt."""

import hashlib
import os

EXPECTED_SHA256 = "91db4d7d15e629d58a1bc1dcb9ad8868001979557bd02f0617bb40654e181ac7"
EXPECTED_BYTES = 109

LINE = (
    "Sorry I'm late \u2014 last year's cookies were store-bought, "
    "so the reindeer held a vote before letting me land."
)


def main() -> None:
    payload = LINE.encode("utf-8")
    assert len(payload) == EXPECTED_BYTES, len(payload)
    assert hashlib.sha256(payload).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
