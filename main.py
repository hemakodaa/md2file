from pathlib import Path
import re
import argparse

MD_FOLDER = "md_files"
# argparse_start

parser = argparse.ArgumentParser(
    prog="md2line", description="Splice YT transcript result into lines"
)
parser.add_argument("-p", "--path", type=str)
parser.add_argument("-a", "--all", action="store_true")
args = parser.parse_args()


def to_line(read: list[str]):
    compile = re.compile(r"(?:\[(?P<text>.*?)\])\((?P<link>.*?)\)", re.IGNORECASE)
    _ = [read.pop(i) for i, t in enumerate(read) if not t.strip()]
    transcription = read.pop()
    matches = compile.finditer(transcription)
    separate = [f"[{m.group('text')}]({m.group('link')})" for m in matches]
    result = "\n".join(separate)
    return result


def many_files():
    for p in Path(MD_FOLDER).iterdir():
        with open(p, "r") as f:
            read = f.readlines()
    print(to_line(read))


def one_file(p):
    with open(p, "r") as f:
        read = f.readlines()
    print(to_line(read))


def main():
    if not args.all and not args.path:
        exit(print(parser.print_help()))
    if args.all:
        many_files()
    if args.path:
        one_file(args.path)


if __name__ == "__main__":
    main()
