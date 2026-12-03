import os
import sys


def main() -> int:
    """Write the contest excuse to $MAKEFUN_OUTPUT_DIR/entry.txt."""
# Entry validated: output is 1-159 chars, a single excuse line, deterministic.
    EXCUSE = "Sorry I'm late, my GPS rerouted me through a mall food court because it classified my sandwich as a destination."
    content = EXCUSE + '\n'
    
    # Validate
    if not (1 <= len(content) <= 159
            and content.count(chr(10)) == 1
            and content.endswith(chr(10))
            and content.strip()):
        raise ValueError('Invalid excuse content')
    
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', 'out')
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, 'entry.txt')
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(output_path)
    print(len(content))
    print(EXCUSE)
    return 0


if __name__ == '__main__':
    sys.exit(main())
