import os

ENTRY = """1. Stop simmering. Ladle 2 cups broth into a jar; chill it to season an unsalted soup later.
2. Stir in 2 cups hot water plus 1 cup rinsed canned beans or frozen peas. Simmer 6 minutes.
3. Taste. Still harsh? Add 1 more cup hot water and simmer 3 minutes.
4. Off heat, stir in 2 teaspoons lemon juice or vinegar and 1 teaspoon sugar; wait 1 minute, taste.
5. Serve with bread or rice, no salt at the table.
Why: removing salty broth and adding unsalted volume lowers salt in every spoonful; acid and sugar only soften how salty it tastes.
"""


def main():
    # Write the rescue plan where the judge reads it.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
