# Lecture 19 - your own package, and what __name__ == "__main__" does.
#
# This example writes a small package into a temporary folder:
#     myshop/__init__.py
#     myshop/pricing.py
# then imports it, and runs pricing.py both directly and by import, in separate Python processes.
#
# Run:  python lectures/19-modules-and-the-standard-library/examples/own_package.py

import subprocess
import sys
import tempfile
from pathlib import Path

PRICING = """VAT_RATE = 0.15


def with_vat(price):
    return round(price * (1 + VAT_RATE), 2)


print(f"pricing.py is running with __name__ = {__name__!r}")

if __name__ == "__main__":
    print("  guarded block: a quick self-test ->", with_vat(100))
"""

with tempfile.TemporaryDirectory() as tmp:
    package = Path(tmp) / "myshop"
    package.mkdir()
    (package / "__init__.py").write_text("", encoding="utf-8")  # marks the folder as a package
    (package / "pricing.py").write_text(PRICING, encoding="utf-8")
    print("Created the package:")
    for path in sorted(package.iterdir()):
        print(f"  myshop/{path.name}")

    def run(code_or_file, *, script=False):
        args = [sys.executable, code_or_file] if script else [sys.executable, "-c", code_or_file]
        result = subprocess.run(args, cwd=tmp, capture_output=True, text=True, check=True)
        return result.stdout

    print("\n1. Running the module directly:  python myshop/pricing.py")
    direct = run(str(package / "pricing.py"), script=True)
    print("  " + direct.strip().replace("\n", "\n  "))

    print("\n2. Importing it:  from myshop.pricing import with_vat")
    imported = run("from myshop.pricing import with_vat; print('  imported with_vat(200) =', with_vat(200))")
    print("  " + imported.strip().replace("\n", "\n  "))

print("\nWhen imported, __name__ is the module's name, so the guarded block is skipped.")
assert "'__main__'" in direct and "guarded block" in direct
assert "'myshop.pricing'" in imported and "guarded block" not in imported and "230.0" in imported
