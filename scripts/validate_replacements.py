"""Check a standalone BibTeX replacement file using BibTeX itself."""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


# Let BibTeX parse comments, nested braces, @string and either entry delimiter.
# This inventory style writes only citation keys, regardless of entry type.
KEY_STYLE = """ENTRY { title } {} {}
FUNCTION {emit.key} { cite$ write$ newline$ }
READ
ITERATE {emit.key}
"""


def run_bibtex(executable, directory, job, database, style, report_warnings=False):
    auxiliary = f"\\relax\n\\citation{{*}}\n\\bibstyle{{{style}}}\n\\bibdata{{{database}}}\n"
    (directory / f"{job}.aux").write_text(auxiliary, encoding="ascii")
    result = subprocess.run(
        [executable, job], cwd=directory, stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=90,
    )
    output = result.stdout.decode("utf-8", errors="replace")
    if result.returncode:
        raise ValueError(f"BibTeX failed on {database}.bib ({style}):\n{output.rstrip()}")
    if report_warnings and "Warning--" in output:
        print(output.rstrip(), file=sys.stderr)
    return (directory / f"{job}.bbl").read_bytes()


def keys(executable, directory, label):
    lines = run_bibtex(executable, directory, f"{label}-keys", label, "inventory").splitlines()
    if not lines:
        raise ValueError(f"No bibliography entries found in {label}.bib.")
    if len(lines) != len(set(lines)):
        raise ValueError(f"Duplicate citation keys in {label}.bib.")
    return set(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("replacement", type=Path, help="Standalone replacement .bib")
    parser.add_argument("--original", type=Path, help="Check keys against this original .bib")
    parser.add_argument("--style", type=Path, help="Compile with the project .bst (default: plain)")
    parser.add_argument("--show-bbl", action="store_true", help="Print the rendered bibliography for inspection")
    args = parser.parse_args()
    executable = shutil.which("bibtex")
    if executable is None:
        parser.exit(1, "BibTeX executable not found on PATH.\n")

    try:
        with tempfile.TemporaryDirectory(prefix="bib-replacement-check-") as temp:
            directory = Path(temp)
            shutil.copyfile(args.replacement, directory / "replacement.bib")
            (directory / "inventory.bst").write_text(KEY_STYLE, encoding="ascii")
            patch_keys = keys(executable, directory, "replacement")
            if args.original:
                shutil.copyfile(args.original, directory / "original.bib")
                missing = patch_keys - keys(executable, directory, "original")
                if missing:
                    names = ", ".join(k.decode("utf-8", "replace") for k in sorted(missing))
                    raise ValueError(f"Keys absent from original database (exact spelling): {names}")
                print(f"Matched {len(patch_keys)} exact citation keys in the original database.")

            style = "plain"
            if args.style:
                shutil.copyfile(args.style, directory / "projectstyle.bst")
                style = "projectstyle"
            rendered = run_bibtex(executable, directory, "formatted", "replacement", style, True)
            if not rendered.strip():
                raise ValueError("The selected bibliography style produced an empty .bbl.")
            print(f"BibTeX compiled {len(patch_keys)} replacement entries with {args.style or 'plain.bst'}.")
            if args.show_bbl:
                sys.stdout.flush()
                sys.stdout.buffer.write(rendered)
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
