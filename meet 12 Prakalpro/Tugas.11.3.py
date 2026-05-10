nama_file = input("Masukkan nama file : ")

histogram = {}

with open(nama_file) as f:
    for baris in f:
        if baris.startswith("From "):
            kata = baris.split()
            email = kata[1]  
            
            if email not in histogram:
                histogram[email] = 1
            else:
                histogram[email] += 1

print(histogram)