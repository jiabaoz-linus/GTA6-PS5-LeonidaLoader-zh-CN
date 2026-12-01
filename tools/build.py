"""Apply the Simplified Chinese menu and catalogs to a verified LeonidaLoader v0.3b1 ELF."""
import argparse
import hashlib
import html
import json
import re
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORIGINAL = "f22af88fb5882584f5ec259a03a714b6c157e01d3f668cde7e0906b3561e9cb2"
MENU = "cc0f6bdb476736b1ca4be15a3c1742418096c8741e112c8ba81e72c57a0faf6c"
DATABASE = 0x721E60
DATABASE_SIZE = 0x75A00
PAGE = 512
INDEX = 0x9B160
INNER_BASE = 0x2A590


def catalog(name):
    return json.loads((ROOT / "catalog" / (name + ".json")).read_text(encoding="utf-8"))


def digest(blob):
    return hashlib.sha256(blob).hexdigest()


def cstring(blob, start):
    return bytes(blob[start:blob.index(0, start)]).decode("utf-8")


def localize_menu_font(result):
    """Let Scaleform resolve the default face for the menu's dynamic text fields."""
    # The original formatter appends the theme ID and copies fixed-length fragments.
    # Keep the ID as metadata so that size, color and alignment are built as before.
    attributes = (
        (0x8D532, b'<p align="center"><font face="$font'),
        (0x8E1AC, b'</font><font face="$font'),
        (0x8E1E3, b'"><font face="$font'),
    )
    # These three field initializers explicitly set TextField.embedFonts to true.
    # Validate the whole assignment, then change only the Boolean value.
    fields = (
        (0x5D922, bytes.fromhex("48 c7 80 c8 08 00 00 01 00 00 00")),
        (0x78722, bytes.fromhex("49 c7 47 20 01 00 00 00")),
        (0x7B352, bytes.fromhex("48 c7 41 20 01 00 00 00")),
    )
    for offset, expected in (*attributes, *fields):
        if result[offset:offset + len(expected)] != expected:
            raise ValueError(f"菜单字体格式与 v0.3b1 不匹配：{offset:#x}")
    for offset, fragment in attributes:
        result[offset:offset + len(fragment)] = fragment.replace(b'face="$font', b'data-font="')
    for offset, assignment in fields:
        result[offset + len(assignment) - 4] = 0


def localize_models(original, result):
    cursor, limit = 0xA90B0, 0xA9590
    if any(result[cursor:limit]):
        raise ValueError("文本预留区与此版本不匹配")
    stored = {}
    def put(text):
        nonlocal cursor
        if text not in stored:
            encoded = text.encode("utf-8") + b"\0"
            if "\0" in text or cursor + len(encoded) > limit:
                raise ValueError(f"文本预留区容量不足或含有空字符：{text}")
            stored[text] = cursor
            result[cursor:cursor + len(encoded)] = encoded
            cursor += len(encoded)
        return stored[text]

    names = catalog("weapons")
    tables = [
        (names, 0x9F8A0, 0x9D590, 106, 28, 22, "H"),
        (names, 0x9F8A0, 0x9FF80, 14, 12, 4, "I"),
        (catalog("vehicles"), 0x9F2E0, 0x9C120, 327, 16, 14, "H"),
        (catalog("vehicles"), 0x9F2E0, 0x9E430, 24, 12, 4, "I"),
    ]
    for translations, base, start, count, stride, field, fmt in tables:
        used = 0
        for i in range(count):
            at = start + i * stride + field
            old = struct.unpack_from("<" + fmt, original, at)[0]
            current = struct.unpack_from("<" + fmt, result, at)[0]
            if not old:
                if current:
                    raise ValueError("原有游戏文本索引发生变化")
                continue
            english = html.unescape(cstring(original, base + old))
            chinese = translations[english]
            if cstring(result, base + current) != chinese:
                struct.pack_into("<" + fmt, result, at, put(chinese) - base)
            index = struct.unpack_from("<" + fmt, result, at)[0]
            if cstring(result, base + index) != chinese:
                raise ValueError(english)
            used += 1
        print(f"{count} 条记录，{used} 个显示名索引")
    for at in range(0xA97B8, 0xB2338, 24):
        location, kind, addend = struct.unpack_from("<QQq", original, at)
        if kind == 8 and 0x87500 <= INNER_BASE + location < 0x87538:
            english = html.unescape(cstring(original, INNER_BASE + addend))
            if english in names:
                address = put(names[english])
                struct.pack_into("<q", result, at + 16, address - INNER_BASE)
                if cstring(result, address) != names[english]:
                    raise ValueError(english)
    section = 0x29590 + struct.unpack_from("<Q", original, 0x29590 + 40)[0] + 4 * 64
    struct.pack_into("<Q", result, section + 32, cursor - 0x89690)


def translate_place(name, note, places, qualifiers):
    name, note = html.unescape(name), html.unescape(note)
    core = name.removesuffix(note).rstrip() if note else name
    parts = [places[part] for part in core.split(" - ")]
    if note.startswith("("):
        match = re.fullmatch(r"\((.+?)(?:, (\d+) m)?\)(?: (#\d+))?", note)
        description, meters, number = match.groups()
        note = "(" + qualifiers[description] + ("," + meters + "m" if meters else "") + ")" + (number or "")
    return "·".join(parts) + note, note


def read_group(blob, first, count):
    rows = []
    for page in range(first, first + count):
        if struct.unpack_from("<I", blob, INDEX + 4 * (page - 1))[0] != len(rows):
            raise ValueError(f"第 {page} 页首条记录序号错误")
        begin = DATABASE + page * PAGE
        cursor = begin + 2
        for _ in range(struct.unpack_from("<H", blob, begin)[0]):
            metadata = bytes(blob[cursor:cursor + 24])
            cursor += 24
            fields = []
            for _ in range(2):
                end = blob.index(0, cursor, begin + PAGE)
                fields.append(bytes(blob[cursor:end]).decode("utf-8"))
                cursor = end + 1
            rows.append((metadata, *fields))
        if any(blob[cursor:begin + PAGE]):
            raise ValueError(f"第 {page} 页尾部异常")
    return rows


def pack_pages(rows, count):
    pages = [[]]
    used = 2
    for metadata, name, note in rows:
        record = metadata + name.encode() + b"\0" + note.encode() + b"\0"
        if len(record) > PAGE - 2 or "\0" in name + note:
            raise ValueError(name)
        if used + len(record) > PAGE:
            pages.append([])
            used = 2
        pages[-1].append(record)
        used += len(record)
    if len(pages) > count:
        raise ValueError(f"译名需 {len(pages)} 页，当前版容量为 {count} 页")
    while len(pages) < count:
        i = max(range(len(pages)), key=lambda i: len(pages[i]))
        cut = len(pages[i]) // 2
        if not cut:
            raise ValueError("分页数与记录数不匹配")
        pages[i:i + 1] = [pages[i][:cut], pages[i][cut:]]
    return pages


def checksum(blob):
    value = 2166136261
    for byte in blob[DATABASE + PAGE:DATABASE + DATABASE_SIZE]:
        value = ((value ^ byte) * 16777619) & 0xFFFFFFFF
    return value


def localize_map(original, result):
    places, qualifiers = catalog("places"), catalog("qualifiers")
    before = checksum(original)
    if before != struct.unpack_from("<I", original, DATABASE + 8)[0]:
        raise ValueError("原地图资源校验失败")
    for slot in (2, 3):
        first, count = struct.unpack_from("<II", original, DATABASE + 20 + slot * 8)
        expected = [(meta, *translate_place(name, note, places, qualifiers))
                    for meta, name, note in read_group(original, first, count)]
        ordinal = 0
        for page, records in enumerate(pack_pages(expected, count), first):
            struct.pack_into("<I", result, INDEX + 4 * (page - 1), ordinal)
            ordinal += len(records)
            packed = struct.pack("<H", len(records)) + b"".join(records)
            begin = DATABASE + page * PAGE
            result[begin:begin + PAGE] = packed.ljust(PAGE, b"\0")
        if read_group(result, first, count) != expected:
            raise ValueError("地图名称、位置或顺序回读失败")
        print(f"逐条回读 {ordinal} 个地图条目，{count} 页")
    after = checksum(result)
    for at in (DATABASE + 8, 0x55E6A, 0x55E85, 0x55E99, 0x5608A):
        if struct.unpack_from("<I", result, at)[0] != before:
            raise ValueError("地图校验值与基础版本不匹配")
        struct.pack_into("<I", result, at, after)


def main():
    parser = argparse.ArgumentParser(description="为经校验的 LeonidaLoader v0.3b1 应用简体中文界面和名称。")
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    original = args.source.read_bytes()
    if digest(original) != ORIGINAL:
        parser.error("请使用受支持的 v0.3b1 原版文件。其他版本需要先适配。")
    result = bytearray(original)
    delta = json.loads((ROOT / "versions/v0.3b1-menu.json").read_text(encoding="utf-8"))
    for offset, value in delta.items():
        start = int(offset, 16)
        raw = bytes.fromhex(value)
        result[start:start + len(raw)] = raw
    if digest(result) != MENU:
        raise ValueError("基础菜单汉化校验失败")
    localize_models(original, result)
    localize_map(original, result)
    localize_menu_font(result)
    if args.output.exists():
        if args.output.read_bytes() != result:
            parser.error("输出路径已有其他文件，请选择新文件名")
    else:
        with args.output.open("xb") as output:
            output.write(result)
    if args.output.read_bytes() != result:
        raise IOError("输出文件回读失败")
    print("SHA-256", digest(result))


if __name__ == "__main__":
    main()
