nama_file = input("Masukkan nama file: ")

histogram = {}

with open(nama_file) as f:
    for baris in f:
        if baris.startswith("From "):
            kata = baris.split()
            email = kata[1]          
            domain = email.split("@")[1] 
            
            if domain not in histogram:
                histogram[domain] = 1
            else:
                histogram[domain] += 1

print(histogram)

