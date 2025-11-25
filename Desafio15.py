frutas = ["maçã", "banana", "laranja", "uva", "maçã"]

qtd=0

for i in range(len(frutas)):
    if frutas[i] == 'maçã':
        qtd+=1
    
print(f'A palavra maçã aparece {qtd} vezes')