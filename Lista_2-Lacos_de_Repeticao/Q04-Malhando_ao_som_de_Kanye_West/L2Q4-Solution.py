quantidade_exercicios=int(input())
bol=True
while bol:
    tipo_treino=input()
    if tipo_treino=="Fim do Treino":
        bol=False
    else:
        print(tipo_treino)
        ordem=0
        musicaboa=0
        for x in range(quantidade_exercicios):
            nome_musica=input()
            ordem+=1
            print(f"{ordem}° música {nome_musica} tocando agora")
            nota_musica=int(input())
            if nota_musica >=7:
              musicaboa+=1
              print("O padre Marcelo está inspirado, conseguiu finalizar suas séries!")
            else:
              print("O padre Marcelo está desanimado, não conseguiu finalizar suas séries")
        if musicaboa >= (quantidade_exercicios/2):
          print("ME DEI BEM COM ESSA PLAYLIST, APROVADO")
        else:
          print("NÃO FOI EFETIVO, VOU VOLTAR PARA MINHA PLAYLIST GOSPEL")