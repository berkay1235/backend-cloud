import sys
from pathlib import Path

Path("VERSION").write_text(sys.argv[1] + "\n")
