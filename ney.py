meme_dict = {
            "CRINGE": "Algo vergonhoso ou constrangedor",
            "STALKEAR": "Investigar a vida de alguém online",
            'VDD':'abreviação da palavra verdade',
            }
word = input("Digite uma palavra moderna que você não entende (escreva todo a palavra em letras maiúsculas): ")
if word in meme_dict.keys():
   print(meme_dict[word])
else:
    print('nao encontramos essa palavra ou entao voce escreveu alguma letra minuscula')
