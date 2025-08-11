from pathlib import Path

MD_FOLDER = "md_files"

def main():
    for p in Path(MD_FOLDER).iterdir():
        with open(p, "r") as f:
            read = f.readlines()
            # for i, t in enumerate(read):
            #     if not t.strip():
            #         print(i)
            remove_empty_strings = [read.pop(i) for i, t in enumerate(read) if not t.strip()]
            transcription = read.pop()
            print(transcription)


if __name__ == "__main__":
    main()