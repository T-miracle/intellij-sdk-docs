"""Pack verified Writerside output with Unix permissions suitable for Nginx."""
import json
from hashlib import sha256
import stat
import sys
from pathlib import Path, PurePosixPath
from stabilize_site import stabilize
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

# Match the public IntelliJ SDK layout. Review both assets together on builder upgrades.
ASSET_ROOT = b"https://resources.jetbrains.com/writerside/apidoc/"
BUILDER_UI = ASSET_ROOT + b"6.32.0-b333/"
SDK_UI = ASSET_ROOT + b"6.31.0-b259/"
SCRIPT = b'<script defer src="sdk-tools.js"></script>'


def align_frontend(name, data):
    if not name.endswith(".html") or ASSET_ROOT not in data:
        return data
    for attr in (b'href="', b'src="'):
        data = data.replace(attr + BUILDER_UI, attr + SDK_UI)
    if (b'href="' + SDK_UI + b'app.css"' not in data
            or b'src="' + SDK_UI + b'app.js"' not in data):
        raise ValueError(f"Review Writerside frontend compatibility: {name}")
    return data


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
            if entry.filename.endswith(".html"):
                data = site.read(entry)
                if align_frontend(entry.filename, data) != data:
                    raise ValueError(f"Unexpected Writerside frontend: {entry.filename}")
                if SDK_UI in data:
                    if data.count(SCRIPT) != 1:
                        raise ValueError(f"Missing site tools: {entry.filename}")
        site.getinfo("config.json")
        site.getinfo("sdk-tools.js")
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
                        data = align_frontend(info.filename, source.read(entry))
                        if info.filename == "config.json":
                            # The SDK has no productVersion. Pin both search filters for the WebHelp client.
                            config = json.loads(data)
                            config.update(searchProductId="intellij", searchProductVersion="current")
                            data = json.dumps(config, ensure_ascii=False).encode()
                        if info.filename.endswith(".html") and SDK_UI in data:
                            data = data.replace(b"</head>", SCRIPT + b"</head>", 1)
                        site.writestr(info, data, compress_type=ZIP_DEFLATED)
        info = ZipInfo("sdk-tools.js")
        info.create_system = 3
        info.external_attr = (stat.S_IFREG | 0o644) << 16
        site.writestr(info, Path(__file__).with_name(info.filename).read_bytes(), compress_type=ZIP_DEFLATED)
    manifest = stabilize(archive)
    Path("sdk-files.json").write_text(json.dumps(manifest, sort_keys=True, indent=2), encoding="utf8")
    print(len(manifest), "files, SHA-256:", sha256(archive.read_bytes()).hexdigest())
    validate(archive)


if __name__ == "__main__":
    target = Path("intellij-platform-sdk.zip")
    if sys.argv[1] == "--check":
        validate(target)
    else:
        pack(Path(sys.argv[1]), target)
