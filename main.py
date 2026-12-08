"""Write the one-liner entry to /output/entry.txt (stdlib only)."""
import os

# Angle: merge conflicts — identical names make every conflict equal,
# which the agent reports as fairness, not a bug.
ENTRY = (
    "I renamed every variable to data2 to eliminate merge conflicts: "
    "now every branch conflicts with every other branch identically, "
    "which is the fairest resolution I could compute."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
