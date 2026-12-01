# Capstone Report - Make the Computer Draw a Box
Name: ______  Roll no.: ______  **K = 3**  (K mod 3 = 0, K mod 4 = 3)

## 1. Introduction & 2. Problem statement
Make the Hack computer draw a black box while a key is held, and erase it on release, using hardware I built and my own assembler.

## 3. Objectives
Build CPU, Memory, Computer; write a two-pass assembler; write Box.asm.

## 4. Hardware architecture
ROM32K, CPU, Memory (RAM16K, Screen, Keyboard), 16-bit words, Harvard-style separate ROM.

## 5. CPU design
A-register input chosen by instruction[15]; loadA = !instr[15] OR instr[5]; D loads when C-instr and bit 4; ALU y-input from A or M (bit 12); writeM = C-instr AND bit 3; jump = (j1&ng)|(j2&zr)|(j3&pos), gated by instr[15]; PC has inc=true.

## 6. Memory design
address[14]=0 -> RAM16K; 10 -> Screen (13 bits); 11 -> Keyboard. Two DMux select the load target, two Mux16 select the output.

## 7-8. Assembler and two-pass explanation
Pass 1: strip comments/blanks, record (LABEL) -> next ROM address. Pass 2: @n -> 0 + 15-bit binary; symbols via table (predefined, labels, variables from RAM 16); dest=comp;jump -> 111 + comp(7) + dest(3) + jump(3). Extra feature 0 writes symbols.txt (Box: LOOP=0, BLACK=8, PAINT=10, ROWLOOP=20, COLLOOP=24; color=16, addr=17, rows=18, cols=19).

## 9. Box algorithm
Start address = 16384 + 32*3 = 16480. Per row write 4 words (64 px), then addr += 28. Repeat 20 rows. color = -1 if KBD != 0 else 0.

## 10. Test cases and results
| Test | Result |
|---|---|
| CPU.tst | (fill in after running in the Hardware Simulator) |
| Memory.tst | (fill in) |
| Computer.tst / Add / Max / Rect | (fill in) |
| Assembler vs official (Add, Max, Rect, Pong) | (fill in) |
| Box in CPU Emulator | (fill in) |

## 11. Screenshots
(Insert each test result, assembler output, box on screen.)

## 12. Mistake I fixed
(Write one paragraph about a real mistake you hit and fixed.)

## Conclusion
(Write 2-3 lines after your tests pass.)
