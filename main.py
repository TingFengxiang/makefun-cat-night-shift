"""Write the pre-rendered night shift image to the judging directory."""

from pathlib import Path
from shutil import copyfile


def write_entry(directory: Path) -> Path:
    image = Path(__file__).resolve().with_name("entry.png")
    directory.mkdir(parents=True, exist_ok=True)
    destination = directory / image.name
    copyfile(image, destination)
    return destination


if __name__ == "__main__":
    written = write_entry(Path("/output"))
    print(f"{written.name} written")
