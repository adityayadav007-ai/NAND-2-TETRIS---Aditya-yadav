"""
Hack Assembler (Nand2Tetris) - converts  .asm  ->  .hack
Usage:  python assembler.py Prog.asm [--feature 0|1|2|all]

K = 3  ->  K mod 3 = 0  ->  EXTRA FEATURE 0 (symbols.txt) is the one enabled by default.
All three extra features exist; choose one with --feature.
"""
import sys
import os

K = 3
DEFAULT_FEATURE = K % 3          # 0 -> symbols.txt, 1 -> invalid-instruction errors, 2 -> duplicate labels

# ---------- lookup tables from the official Hack specification ----------
COMP = {
    "0": "0101010", "1": "0111111", "-1": "0111010", "D": "0001100",
    "A": "0110000", "!D": "0001101", "!A": "0110001", "-D": "0001111",
    "-A": "0110011", "D+1": "0011111", "A+1": "0110111", "D-1": "0001110",
    "A-1": "0110010", "D+A": "0000010", "D-A": "0010011", "A-D": "0000111",
    "D&A": "0000000", "D|A": "0010101",
    "M": "1110000", "!M": "1110001", "-M": "1110011", "M+1": "1110111",
    "M-1": "1110010", "D+M": "1000010", "D-M": "1010011", "M-D": "1000111",
    "D&M": "1000000", "D|M": "1010101",
}
DEST = {"": "000", "M": "001", "D": "010", "MD": "011",
        "A": "100", "AM": "101", "AD": "110", "AMD": "111"}
JUMP = {"": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
        "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111"}

PREDEFINED = {"SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
              "SCREEN": 16384, "KBD": 24576}
for i in range(16):
    PREDEFINED["R%d" % i] = i


class AsmError(Exception):
    """Our own error type, so we can print a friendly message instead of a crash."""
    def __init__(self, line_no, message):
        Exception.__init__(self, "Line %d: %s" % (line_no, message))


def clean(line):
    """Remove comments and all whitespace."""
    return line.split("//")[0].replace(" ", "").replace("\t", "").strip()


def first_pass(lines, check_duplicates):
    """Find labels like (LOOP). Store label -> ROM address of the NEXT real instruction."""
    symbols = dict(PREDEFINED)
    labels = {}
    rom = 0
    cleaned = []                       # (source line number, instruction text)
    for line_no, raw in enumerate(lines, 1):
        text = clean(raw)
        if text == "":
            continue                   # blank line or comment only
        if text.startswith("("):
            if not text.endswith(")") or len(text) < 3:
                raise AsmError(line_no, "invalid label '%s'" % text)
            name = text[1:-1]
            if check_duplicates and name in labels:
                raise AsmError(line_no, "duplicate label '%s' (first defined at ROM address %d)"
                               % (name, labels[name]))
            labels[name] = rom
            symbols[name] = rom
        else:
            cleaned.append((line_no, text))
            rom += 1                   # only real instructions take ROM space
    return symbols, labels, cleaned


def translate_c(text, line_no):
    """C-instruction  dest=comp;jump  ->  111 a cccccc ddd jjj"""
    dest, jump = "", ""
    if "=" in text:
        dest, text = text.split("=", 1)
    if ";" in text:
        text, jump = text.split(";", 1)
    if dest not in DEST or text not in COMP or jump not in JUMP:
        raise AsmError(line_no, "invalid instruction")
    return "111" + COMP[text] + DEST[dest] + JUMP[jump]


def second_pass(cleaned, symbols):
    """Translate every instruction; give new variables RAM addresses from 16."""
    out = []
    variables = {}
    next_var = 16
    for line_no, text in cleaned:
        if text.startswith("@"):
            sym = text[1:]
            if sym == "":
                raise AsmError(line_no, "invalid instruction")
            if sym.isdigit():
                value = int(sym)
            elif sym[0].isdigit():
                raise AsmError(line_no, "invalid instruction")
            else:
                if sym not in symbols:
                    symbols[sym] = next_var
                    variables[sym] = next_var
                    next_var += 1
                value = symbols[sym]
            if value > 32767:
                raise AsmError(line_no, "address too large")
            out.append(format(value, "016b"))
        else:
            out.append(translate_c(text, line_no))
    return out, variables


def write_symbols(path, labels, variables):
    """Feature 0: save every label and variable with its address."""
    with open(path, "w") as f:
        f.write("Labels (ROM addresses)\n")
        for name, addr in labels.items():
            f.write("%s = %d\n" % (name, addr))
        f.write("\nVariables (RAM addresses)\n")
        for name, addr in variables.items():
            f.write("%s = %d\n" % (name, addr))


def main():
    args = sys.argv[1:]
    feature = str(DEFAULT_FEATURE)
    if "--feature" in args:
        i = args.index("--feature")
        if i + 1 >= len(args):
            print("Error: --feature needs a value (0, 1, 2 or all)")
            return 1
        feature = args[i + 1]
        del args[i:i + 2]
    if len(args) != 1 or feature not in ("0", "1", "2", "all"):
        print("Usage: python assembler.py Prog.asm [--feature 0|1|2|all]")
        return 1

    src = args[0]
    if not os.path.isfile(src):
        print("Error: file '%s' not found." % src)
        return 1
    if not src.endswith(".asm"):
        print("Error: input must be a .asm file.")
        return 1

    with open(src) as f:
        lines = f.read().splitlines()

    try:
        symbols, labels, cleaned = first_pass(lines, feature in ("2", "all"))
        binary, variables = second_pass(cleaned, symbols)
    except AsmError as e:
        print("Error -", e)          # e.g.  Error - Line 7: invalid instruction
        print("No .hack file was written.")
        return 1

    hack = src[:-4] + ".hack"
    with open(hack, "w") as f:
        f.write("\n".join(binary) + "\n")
    print("Wrote %s (%d instructions)" % (hack, len(binary)))

    if feature in ("0", "all"):
        sym_path = os.path.join(os.path.dirname(os.path.abspath(src)), "symbols.txt")
        write_symbols(sym_path, labels, variables)
        print("Wrote %s" % sym_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
