"""Pack verified Writerside output with Unix permissions suitable for Nginx."""
import gzip
import json
import stat
import sys
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

# Match the public IntelliJ SDK layout. Review both assets together on builder upgrades.
ASSET_ROOT = b"https://resources.jetbrains.com/writerside/apidoc/"
BUILDER_UI = ASSET_ROOT + b"6.32.0-b333/"
SDK_UI = ASSET_ROOT + b"6.31.0-b259/"
SCRIPT = b'<script defer src="sdk-tools.js"></script>'


class Article(HTMLParser):
    def __init__(self):
        super().__init__()
        self.active = False
        self.title = []
        self.body = []
        self.heading = False

    def handle_starttag(self, tag, attrs):
        if tag == "article":
            self.active = True
        if tag == "h1":
            self.heading = True
        if self.active and tag in ("p", "li", "tr", "td", "br", "h2", "h3", "h4", "pre"):
            self.body.append(" ")

    def handle_endtag(self, tag):
        if tag == "article":
            self.active = False
        if tag == "h1":
            self.heading = False

    def handle_data(self, text):
        if self.active:
            (self.title if self.heading else self.body).append(text)


def document(name, data):
    page = Article()
    page.feed(data.decode("utf8"))
    title = "".join(page.title).strip()
    if not title:
        raise ValueError(f"Missing search title: {name}")
    return [name, title, " ".join("".join(page.body).split())]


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
        pages = []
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
                    pages.append(document(entry.filename, data))
        if not pages or json.loads(gzip.decompress(site.read("sdk-search.bin"))) != pages:
            raise ValueError("Search index does not match published articles")
        site.getinfo("sdk-tools.js")
        for page in ("index.html", "welcome.html", "HelpTOC.json", "plugin-services.html"):
            site.getinfo(page)
        if not any(name.startswith("images/") for name in seen) or site.testzip():
            raise ValueError("Missing images or corrupt release")


def pack(directory, archive):
    with ZipFile(archive, "w", ZIP_DEFLATED, compresslevel=5) as site:
        pages = []
        for name, prefix in [("webHelpIJS2.zip", ""), ("webHelpImages.zip", "images/")]:
            with ZipFile(directory / name) as source:
                for entry in source.infolist():
                    if not entry.is_dir():
                        info = ZipInfo(prefix + entry.filename, entry.date_time)
                        info.create_system = 3
                        info.external_attr = (stat.S_IFREG | 0o644) << 16
                        data = align_frontend(info.filename, source.read(entry))
                        if info.filename.endswith(".html") and SDK_UI in data:
                            pages.append(document(info.filename, data))
                            data = data.replace(b"</head>", SCRIPT + b"</head>", 1)
                        site.writestr(info, data, compress_type=ZIP_DEFLATED)
        index = json.dumps(pages, ensure_ascii=False).encode()
        for name, data in [("sdk-search.bin", gzip.compress(index, compresslevel=5, mtime=0)),
                           ("sdk-tools.js", Path(__file__).with_name("sdk-tools.js").read_bytes())]:
            info = ZipInfo(name)
            info.create_system = 3
            info.external_attr = (stat.S_IFREG | 0o644) << 16
            site.writestr(info, data, compress_type=ZIP_DEFLATED)
    validate(archive)


if __name__ == "__main__":
    target = Path("intellij-platform-sdk.zip")
    if sys.argv[1] == "--check":
        validate(target)
    else:
        pack(Path(sys.argv[1]), target)
