"""Load resource URNs from data/resources.txt into Neo4j.

Run from the project root:
    python -m scripts.seed
    python -m scripts.seed path/to/other_file.txt

Safe to run repeatedly: MERGE plus the uniqueness constraint means a URN
that already exists is never duplicated.
"""

import sys
from pathlib import Path

from app.neo4j_client import create_driver, ensure_constraints
from app.lineage_service import process_urn

DEFAULT_FILE = Path(__file__).resolve().parent.parent / "data" / "resources.txt"


def read_urns(path: Path) -> list[str]:
    urns = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            urns.append(line)
    return urns


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_FILE
    urns = read_urns(path)

    driver = create_driver()
    try:
        ensure_constraints(driver)
        for urn in urns:
            process_urn(driver, urn)  # validates, then MERGEs
            print(f"loaded {urn}")
    finally:
        driver.close()

    print(f"Done: {len(urns)} URN(s) from {path}")


if __name__ == "__main__":
    main()
