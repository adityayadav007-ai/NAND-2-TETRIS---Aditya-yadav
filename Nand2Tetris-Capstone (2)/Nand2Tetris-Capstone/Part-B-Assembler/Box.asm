// Box.asm  -  K = 3
// Start row = 3, height = 20, width = 16 * ((3 mod 4) + 1) = 64 pixels = 4 words, left edge.
// First word address = SCREEN + 32*3 = 16384 + 96 = 16480.
// Key pressed -> black box; key released -> box erased.
(LOOP)
    @KBD
    D=M
    @BLACK
    D;JNE
    @color
    M=0            // no key: white
    @PAINT
    0;JMP
(BLACK)
    @color
    M=-1           // key pressed: black (all 16 bits = 1)
(PAINT)
    @96            // 32 * K  (K = 3)
    D=A
    @SCREEN
    D=D+A
    @addr
    M=D            // addr = start of row 3
    @20
    D=A
    @rows
    M=D            // 20 rows to paint
(ROWLOOP)
    @4
    D=A
    @cols
    M=D            // 4 words per row
(COLLOOP)
    @color
    D=M
    @addr
    A=M
    M=D            // RAM[addr] = color
    @addr
    M=M+1          // next word
    @cols
    M=M-1
    D=M
    @COLLOOP
    D;JGT
    @28            // 32 - 4: jump to start of next row
    D=A
    @addr
    M=D+M
    @rows
    M=M-1
    D=M
    @ROWLOOP
    D;JGT
    @LOOP
    0;JMP
