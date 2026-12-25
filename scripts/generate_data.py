"""Generate the synthetic calibration (seed 7) and test (seed 42) corpora into data/."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from simcheck.corpus import generate_code, generate_essays  # noqa: E402
from simcheck.io import write_corpus  # noqa: E402

SPLITS = {"calibration": 7, "test": 42}


def main(out: Path = ROOT / "data") -> None:
    for name, seed in SPLITS.items():
        items = generate_essays(seed) + generate_code(seed)
        write_corpus(items, out / name)
        print(f"{name}: seed={seed} essays={sum(i.kind == 'essay' for i in items)} "
              f"code={sum(i.kind == 'code' for i in items)} -> {out / name}")


if __name__ == "__main__":
    main()
