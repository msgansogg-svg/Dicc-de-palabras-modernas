meme_dict = {
    "Cringe": "Algo vergonzoso, incómodo o ridículo",
    "F": "Mostrar respeto o pena",
    "GG": "Good Game, usado al terminar una partida",
    "NPC": "Persona que actúa sin pensar, como un personaje no jugable",
    "Tryhard": "Alguien que se esfuerza demasiado en juegos o deportes",
    "AFK": "Away From Keyboard, estar ausente",
    "Noob": "Principiante, alguien con poca experiencia",
    "Spam": "Repetir algo muchas veces, molestar con mensajes",
    "Shippear": "Imaginar a dos personas como pareja"
}

print("Bienvenido a las palabras modernas. Escribe una palabra que no entiendas ejemplo: (GG, AFK, SPAM)")
print("Tendrás 5 intentos")

for i in range(5):
    word = input("Escribe una palabra que no entiendas ejemplo: (Cringe, GG, AFK) ")

    if word in meme_dict.keys():
        print(word, "→", meme_dict[word])
    else:
        print("Palabra no registrada")
