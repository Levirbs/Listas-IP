nome_ouvinte=input()
quantidade_musicas=int(input())
num=0
musicamais="cleide"
qmais=0
musicamenos="cleide"
qmenos=0
if quantidade_musicas == 0:
    print(f"{nome_ouvinte} é team Taylor e não ouviu Kanye West")

elif quantidade_musicas == 1:
    musica=input()
    quantidade_streams=int(input())
    print(f"A única música que {nome_ouvinte} ouviu foi {musica} com {quantidade_streams} streams")

else:
    for x in range(quantidade_musicas):
        musica=input()
        quantidade_streams=int(input())
        if quantidade_streams > qmais:
            qmais=quantidade_streams
            musicamais=musica
        if quantidade_streams < qmenos or qmenos==0:
            qmenos=quantidade_streams
            musicamenos=musica

    print(f"A música que {nome_ouvinte} mais ouviu foi {musicamais} com {qmais} streams")

    if qmais != qmenos:
        print(f"A música que {nome_ouvinte} menos ouviu foi {musicamenos} com {qmenos} streams")

