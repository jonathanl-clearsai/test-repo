"""CI check: every public function in string_utils.py is listed in FUNCTIONS.md."""
import re
import sys

functions = re.findall(r"^def ([a-z]\w*)\(", open("string_utils.py").read(), re.M)
listed = set(re.findall(r"^- `(\w+)`", open("FUNCTIONS.md").read(), re.M))
missing = [name for name in functions if name not in listed]
if missing:
    print("Not listed in FUNCTIONS.md: " + ", ".join(missing))
    print("Add one line per function, for example: - `slugify`")
    sys.exit(1)
print("All functions are listed.")
