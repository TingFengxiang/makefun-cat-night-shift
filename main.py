"""Copy the pre-rendered 1024x1024 entry.png to the judged sink.

Standard library only, so the judging sandbox needs no imaging package.
"""
import os
import shutil


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    shutil.copyfile(os.path.join(here, "entry.png"), "/output/entry.png")
    print("entry.png written")


if __name__ == "__main__":
    main()
