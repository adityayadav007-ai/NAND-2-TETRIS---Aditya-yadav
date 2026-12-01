# Part C - Box.asm (K = 3)
- Start row 3, height 20 (rows 3-22), width 16 x ((3 mod 4)+1) = 64 pixels = 4 words, left edge.
- First word = SCREEN + 32*3 = 16480. After each row, add 32-4 = 28 to reach the next row.
- Loop: read KBD; nonzero -> color=-1 (black), zero -> color=0 (white); repaint 20x4 words.
Build: `python ..\Part-B-Assembler\assembler.py Box.asm`, then load Box.hack in the CPU Emulator
(set animation to "No animation"/fast, tick Run, then use "Keyboard" and press a key).
