meme_dict = {
            "CRINGE": "Algo vergonhoso ou constrangedor",
            "STALKEAR": "Investigar a vida de alguém online",
            'Aura': 'Algo inexplicavel',
            'Vdd': 'abreviação da palavra "verdade"',
            'BISCOITAR':' postar algo apenas para chamar a atenção',
            'HATER' : 'pessoa que está constantemente criticando os outros',
            'VLW' : 'abreviação da palavra "valeu"'
            }


word = input("Digite uma palavra moderna que você não entende (escreva todo a palavra em letras maiúsculas): ")


if word in meme_dict.keys():
    # O que devemos fazer se a palavra for encontrada?
    print(meme_dict[word])
else:
    # O que devemos fazer se a palavra não for encontrada?
    print('Isso nao foi encontrado')
    new_word = input('Coloque aq sua palavra para acresentarmos a lista')
    significado = input('E oq ela significa???')
