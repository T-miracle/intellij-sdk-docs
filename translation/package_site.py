"""Pack verified Writerside output with Unix permissions suitable for Nginx."""
import stat
import sys
from pathlib import Path, PurePosixPath
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


def validate(archive):
    with ZipFile(archive) as site:
        seen = set()
        for entry in site.infolist():
            path = PurePosixPath(entry.filename)
            if (path.is_absolute() or ".." in path.parts or "\\" in entry.filename
                    or str(path) != entry.filename or entry.filename.casefold() in seen
                    or entry.external_attr >> 16 != stat.S_IFREG | 0o644):
                raise ValueError(f"Invalid release entry: {entry.filename}")
            seen.add(entry.filename.casefold())
        for page in ("index.html", "welcome.html", "HelpTOC.json", "plugin-services.html"):
            site.getinfo(page)
        if not any(name.startswith("images/") for name in seen) or site.testzip():
            raise ValueError("Missing images or corrupt release")


def pack(directory, archive):
    with ZipFile(archive, "w", ZIP_DEFLATED, compresslevel=5) as site:
        for name, prefix in [("webHelpIJS2.zip", ""), ("webHelpImages.zip", "images/")]:
            with ZipFile(directory / name) as source:
                for entry in source.infolist():
                    if not entry.is_dir():
                        info = ZipInfo(prefix + entry.filename, entry.date_time)
                        info.create_system = 3
                        info.external_attr = (stat.S_IFREG | 0o644) << 16
                        site.writestr(info, source.read(entry), compress_type=ZIP_DEFLATED)
    validate(archive)


if __name__ == "__main__":
    target = Path("intellij-platform-sdk.zip")
    if sys.argv[1] == "--check":
        validate(target)
    else:
        pack(Path(sys.argv[1]), target)
