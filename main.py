import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True

from shutil import copyfile
from tempfile import TemporaryDirectory


def main():
    root = os.path.dirname(os.path.abspath(__file__))
    os.makedirs("/output", exist_ok=True)
    destination = "/output/entry.png"
    try:
        import render

        with TemporaryDirectory(prefix="news-", dir="/output") as staging:
            source = render.render(os.path.join(staging, "entry.png"))
            copyfile(source, destination)
    except Exception:
        copyfile(os.path.join(root, "entry.png"), destination)
    os.chmod(destination, 0o644)


if __name__ == "__main__":
    main()
