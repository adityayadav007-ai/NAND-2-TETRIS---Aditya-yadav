# Part B - Hack Assembler (Python)
K = 3 -> K mod 3 = 0 -> **Extra feature 0: symbols.txt** (enabled by default).

    python assembler.py Add.asm
    python assembler.py Box.asm --feature 0     # labels + variables -> symbols.txt
    python assembler.py Prog.asm --feature 1    # clean "Line N: invalid instruction" errors
    python assembler.py Prog.asm --feature 2    # duplicate label detection
    python assembler.py Prog.asm --feature all

Pass 1 finds labels (ROM address of the next real instruction). Pass 2 translates A/C instructions;
new variables get RAM addresses from 16. `symbols.txt` is rewritten by each run (currently from Box.asm).
Compare with the official assembler on Add, Max, Rect and Pong (Pong.asm is in the course package).
