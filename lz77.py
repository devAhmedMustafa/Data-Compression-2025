data = "ABAABABAABBBBBBBBBBBBA"
window_size = 11

def lz77_compress(data):
    compressed = []
    i = 0

    while i < len(data):
        match_length = 0
        match_offset = 0
        cp = max(0, i - window_size)

        for j in range(cp, i):
            length = 0
            while (i + length < len(data) and data[j + (length % (i - j))] == data[i + length]):
                length += 1

            if length > match_length:
                match_length = length
                match_offset = i - j

        compressed.append((match_offset, match_length, data[i + match_length] if i + match_length < len(data) else None))
        i += match_length + 1 if match_length > 0 else 1

    return compressed

def decompress_lz77(compressed):
    decompressed = []
    for offset, length, char in compressed:
        start = len(decompressed) - offset
        for i in range(length):
            decompressed.append(decompressed[start + i])
        if char is not None:
            decompressed.append(char)
    return ''.join(decompressed)

compressed_data = lz77_compress(data)
print(compressed_data)
decompressed_data = decompress_lz77(compressed_data)
print(decompressed_data)