tinggi_daun = 12
tinggi_batang = 4

for i in range(tinggi_daun):
    spasi = " " * (tinggi_daun - i)
    daun = "*" * (2 * i + 1)
    print(spasi + daun)
    
for j in range(tinggi_batang):
    spasi = " " * (tinggi_daun - 1)
    batang = "|" * 2
    print(spasi + batang)