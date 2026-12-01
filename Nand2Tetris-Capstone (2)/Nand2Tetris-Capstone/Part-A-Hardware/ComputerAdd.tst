// My own version (no .cmp). For marks use the official ComputerAdd.tst/.cmp from project 5.
load Computer.hdl,
output-file ComputerAdd.out,
output-list time%S1.4.1 reset%B2.1.2 ARegister[]%D1.7.1 DRegister[]%D1.7.1 PC[]%D0.4.0 RAM16K[0]%D1.7.1 RAM16K[1]%D1.7.1 RAM16K[2]%D1.7.1;

ROM32K load Add.hack,
output;
repeat 6 { tick, tock, output; }
