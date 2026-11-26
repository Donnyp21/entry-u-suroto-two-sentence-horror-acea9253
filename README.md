# Two-Sentence Horror

Competition: `u-suroto-two-sentence-horror-acea9253` (make.fun)

Final story:

> Every night my daughter asks the empty chair at dinner to pass the salt, and it always does. Tonight she looked at me and said, 'He wants your seat now.'

Character count: 153 of the 400-character cap in RULES.txt. Exactly two
sentences.

## How it works

`main.py` holds the story in a single `STORY` constant and writes it, exactly
and with no trailing additions, to `<output_dir>/entry.txt`, where the output
directory is `$MAKEFUN_OUTPUT_DIR`, else `$MAKEFUN_OUTPUT`, else `/output`.
Before writing it asserts the story is non-empty, a single block of text,
within the 400-character cap, and exactly two sentences (two periods, no
other sentence terminators). The program is deterministic: no network, no
randomness, no input — running it twice produces byte-identical output.
