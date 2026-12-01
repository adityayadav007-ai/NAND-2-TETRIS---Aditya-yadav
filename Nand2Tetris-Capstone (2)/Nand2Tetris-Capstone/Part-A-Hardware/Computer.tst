// My own small Computer test: run whatever program is loaded in ROM for a few cycles.
load Computer.hdl,
output-file Computer.out,
output-list time%S1.4.1 reset%B2.1.2 ARegister[]%D1.7.1 DRegister[]%D1.7.1 PC[]%D0.4.0 RAM16K[0]%D1.7.1;

ROM32K load Add.hack,
output;
repeat 6 { tick, tock, output; }
