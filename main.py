import os
from pathlib import Path

LINE = (
    "Please select all squares containing a bicycle. "
    "We know you're human. Now let's see how badly you want your own account back."
)

if __name__ == '__main__':
    output = Path(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'))
    output.mkdir(parents=True, exist_ok=True)
    (output / 'entry.txt').write_text(LINE, encoding='utf-8')
