import sys
import itertools

def score_plaintext(b: bytes):
    text = b.decode(errors="ignore")

    score = 0

    score += sum(32 <= x <= 126 for x in b)

    score += sum(c.isalnum() for c in text) * 2

    for sym in "=._:/-{}":
        score += text.count(sym) * 3

    keywords = ["C2=", "FLAG", "local", "ctf", "2025", "PDF", "VM"]
    for kw in keywords:
        if kw in text:
            score += 20

    return score


def decode(ct: bytes, key: bytes):
    return bytes(ct[i] ^ key[i % len(key)] for i in range(len(ct)))


def recover_key(ct: bytes, key_len: int, known: bytes):
    partial_key = [None] * key_len

    for i, ch in enumerate(known):
        pos = i
        if pos >= len(ct):
            break
        partial_key[pos % key_len] = ct[pos] ^ ch

    print("[i] Partial key (None = unknown):", partial_key)

    unknown_indices = [i for i, v in enumerate(partial_key) if v is None]
    print("[i] Unknown key positions:", unknown_indices)

    best = []

    for combo in itertools.product(range(256), repeat=len(unknown_indices)):
        key = partial_key[:]
        for idx, val in zip(unknown_indices, combo):
            key[idx] = val

        key_bytes = bytes(key)
        pt = decode(ct, key_bytes)
        s = score_plaintext(pt)

        best.append((s, key_bytes, pt))

    best.sort(key=lambda x: x[0], reverse=True)
    return best[:5]


def main():
    if len(sys.argv) < 2:
        print("Usage: python xorkeychecker.py HEX [key_len] [known]")
        sys.exit(1)

    hex_ct = sys.argv[1]
    key_len = int(sys.argv[2]) if len(sys.argv) >= 3 else 4
    known = sys.argv[3].encode() if len(sys.argv) >= 4 else b"C2="

    ct = bytes.fromhex(hex_ct)

    results = recover_key(ct, key_len, known)

    print("\n=== TOP CANDIDATES ===")
    for score, key, pt in results:
        print("-" * 60)
        print(f"[+] Semantic Score: {score}")
        print(f"[+] Key: {key.hex()} ({' '.join(f'{b:02x}' for b in key)})")
        print("[+] Plaintext Preview:")
        print(pt.decode(errors="replace"))



if __name__ == "__main__":
    main()