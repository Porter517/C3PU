REG = {
    "R0": 0b00,
    "R1": 0b01,
    "R2": 0b10,
    "R3": 0b11
}

OPCODE = {
    "ADD":  0b0000,
    "ADDI": 0b0001,
    "SUB":  0b0010,
    "SUBI": 0b0011,
    "LDR":  0b0100,
    "STR":  0b0101
}

def to_signed_8bit(x):
    return x & 0xFF if x >= 0 else (256 + x) & 0xFF

def encode_r_type(op, rd, rn, rm):
    opcode_bits = OPCODE[op] << 12
    rm_bits = REG[rm] << 10
    unused = 0 << 4
    rn_bits = REG[rn] << 2
    rd_bits = REG[rd]
    return opcode_bits | rm_bits | unused | rn_bits | rd_bits

def encode_i_type(op, rd, rn, imm):
    opcode_bits = OPCODE[op] << 12
    imm_bits = to_signed_8bit(imm) << 4
    rn_bits = REG[rn] << 2
    rd_bits = REG[rd]
    return opcode_bits | imm_bits | rn_bits | rd_bits

def parse_register(token):
    token = token.strip()
    return token

def assemble_line(line):
    line = line.strip()
    if len(line) == 0 or line.startswith(";"):
        return None

    parts = line.split()

    op = parts[0].upper()

    if op in ["ADD", "SUB", "LDR", "STR"]:
        rd = parse_register(parts[1])
        rn = parse_register(parts[2])
        rm = parse_register(parts[3])
        return encode_r_type(op, rd, rn, rm)

    elif op in ["ADDI", "SUBI"]:
        rd = parse_register(parts[1])
        rn = parse_register(parts[2])
        imm = int(parts[3])
        return encode_i_type(op, rd, rn, imm)

def assemble_file():
    input_file = "program.asm"
    output_file = "program.hex"

    machine = []

    with open(input_file, "r") as f:
        for line in f:
            result = assemble_line(line)
            if result is not None:
                machine.append(result)

    with open(output_file, "w") as f:
        for code in machine:
            f.write(f"{code:04X}\n")

    print("Assembly complete. Created:", output_file)

if __name__ == "__main__":
    assemble_file()
