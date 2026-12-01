// My own small CPU test: @12345, D=A, @1000, M=D  (no .cmp file; read the .out by eye)
load CPU.hdl,
output-file CPU.out,
output-list time%S0.4.0 inM%D0.6.0 instruction%B0.16.0 reset%B2.1.2 outM%D1.6.0 writeM%B3.1.3 addressM%D0.5.0 pc%D0.5.0;

set instruction %B0011000000111001, set inM 0, set reset 0, tick, output, tock, output;
set instruction %B1110110000010000, tick, output, tock, output;
set instruction %B0000001111101000, tick, output, tock, output;
set instruction %B1110001100001000, tick, output, tock, output;
