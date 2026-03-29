import argparse

def encode_numeric(data):
    bits = []
    for i in range(0, len(data), 3):
        chunk = data[i:i+3]
        if len(chunk) == 3: bits.extend(f"{int(chunk):010b}")
        elif len(chunk) == 2: bits.extend(f"{int(chunk):07b}")
        else: bits.extend(f"{int(chunk):04b}")
    return bits

def simple_qr(text, size=21):
    """Generate a simplified QR-like pattern"""
    grid = [[0]*size for _ in range(size)]
    # Finder patterns (top-left, top-right, bottom-left)
    def finder(r, c):
        for i in range(7):
            for j in range(7):
                if i in (0,6) or j in (0,6) or (2<=i<=4 and 2<=j<=4):
                    if 0<=r+i<size and 0<=c+j<size:
                        grid[r+i][c+j] = 1
    finder(0, 0)
    finder(0, size-7)
    finder(size-7, 0)
    # Timing patterns
    for i in range(8, size-8):
        grid[6][i] = 1 if i % 2 == 0 else 0
        grid[i][6] = 1 if i % 2 == 0 else 0
    # Encode data into remaining cells
    data_bits = [ord(c) for c in text]
    bi = 0
    for c in range(size-1, 0, -2):
        if c == 6: c = 5
        for r in range(size):
            for dc in [0, -1]:
                cc = c + dc
                if 0 <= cc < size and grid[r][cc] == 0:
                    if bi < len(data_bits) * 8:
                        byte_idx = bi // 8
                        bit_idx = bi % 8
                        if byte_idx < len(data_bits):
                            grid[r][cc] = (data_bits[byte_idx] >> (7-bit_idx)) & 1
                    bi += 1
    return grid

def display(grid, invert=False):
    for row in grid:
        print("".join(("██" if (v ^ invert) else "  ") for v in row))

def main():
    p = argparse.ArgumentParser(description="QR code generator")
    p.add_argument("text")
    p.add_argument("-s", "--size", type=int, default=21)
    p.add_argument("--invert", action="store_true")
    args = p.parse_args()
    grid = simple_qr(args.text, args.size)
    display(grid, args.invert)
    print(f"Data: {args.text} ({len(args.text)} chars)")

if __name__ == "__main__":
    main()
