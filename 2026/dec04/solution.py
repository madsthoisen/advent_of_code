with open("input") as f:
    barcodes = f.read().splitlines()

def solve(barcode):
    for i in range(1, len(barcode) + 1):
        if all(len(set(barcode[j::i]) - set('?')) <= 1 for j in range(i)):
            return i

# part I
print(sum(solve(barcode) for barcode in barcodes))

# part II
barcode = ''.join(barcodes)
print(solve(barcode))



