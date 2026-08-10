import os


def list_files(folder):
    """Return only files (not subdirectories) in the given folder."""
    return [
        f for f in os.listdir(folder)
        if os.path.isfile(os.path.join(folder, f))
    ]


def preview_renames(folder, prefix, extension):
    """Show what the files will be renamed to before doing it."""
    files = sorted(list_files(folder))

    if not files:
        print("No files found in the folder.")
        return []

    print(f"\nFound {len(files)} file(s). Preview of renames:")
    print(f"{'Original':<40} {'New Name'}")
    print("-" * 65)

    rename_plan = []
    for i, filename in enumerate(files, start=1):
        new_name = f"{prefix}_{i}{extension}"
        print(f"{filename:<40} {new_name}")
        rename_plan.append((filename, new_name))

    return rename_plan


def rename_files(folder, rename_plan):
    """Execute the rename plan."""
    success = 0
    errors = 0

    for old_name, new_name in rename_plan:
        old_path = os.path.join(folder, old_name)
        new_path = os.path.join(folder, new_name)

        # Avoid overwriting an existing file
        if os.path.exists(new_path) and old_name != new_name:
            print(f"  Skipped '{old_name}' → '{new_name}' already exists.")
            errors += 1
            continue

        try:
            os.rename(old_path, new_path)
            print(f"  Renamed: '{old_name}' → '{new_name}'")
            success += 1
        except Exception as e:
            print(f"  Error renaming '{old_name}': {e}")
            errors += 1

    print(f"\nDone. {success} renamed, {errors} skipped/failed.")


def main():
    print("=== File Renamer ===\n")

    # Get folder path
    folder = input("Enter folder path (or press Enter for current directory): ").strip()
    if not folder:
        folder = os.getcwd()

    if not os.path.isdir(folder):
        print(f"Error: '{folder}' is not a valid directory.")
        return

    print(f"Target folder: {folder}")

    # Get prefix
    prefix = input("Enter file prefix (e.g. 'file', 'photo', 'doc'): ").strip()
    if not prefix:
        prefix = "file"

    # Get extension
    extension = input("Enter file extension (e.g. '.txt', '.jpg') or press Enter to keep original: ").strip()
    keep_original_ext = not extension

    # Build rename plan
    files = sorted(list_files(folder))

    if not files:
        print("No files found in the folder.")
        return

    print(f"\nFound {len(files)} file(s). Preview of renames:")
    print(f"{'Original':<40} {'New Name'}")
    print("-" * 65)

    rename_plan = []
    for i, filename in enumerate(files, start=1):
        if keep_original_ext:
            _, ext = os.path.splitext(filename)
        else:
            ext = extension

        new_name = f"{prefix}_{i}{ext}"
        print(f"{filename:<40} {new_name}")
        rename_plan.append((filename, new_name))

    # Confirm before renaming
    print()
    confirm = input("Proceed with renaming? (yes/no): ").strip().lower()
    if confirm in ("yes", "y"):
        rename_files(folder, rename_plan)
    else:
        print("Renaming cancelled. No files were changed.")


if __name__ == "__main__":
    main()
