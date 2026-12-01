# Nand2Tetris Capstone - Make the Computer Draw a Box
**K = 3**: K mod 3 = 0 (symbols.txt), K mod 4 = 3, start row 3, height 20, width 64 px (4 words), left = 0.

## Objectives / Technologies
Build the Hack computer (HDL, Hardware Simulator), a two-pass Python assembler, and a keyboard-driven box program (CPU Emulator).

## Hardware architecture
ROM32K -> CPU (A reg, D reg, ALU, PC) <-> Memory (RAM16K 0-16383, Screen 16384-24575, KBD 24576).
Control: instruction[15] selects A/C; bit12 = a (A or M); bits11-6 ALU control; bits5-3 dest A,D,M; bits2-0 jump.

## Assembler / Box algorithm
See Part-B-Assembler/README.md and Part-C-Box/README.md.

## Run on Windows (VS Code terminal)
    cd Part-B-Assembler
    python assembler.py Box.asm
    python assembler.py Add.asm
Hardware Simulator: File > Load Chip > CPU.hdl, load script CPU.tst, Run. Repeat for Memory, Computer*.tst.
Official .tst/.cmp files are in nand2tetris\projects\05 - use those for the graded comparison.
CPU Emulator: File > Load Program > Box.hack.

## Testing status
Python assembler: Add, Max, Rect, Box assembled; error features exercised in my sandbox; Box.hack run in a small Python Hack simulator I wrote (not the official tools).
HDL and the CPU Emulator run: **not yet tested in the official tools - do this and add screenshots.**
