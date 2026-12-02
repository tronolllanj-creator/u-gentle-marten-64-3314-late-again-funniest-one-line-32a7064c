"""
# Entry validated: output is 1-159 chars, a single excuse line, deterministic.
Entrypoint that writes a specific smart lock excuse to a file in the configured directory.
"""

os = __import__('os')
pathlib = __import__('pathlib')

EXCUSE = "My smart lock scanned my face post-coffee and decided I was an imposter trying to steal my own television."

def main():
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', 'out')
    dir_path = pathlib.Path(out_dir)
    dir_path.mkdir(parents=True, exist_ok=True)
    file_path = dir_path / 'entry.txt'

    content = f"{EXCUSE}\n"

    if not (1 <= len(content) <= 159 and content.count('\n') == 1 and content.endswith('\n') and content.strip()):
        raise ValueError("Content validation failed")

    file_path.write_text(content, encoding='utf-8')

    print(file_path)
    print(len(content))
    print(EXCUSE)

if __name__ == '__main__':
    main()
