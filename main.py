bateria = int(input("Bateria (%): "))
print("Nível lido:", bateria)
if bateria > 50:
    print("Bateria ótima")
elif bateria > 20:
    print("Bateria ok, voo curto")
else:
    print("Bateria baixa: não descolar!")