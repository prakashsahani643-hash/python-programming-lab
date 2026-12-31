"""Preview file moves in one folder. Only move files after confirmation."""

from pathlib import Path
import shutil

GROUPS = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp"},
    "Documents": {".txt", ".pdf", ".docx", ".pptx", ".xlsx", ".csv"},
    "Audio": {".mp3", ".wav", ".ogg"},
    "Videos": {".mp4", ".mkv", ".mov"},
    "Archives": {".zip", ".tar", ".gz"},
}


def category(path):
    for group, extensions in GROUPS.items():
        if path.suffix.lower() in extensions:
            return group
    return "Other"


def preview(folder):
    moves = []
    for file in sorted(folder.iterdir()):
        if file.name.startswith(".") or file.is_symlink() or not file.is_file():
            continue
        if file.resolve() == Path(__file__).resolve():
            continue
        destination = folder / category(file) / file.name
        moves.append((file, destination))
    return moves


def organize(moves):
    count = 0
    for source, dest in moves:
        try:
            if dest.parent.is_symlink() or dest.is_symlink() or dest.exists():
                print(f"Skipped {source.name}: destination already in use.")
                continue
            dest.parent.mkdir(exist_ok=True)
            shutil.move(str(source), str(dest))
            count += 1
        except OSError as error:
            print(f"Skipped {source.name}: {error}")
    return count


def main():
    name = input("Folder to organize: ").strip().strip('"')
    if not name:
        return
    folder = Path(name).expanduser().resolve()
    if not folder.is_dir() or folder == folder.parent or folder == Path.home():
        print("Choose a specific folder, such as a test folder.")
        return
    if (folder / ".git").exists() or folder == Path(__file__).resolve().parent:
        print("Choose a separate folder outside the lab files.")
        return
    try:
        moves = preview(folder)
    except OSError as error:
        print(error)
        return
    if not moves:
        print("No files to organize.")
        return
    print(f"Preview for {folder}")
    for source, dest in moves:
        print(f"{source.name} -> {dest.relative_to(folder)}")
    if input("Type MOVE to organize these files: ").strip() == "MOVE":
        print(f"Files moved: {organize(moves)}")
    else:
        print("No files moved.")


if __name__ == "__main__":
    main()
