with open("input.txt") as f:
    barcodes = [f.read().replace("\n", "")]

# Checks if two barcodes are equivalent
def equivalent(barcode1, barcode2):
    for char1, char2 in zip(barcode1, barcode2):
        if char1 != char2 and not (char1 == "?" or char2 == "?"):
            return False
    return True

# Merges two equivalent barcodes to (try to) remove ?s
def merge(barcode1, barcode2):
    output = ""
    for char1, char2 in zip(barcode1, barcode2):
        if char1 != "?":
            output += char1
        else:
            output += char2
    return output

for barcode in barcodes:
    for i in range(len(barcode)):
        pos_instruction = barcode[:i+1]

        extended_barcode = barcode + "?" * (len(barcode) % len(pos_instruction) + 1)

        for comp in range(1, len(extended_barcode) // len(pos_instruction)+1):
            if equivalent(pos_instruction, extended_barcode[comp*len(pos_instruction):(comp+1)*len(pos_instruction)]):
                pos_instruction = merge(pos_instruction, extended_barcode[comp*len(pos_instruction):(comp+1)*len(pos_instruction)])
            else:
                break
            if comp == len(extended_barcode) // len(pos_instruction)-1:
                print("ANS: " + str(i+1))
                exit()
        