"""One Image: Dog Pretending It Never Touched the Sofa Cushion (make.fun).

Copies the original 1024x1024 golden retriever image (entry.jpg, 325,147
bytes, under the 1 MiB gate cap) to /output/entry.png. The gate accepts a
whole PNG or JPEG at that path. MAKEFUN_OUTPUT_DIR stands in for /output
outside the grader. The golden retriever sits proudly in the exploded
sofa cushion fluff, pretending nothing happened.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    src = HERE / "entry.jpg"
    assert src.stat().st_size <= 1_048_576, src.stat().st_size
    shutil.copyfile(src, out / "entry.png")
    print(f"Wrote entry.png ({src.stat().st_size} bytes, 1024x1024 JPEG)")


if __name__ == "__main__":
    main()
