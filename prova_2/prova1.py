#Construa uma função que possa ser utilizada com 
#a função MAP do Python. Utilize esta função através da função MAP


precos_relogios = [200.00, 450.50, 1200.00, 89.90]


def aplicar_desconto(preco):
    """
    Recebe um preço e retorna o valor com 15% de desconto.
    """
    novo_preco = preco * 0.85 
    return round(novo_preco, 2)

objeto_map = map(aplicar_desconto, precos_relogios)

lista_com_desconto = list(objeto_map)

print(f"Preços Originais: {precos_relogios}")
print(f"Preços com Desconto: {lista_com_desconto}")