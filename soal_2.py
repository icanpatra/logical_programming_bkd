def maxMatch(kalimat, kamus):
    hasil = []
    i = 0

    while i < len(kalimat):
        ketemu = False

        for j in range(len(kalimat), i, -1):
            kata = kalimat[i:j]
            if kata in kamus:
                hasil.append(kata)
                i = j
                ketemu = True
                break

        if not ketemu:
            hasil.append(kalimat[i])
            i += 1

    return hasil


kamus = [
    "aku", "kamu", "dia", "kami", "kita", "mereka", "anak", "orang", "guru", "murid", "ibu", "ayah", "makan", "minum", "tidur"]

print(maxMatch("akuayahibuguru", kamus))
