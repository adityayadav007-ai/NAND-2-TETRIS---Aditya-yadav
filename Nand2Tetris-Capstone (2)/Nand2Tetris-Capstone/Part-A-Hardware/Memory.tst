// My own small Memory test: write and read RAM, Screen, and read Keyboard
load Memory.hdl,
output-file Memory.out,
output-list time%S1.4.1 in%D1.6.1 load%B2.1.2 address%D1.5.1 out%D1.6.1;

set in 12345, set load 1, set address 0, tick, tock, output;
set load 0, tock, output;
set in -1, set load 1, set address 16384, tick, tock, output;
set load 0, set address 16384, tock, output;
set address 24576, tock, output;
