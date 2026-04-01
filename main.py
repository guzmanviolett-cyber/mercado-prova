from pymongo import MongoClient
cliente = MongoClient('mongodb://localhost:27017/')
db = cliente["mercado"]
colecao_produto = db["produro"]

produtos = [
    {
        "_id":1,
        "nome":"leite",
        "preco":5.99,
        "lucro":2.99,
        "categoria":"lacteos",
        "quantidade":20
    },
    {
        "_id":2,
        "nome":"yogurt",
        "preco":5.99,
        "lucro":2.99,
        "categoria":"lacteos",
        "quantidade":30
    },
    {
        "_id":3,
        "nome":"sabão em po",
        "preco":18.99,
        "lucro":10.99,
        "categoria":"limpeza",
        "quantidade":12
    },
    {
        "_id":4,
        "nome":"limpa vidro",
        "preco":9.99,
        "lucro":5.99,
        "categoria":"limpeza",
        "quantidade":8
    },
    {
        "_id":5,
        "nome":"Doritos",
        "preco":19.99,
        "lucro":8.99,
        "categoria":"salgados",
        "quantidade":8
    },
]
colecao_produto.delete_many({})
colecao_produto.insert_many(produtos)

print("\n")
print("*"*30)
print("1) --Inserir Produto--")
print("2) --Aumentar Lucro--")
print("3) --Apagar Produto--")
print("4)     --Sair--")
print("*"*30)

while True:
    opcao = int(input("Escolha uma opcao: "))

    if opcao == 1:
        nome = input("Qual seria o nome do novo do Produto: ")
        preco = float(input("Qual seria o preço do novo Produto: "))
        lucro = float(input("informe o lucro desejado: "))
        quantidade = int(input("Informe a quantidade de produto: "))
        

        produto = {
            "nome":nome,
            "preco":preco,
            "lucro":lucro,
            "quantidade":quantidade,
            
            }
        colecao_produto.insert_one(produto)
        print("Produto gravado!")
    elif opcao == 2:
        lucro = float(input("qual seria a porcemtagem que voce quer aumentar de lucro: "))
        for produto in colecao_produto.find():
           preco = produto["preco"]
           novo_lucro = preco * (lucro/100)
           novo_preco = preco + novo_lucro
        colecao_produto.update_many(
            {},
            {"$set": {"preco":novo_preco,"lucro":novo_lucro}}
        )

    elif opcao == 3:
        print(f"| {str("_id".center(20))} | {"Nome".center(20)} | {str("Preço".center(20))} | {str("Lucro".center(20))} | {str("Quantidade".center(20))}  |")
        print("-"*68)
        for doc in colecao_produto.find():
            print(f"| {str(doc["_id"]).center(20)} | {doc["nome"].center(20)} | {str(doc["preco"]).center(20)} | {str(doc["lucro"]).center(20)} | {str(doc["quantidade"]).center(20)} |")
        id = int(input("digite o ID do produto que quiser apagar: "))
        colecao_produto.delete_one(
             {"_id":id}
        )
        print("Produto Apagado!")
    elif opcao == 4:
        break
    else:
        print("Erro! tenta novamente!!")


        
