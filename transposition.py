def prepare_key(key):
    seen = set()
    result = []
    for ch in key.upper():
        if ch.isalpha() and ch not in seen:
            seen.add(ch)
            result.append(ch)
    return ''.join(result)


KEY1 = prepare_key("cryptographic")
KEY2 = prepare_key("networksecurity")

def get_column_order(key):
    col_order = [0] * len(key)
    for rank, (orig_pos, _) in enumerate(sorted(enumerate(key), key=lambda x: (x[1], x[0]))):
        col_order[rank] = orig_pos
    return col_order

def prepare_plaintext(text):
    return ''.join(ch.upper() for ch in text if ch.isalpha())

def single_encrypt(text, key):
    n = len(key)
    remainder = len(text) % n
    if remainder:
        text += 'X' * (n - remainder)
    rows = len(text) // n
    grid = [list(text[r*n:(r+1)*n]) for r in range(rows)]
    result = []
    for col in get_column_order(key):
        for row in grid:
            result.append(row[col])
    return ''.join(result)

def single_decrypt(ciphertext, key):
    n = len(key)
    rows = len(ciphertext) // n
    columns = {}
    idx = 0
    for col in get_column_order(key):
        columns[col] = list(ciphertext[idx:idx+rows])
        idx += rows
    return ''.join(columns[c][r] for r in range(rows) for c in range(n))

def encrypt(plaintext):
    clean = prepare_plaintext(plaintext)
    intermediate = single_encrypt(clean, KEY1)
    ciphertext = single_encrypt(intermediate, KEY2)
    return ' '.join(ciphertext[i:i+5] for i in range(0, len(ciphertext), 5))


def decrypt(ciphertext):
    ct = ciphertext.replace(' ', '')
    intermediate = single_decrypt(ct, KEY2)
    return single_decrypt(intermediate, KEY1).rstrip('X')


if __name__ == "__main__":
    message = "Be at the third pillar from the left outside the lyceum theatre tonight at seven. If you are distrustful bring two friends."
    ct = encrypt(message)
    print("Ciphertext:", ct)
    print("Decrypted: ", decrypt(ct))