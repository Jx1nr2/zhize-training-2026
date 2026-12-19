"""统计目录下的文件数量、类型和大小，仅使用 Python 标准库。"""

import argparse
import os
from pathlib import Path


def scan_files(root):
    """递归统计文件；跳过隐藏项和符号链接，记录无法访问的路径。"""
    stats = {}
    errors = []

    def on_error(error):
        errors.append(str(error))

    for folder, directories, filenames in os.walk(root, onerror=on_error):
        directories[:] = [
            name for name in directories
            if not name.startswith(".") and not (Path(folder) / name).is_symlink()
        ]
        for name in filenames:
            path = Path(folder) / name
            if name.startswith(".") or path.is_symlink():
                continue
            try:
                if not path.is_file():
                    continue
                size = path.stat().st_size
            except OSError as error:
                on_error(error)
                continue
            extension = path.suffix.lower() or "（无扩展名）"
            group = stats.setdefault(extension, {"count": 0, "bytes": 0})
            group["count"] += 1
            group["bytes"] += size
    return stats, errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", nargs="?", default=".", help="要统计的目录，默认为当前目录")
    args = parser.parse_args()
    root = Path(args.directory).expanduser().resolve()
    if not root.is_dir():
        parser.error(f"目录不存在或不是文件夹：{root}")

    stats, errors = scan_files(root)
    total_count = sum(item["count"] for item in stats.values())
    total_size = sum(item["bytes"] for item in stats.values())

    print(f"统计目录：{root}")
    print("统计范围：递归子目录，跳过隐藏项和符号链接")
    print(f"文件总数：{total_count}")
    print(f"总大小：{total_size:,} 字节（{total_size / 1024:.2f} KiB）")
    print("\n按文件类型统计：")
    if not stats:
        print("（没有可统计的文件）")
    for extension, item in sorted(stats.items(), key=lambda pair: (-pair[1]["count"], pair[0])):
        print(f"  {extension:<12} {item['count']:>6} 个  {item['bytes']:>12,} 字节")
    if errors:
        print(f"\n有 {len(errors)} 项访问失败，以上为部分统计：")
        for error in errors:
            print(f"  {error}")


if __name__ == "__main__":
    main()
