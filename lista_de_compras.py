compras = [
    {"nome": "Arroz", "quantidade": 2, "preco": 20.00},
    {"nome": "Feijão", "quantidade": 1, "preco": 8.00},
    {"nome": "Leite", "quantidade": 3, "preco": 5.00},
    {"nome": "Pão", "quantidade": 10, "preco": 0.50},
    {"nome": "Café", "quantidade": 1, "preco": 12.00}
]

for item in compras:
    print(f"Produto: {item['nome']} | Quantidade: {item['quantidade']} | Preço: R$ {item['preco']}")

print("\nResumo da Compra:")

total = 0
produto_mais_caro = compras[0]
produto_maior_qtd = compras[0]

for item in compras:
    total += item["quantidade"] * item["preco"]

    if item["preco"] > produto_mais_caro["preco"]:
        produto_mais_caro = item

    if item["quantidade"] > produto_maior_qtd["quantidade"]:
        produto_maior_qtd = item

print(f"Total de itens diferentes: {len(compras)}")
print(f"Total gasto: R$ {total}")
print(f"Produto mais caro: {produto_mais_caro['nome']} (R$ {produto_mais_caro['preco']})")
print(f"Produto com maior quantidade: {produto_maior_qtd['nome']} ({produto_maior_qtd['quantidade']} unidades)")
