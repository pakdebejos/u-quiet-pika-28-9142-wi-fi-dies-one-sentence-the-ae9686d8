"""Full 2004: one-line entry for make.fun.

The program writes exactly one line - one funny sentence giving a plan for when the Wi-Fi dies completely - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 129 UTF-8 characters, inside the 1-240 gate.
"""
import os

LINE = 'When the Wi-Fi dies, we go full 2004: burn a mix CD, print directions to the kitchen, and argue about a movie nobody can look up.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
