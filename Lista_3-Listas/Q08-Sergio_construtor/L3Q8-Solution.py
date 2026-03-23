salas = ["artesanato", "copa", "caldeira", "aquário", "mural"]

#copa
recursos_da_primavera= ["raiz-forte", "narciso", "alho-poro", "dente-de-leao"]
recursos_do_verao= ["uva", "cafe-de-jardim", "ervilha-de-cheiro"]
recursos_do_outono= ["amora", "cogumelo-comum", "avela", "ameixa-selvagem"]
recursos_do_inverno= ["raiz-de-inverno", "fruta-de-cristal", "inhame-de-neve", "flor-de-acafrao"]

#artesanato
plantacoes_da_primavera= ["chirivia", "vagem", "couve-flor", "batata"]
plantacoes_do_verao= ["tomate", "mirtilo", "melao", "pimenta-quente"]
plantacoes_do_outono= ["milho", "beringela", "abobora", "inhame"]
artesao= ["mel", "geleia", "queijo", "tecido"]

#Escolher sala pra terminar

salaok=False
repetido=False
sala=input()
if (sala == "artesanato") or (sala == "copa"):
    conjuntos=list(input().split(", "))
    itens_bau=list(input().split(", "))
    if " " in conjuntos or " " in itens_bau:
        print("Sérgio esqueceu algumas informações, será que ele pode enviar novamente?")
    else:
        conjuntos_sem_repetidos=[]
        [conjuntos_sem_repetidos.append(conjunto) for conjunto in conjuntos if conjunto not in conjuntos_sem_repetidos]
        itens_sem_repetidos=[]
        [itens_sem_repetidos.append(item) for item in itens_bau if item not in itens_sem_repetidos]
        
        if len(conjuntos_sem_repetidos) != len(conjuntos):
            repetido=True
        if len(itens_sem_repetidos) != len(itens_bau):
            repetido=True
        
        for item in itens_sem_repetidos:
            tem_na_lista=False
            for conjunto in conjuntos_sem_repetidos:
                checar=""
                if sala == "copa":
                    if conjunto == "recursos da primavera":
                        checar=recursos_da_primavera
                    elif conjunto == "recursos do verao":
                        checar=recursos_do_verao
                    elif conjunto == "recursos do outono":
                        checar=recursos_do_outono
                    elif conjunto == "recursos do inverno":
                        checar=recursos_do_inverno

                else: #artesanato
                    if conjunto == "plantacoes da primavera":
                        checar=plantacoes_da_primavera
                    elif conjunto == "plantacoes do verao":
                        checar=plantacoes_do_verao
                    elif conjunto == "plantacoes do outono":
                        checar=plantacoes_do_outono
                    elif conjunto == "artesao":
                        checar=artesao
                
                if item in checar:
                    tem_na_lista=True
            if tem_na_lista==True:
                print(f"{item} vai ser entregue ao centro logo!")
            else:
                print(f"{item} pode ser analisado depois")
elif sala in salas:
    print(f"Eu já conclui {sala}, não precisa doar mais itens para essa sala")
else:
    print("Essa sala não está no centro comunitário")

if repetido == True:
    print("Acho que Sérgio se enganou e enviou duas vezes a mesma coisa, mesmo assim vamos continuar a receber…")