def stringTransformation(teks, operasi):
    hasil = teks
    for op in operasi:
        if op == 'U':
            hasil = hasil.upper()
        elif op == 'L':
            hasil = hasil.lower()
        elif op == 'R':
            hasil = hasil[::-1]
        elif op == 'D':
            temp = ''
            for huruf in hasil:
                temp += huruf * 2
            hasil = temp
    return hasil

print(stringTransformation("abcd", ["U", "R"]))
print(stringTransformation("abc", ["D", "L"]))
print(stringTransformation("abCd", ["L", "R"]))
