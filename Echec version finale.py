from turtle import *
import copy
import ctypes

def echiquier(x,m,echec,coup):
    """Fonction permettant d'afficher l'échiquier grace à la bibliothèque turtle;
    elle prend en paramètre : x = valeur entière correspondant a la taille en pixel d'une case de l'échiquier
    m = matrice de jeu
    echec = 'Rb' ou 'Rn' s'il y a echec
    coup = nombre de coup joué dans la partie"""
    clear()
    hideturtle()#permet de cacher la tortue
    tracer(8)#permet d'accéler le dessin
    speed(9)#définit la vitesse du dessin
    penup()#permet de pas voir le mouvement du crayon
    setx((-5)*x)#permet de téleporter le crayon
    sety((4)*x)#permet de téleporter le crayon
    pendown()#permet de repositionner le crayon sans trace
    couleur = ["#EEEED2","#769656"]#définit la couleur de l'échiquier
    u = 0#variable pour le remplissage des cases
    if coup % 2 == 0:
        alpha = ["a","b","c","d","e","f","g","h"]#début affichage extérieur à l'échiquier
    else:
        alpha = ["h","g","f","e","d","c","b","a"]#affichage extérieur à l'échiquier
    for i in range(9):
        if i == 8 :
            penup()
            right(90)
            forward(x//4)
            left(90)
            forward(x//2)
            forward(x)
            for w in range(8):
                write(alpha[w],False,'left','sans-serif')
                forward(x)
            pendown()#permet de repositionner le crayon sans trace
        else:
            for j in range(9):
                if j == 0:
                    penup()
                    forward(x//1.25)
                    right(90)
                    forward(x//2)
                    if coup % 2 == 0:
                        write(str(8-i),False,'left','sans-serif')
                    else:
                        write(str(i+1),False,'left','sans-serif')
                    left(180)
                    forward(x//2)
                    left(90)
                    forward(x//1.25)
                    right(180)
                    forward(x)
                    pendown()#permet de repositionner le crayon sans trace
                else:# fin affichage extérieur à l'échiquier
                    fillcolor(couleur[u%2])
                    begin_fill()  
                    for i in range(4):
                        forward(x)
                        right(90)
                    end_fill() 
                    forward(x)
                    u=u+1
            penup()
            backward(x*9)
            right(90)
            forward(x)
            left(90)# fin dessin de l'échiquier sans pièce
            u+=1
            pendown()#permet de repositionner le crayon sans trace
    penup()
    setx((-4)*x)
    sety((4)*x)
    for a in range(8):
        for b in range(1,9):
            if m[a][b] == 'Tb' or m[a][b] == 'Tn':
                pencolor('#000000')#définit la couleur du crayon
                xa=xcor()#enregistre la position du crayon
                ya=ycor()#enregistre la position du crayon
                forward(int(x/1/7))#positionnement du crayon pour dessiner la pièce
                forward(int(x/1/7))#positionnement du crayon pour dessiner la pièce
                forward(int(x/1/7))#positionnement du crayon pour dessiner la pièce
                forward(int(x/1/28))#positionnement du crayon pour dessiner la pièce
                right(90)#positionnement du crayon pour dessiner la pièce
                forward(int(x/1/14))#positionnement du crayon pour dessiner la pièce
                forward(int(x/1/28))#positionnement du crayon pour dessiner la pièce
                left(90)#positionnement du crayon pour dessiner la pièce
                pendown()#permet de repositionner le crayon sans trace
                fillcolor('#565353')#permet de définir la couleur de remplissage
                if m[a][b] == 'Tb':
                    fillcolor('#F8F8F8')#permet de définir la couleur de remplissage
                xt=xcor()#enregistre la position du crayon
                yt=ycor()#enregistre la position du crayon
                begin_fill()#permet le remplissage de la pièce
                forward(int(x/7))#début du dessin de la tour
                right(90)
                forward(int(x/14))
                left(90)
                forward(int(x/14))
                left(90)
                forward(int(x/14))
                right(90)
                forward(int(x/7))
                right(90) #1
                forward(int(x/14))
                right(30)#dégradé
                forward(int(x/14))
                left(15)#dégradé
                forward(int(x/14))
                left(10)#dégradé
                forward(int(x/7))
                left(5)#dégradé
                forward(int(x/7))
                left(5)
                forward(int(x/7))
                left(10)#dégradé 
                forward(int(x/7))
                left(5)#dégradé 
                forward(int(x/14))
                left(5)#dégradé 
                forward(int(x/28))
                right(25)#dégradé 
                forward(int(x/28))
                right(90)
                for i in range(2):
                    forward(int(x/7))
                forward(int(x/14))
                end_fill()#permet le remplissage de la pièce
                penup()#permet de pas voir le mouvement du crayon
                setx(xt)#permet de téleporter le crayon
                sety(yt)#permet de téleporter le crayon
                pendown()#permet de repositionner le crayon sans trace
                begin_fill()#permet le remplissage de la pièce
                left(90)
                forward(int(x/14))
                right(90)
                forward(int(x/14))
                right(90)
                forward(int(x/14))
                left(90)
                forward(int(x/7))
                left(90) #1
                forward(int(x/14))
                left(30)#dégradé c
                forward(int(x/14))
                right(15)#dégradé
                forward(int(x/14))
                right(10)#dégradé
                forward(int(x/7))
                right(5)#dégradé
                forward(int(x/7))
                right(5)
                forward(int(x/7))
                right(10)#dégradé 
                forward(int(x/7))
                right(5)#dégradé 
                forward(int(x/14))
                right(5)#dégradé 
                forward(int(x/28))
                left(25)#dégradé c
                forward(int(x/28))
                left(90)
                for i in range(2):
                    forward(int(x/7))#fin du dessin de la tour
                end_fill()#permet le remplissage de la pièce
                penup()#permet de pas voir le mouvement du crayon
                setx(xa)#permet de téleporter le crayon
                sety(ya)#permet de téleporter le crayon
                pencolor('#000000')#définit la couleur du crayon
            if m[a][b] == 'Cb' or m[a][b] == 'Cn':
                pencolor('#000000')#définit la couleur du crayon
                xa=xcor()#enregistre la position du crayon
                ya=ycor()#enregistre la position du crayon
                for i in range(3):#positionnement du crayon pour dessiner la pièce
                    forward(int(x/7))#positionnement du crayon pour dessiner la pièce
                forward(int(x/14))#positionnement du crayon pour dessiner la pièce
                right(90)#positionnement du crayon pour dessiner la pièce
                forward(int(x/7))#positionnement du crayon pour dessiner la pièce
                left(45)#positionnement du crayon pour dessiner la pièce
                pendown()#permet de repositionner le crayon sans trace
                fillcolor('#565353')#permet de définir la couleur de remplissage
                if m[a][b] == 'Cb':
                    fillcolor('#F8F8F8')#permet de définir la couleur de remplissage
                begin_fill()#permet le remplissage de la pièce
                forward(int(x/14))#début du dessin du cavalier
                left(45)
                forward(int(x/14))
                right(15)
                forward(int(x/14))
                right(2)
                forward(int(x/28))
                right(2)
                forward(int(x/14))
                right(41)
                forward(int(x/7))
                forward(int(x/14))
                right(30)
                forward(int(x/14))#
                right(10)
                forward(int(x/14))
                right(15)
                forward(int(x/14))
                left(5)
                forward(int(x/28))
                left(20)
                forward(int(x/28))
                left(10)
                forward(int(x/14))
                left(20)
                forward(int(x/7))
                forward(int(x/28))
                right(30)
                forward(int(x/14))
                forward(int(x/28))
                right(90)
                for i in range(4):
                    forward(int(x/7))
                right(90)
                forward(int(x/14))
                forward(int(x/28))
                right(20)
                forward(int(x/14))
                right(15)
                forward(int(x/28))
                left(10)
                forward(int(x/7))
                left(25)
                forward(int(x/28))
                left(20)
                forward(int(x/28))
                left(30)
                forward(int(x/14))
                left(50)
                forward(int(x/14))
                left(30)
                forward(int(x/14))
                left(15)
                forward(int(x/14))
                for i in range(2):
                    for j in range(4):
                        right(22)
                        forward(int(x/28))
                    right(20)
                    forward(int(x/14))
                    forward(int(x/56))
                left(50)
                forward(int(x/14))
                left(10)
                forward(int(x/28))
                for i in range(6):
                    right(4)
                    forward(int(x/28))
                right(6)
                forward(int(x/14))
                right(2)
                forward(int(x/28))
                right(50)
                forward(int(x/14))
                left(45)
                forward(int(x/14))
                forward(int(x/28))
                forward(int(x/56))
                right(42)
                forward(int(x/56))#fin du dessin du cavalier
                end_fill()#permet le remplissage de la pièce
                penup()#permet de pas voir le mouvement du crayon
                setx(xa)#permet de téleporter le crayon
                sety(ya)#permet de téleporter le crayon
                pencolor('#000000')#définit la couleur du crayon
            if m[a][b] == 'Fb' or m[a][b] == 'Fn':
                xa=xcor()#enregistre la position du crayon
                ya=ycor()#enregistre la position du crayon
                pencolor('#000000')#définit la couleur du crayon
                for i in range(3):#positionnement du crayon pour dessiner la pièce
                    forward(int(x/7))#positionnement du crayon pour dessiner la pièce
                forward(int(x/28))#positionnement du crayon pour dessiner la pièce
                right(90)#positionnement du crayon pour dessiner la pièce
                forward(int(x/7))#positionnement du crayon pour dessiner la pièce
                forward(int(x/28))#positionnement du crayon pour dessiner la pièce
                left(90)#positionnement du crayon pour dessiner la pièce
                pendown()#permet de repositionner le crayon sans trace
                fillcolor('#565353')#permet de définir la couleur de remplissage
                if m[a][b] == 'Fb':
                    fillcolor('#F8F8F8')#permet de définir la couleur de remplissage
                begin_fill()#permet le remplissage de la pièce
                left(90)#début du dessin du fou
                left(25)
                forward(int(x/28))#dégradé1 début
                right(5)#20
                forward(int(x/56))
                right(10)#10
                forward(int(x/28))
                right(15)#-5
                forward(int(x/56)) 
                right(20)#-25
                forward(int(x/28))#dégradé1 fin
                right(40)#-65
                forward(int(x/28))
                right(5)#-70
                forward(int(x/56))
                right(5)#-75
                forward(int(x/28))
                right(15)#0
                forward(int(x/14))
                right(5)#5
                forward(int(x/56))
                right(5)#10
                forward(int(x/28))
                right(65)#75
                forward(int(x/28))
                right(15)#fin dégradé 1 et 2 #0
                right(5)
                forward(int(x/28))
                right(10)
                forward(int(x/56))
                right(15)
                forward(int(x/28))
                right(20)
                forward(int(x/56))#fin dégradé 3 #50
                left(20)
                forward(int(x/14))
                left(10)
                forward(int(x/14))
                for i in range(5):
                    left(5)
                    forward(int(x/14))
                left(5)
                forward(int(x/28))
                left(10)#10
                forward(int(x/56))
                left(30)
                forward(int(x/56))
                left(10)
                forward(int(x/28))
                left(15)
                forward(int(x/28))
                left(10)
                forward(int(x/28))
                left(30)#15
                forward(int(x/56))
                left(65)#80
                forward(int(x/28))
                for i in range(3):
                    right(5)
                    forward(int(x/14))
                forward(int(x/14))
                right(15)
                forward(int(x/56))
                for i in range(3):
                    right(20)
                    forward(int(x/28))
                right(45)
                forward(int(x/56))
                for i in range(2):
                    right(15)
                    forward(int(x/14))
                for i in range(6):
                    right(5)
                    forward(int(x/14))#15 #6
                left(80)
                forward(int(x/14))
                forward(int(x/28))
                right(65)
                forward(int(x/14))
                right(90)
                for i in range(4):
                    forward(int(x/7))
                forward(int(x/14))
                right(90)
                forward(int(x/14))
                right(65)
                forward(int(x/14))
                forward(int(x/28))
                left(70)
                for i in range(8):
                    forward(int(x/14))
                    forward(int(x/28))
                    right(5)
                right(55)#fin du dessin du fou
                end_fill()#permet le remplissage de la pièce
                penup()#permet de pas voir le mouvement du crayon
                setx(xa)#permet de téleporter le crayon
                sety(ya)#permet de téleporter le crayon
                pencolor('#000000')#définit la couleur du crayon
            if m[a][b] == 'Db' or m[a][b] == 'Dn':
                pencolor('#000000')#définit la couleur du crayon
                xa=xcor()#enregistre la position du crayon
                ya=ycor()#enregistre la position du crayon
                for i in range(3):#positionnement du crayon pour dessiner la pièce
                    forward(int(x/7))#positionnement du crayon pour dessiner la pièce
                forward(int(x/14))#positionnement du crayon pour dessiner la pièce
                forward(int(x/28))#positionnement du crayon pour dessiner la pièce
                right(90)#positionnement du crayon pour dessiner la pièce
                for i in range(3):#positionnement du crayon pour dessiner la pièce
                    forward(int(x/7))#positionnement du crayon pour dessiner la pièce
                forward(int(x/14))#positionnement du crayon pour dessiner la pièce
                forward(int(x/28))#positionnement du crayon pour dessiner la pièce
                xd=xcor()#enregistre la position du crayon
                yd=ycor()#enregistre la position du crayon
                pendown()#permet de repositionner le crayon sans trace
                fillcolor('#565353')#permet de définir la couleur de remplissage
                if m[a][b] == 'Db':
                    fillcolor('#F8F8F8')#permet de définir la couleur de remplissage
                begin_fill()#permet le remplissage de la pièce
                left(160)#70
                for i in range(2):#début du dessin de la dame
                    forward(int(x/7))
                forward(int(x/14))    
                left(25)#5
                circle(-x/28,260)
                left(70)
                forward(int(x/7))
                forward(int(x/7))
                left(145)#70
                for i in range(2):
                    forward(int(x/7))
                forward(int(x/28))    
                left(25)#5
                circle(-x/28,260)#15
                left(70)#85
                forward(int(x/7))
                forward(int(x/7))
                left(145)#50
                forward(int(x/7))
                forward(int(x/14))    
                left(25)#75
                circle(-x/28,260)
                left(80)#155
                for i in range(2):
                    forward(int(x/7))
                    forward(int(x/14))
                    left(10)#175
                left(20)#15
                forward(int(x/14))
                right(95)
                for i in range(2):
                    forward(int(x/7))
                end_fill()#permet le remplissage de la pièce
                penup()#permet de pas voir le mouvement du crayon
                setx(xd)#permet de téleporter le crayon
                sety(yd)#permet de téleporter le crayon
                pendown()#permet de repositionner le crayon sans trace
                fillcolor('#565353')#permet de définir la couleur de remplissage
                if m[a][b] == 'Db':
                    fillcolor('#F8F8F8')#permet de définir la couleur de remplissage
                begin_fill()#permet le remplissage de la pièce
                right(70)#70
                for i in range(2):
                    forward(int(x/7))
                forward(int(x/14))    
                right(25)#5
                circle(x/28,260)
                right(70)
                forward(int(x/7))
                forward(int(x/7))
                right(145)#70
                for i in range(2):
                    forward(int(x/7))
                forward(int(x/28))    
                right(25)#5
                circle(x/28,260)#15
                right(70)#85
                forward(int(x/7))
                forward(int(x/7))
                right(145)#50
                forward(int(x/7))
                forward(int(x/14))    
                right(25)#75
                circle(x/28,260)
                right(80)#155
                for i in range(2):
                    forward(int(x/7))
                    forward(int(x/14))
                    right(10)#175
                right(20)#15
                forward(int(x/14))
                left(95)
                for i in range(2):
                    forward(int(x/7))#fin du dessin de la dame
                end_fill()#permet le remplissage de la pièce
                penup()#permet de pas voir le mouvement du crayon
                setx(xa)#permet de téleporter le crayon
                sety(ya)#permet de téleporter le crayon
                pencolor('#000000')#définit la couleur du crayon
            if m[a][b] == 'Rb' or m[a][b] == 'Rn':
                pencolor('#000000')
                if echec == m[a][b]:
                    pencolor("red")
                    pensize(3)
                xa=xcor()#permet de téleporter le crayon
                ya=ycor()#permet de téleporter le crayon
                for i in range(3):
                    forward(int(x/7))
                forward(int(x/14))
                right(90)
                forward(int(x/10)) ##########
                left(90)
                xr=xcor()#permet de téleporter le crayon
                yr=ycor()#permet de téleporter le crayon
                pendown()#permet de repositionner le crayon sans trace
                fillcolor('#565353')
                if m[a][b] == 'Rb':
                    fillcolor('#F8F8F8')
                begin_fill()
                for i in range(2):
                    for i in range(2):
                        forward(int(x/14))
                        right(90)
                    left(180)
                right(180)
                forward(int(x/14))
                left(90)
                forward(int(x/14))
                left(60)
                forward(int(x/28))
                for i in range(14):
                    right(5)
                    forward(int(x/28))#10
                left(10)
                forward(int(x/14))
                for i in range(8):
                    left(5)
                    forward(int(x/28))#40
                right(130)
                forward(int(x/14))
                forward(int(x/7))#
                forward(int(x/7))#
                penup()
                end_fill()
                setx(xr)#permet de téleporter le crayon
                sety(yr)#permet de téleporter le crayon
                pensize()#change l'épaisseur du crayon
                pendown()#permet de repositionner le crayon sans trace
                fillcolor('#565353')
                if m[a][b] == 'Rb':
                    fillcolor('#F8F8F8')
                begin_fill()
                left(180)
                forward(int(x/14))
                left(180)
                for i in range(2):
                    for i in range(2):
                        forward(int(x/14))
                        left(90)
                    left(180)
                right(180)
                forward(int(x/14))
                right(90)
                forward(int(x/14))
                right(60)
                forward(int(x/28))
                for i in range(14):
                    left(5)
                    forward(int(x/28))#10
                right(10)
                forward(int(x/14))
                for i in range(8):
                    right(5)
                    forward(int(x/28))#40
                left(130)
                forward(int(x/14))
                forward(int(x/7))
                forward(int(x/7))#fin du dessin du roi
                pensize(1) # Reinitialisation de l'épaisseur du crayon
                end_fill()#permet le remplissage de la pièce
                penup()#permet de pas voir le mouvement du crayon
                setx(xa)#permet de téleporter le crayon
                sety(ya)#permet de téleporter le crayon
                pencolor('#000000')#définit la couleur du crayon
            if m[a][b] == 'Pb' or m[a][b] == 'Pn':
                pencolor('#000000')#définit la couleur du crayon
                xa=xcor()#enregistre la position du crayon
                ya=ycor()#enregistre la position du crayon
                for i in range(3):#positionnement du crayon pour dessiner la pièce
                    forward(int(x/7))#positionnement du crayon pour dessiner la pièce
                forward(int(x/14))#positionnement du crayon pour dessiner la pièce
                forward(int(x/28))#positionnement du crayon pour dessiner la pièce 
                right(90)#positionnement du crayon pour dessiner la pièce
                forward(int(x/7))#positionnement du crayon pour dessiner la pièce
                forward(int(x/7))#positionnement du crayon pour dessiner la pièce
                forward(int(x/7))#positionnement du crayon pour dessiner la pièce
                forward(int(x/28))#positionnement du crayon pour dessiner la pièce
                left(90)#positionnement du crayon pour dessiner la pièce
                pendown()#permet de repositionner le crayon sans trace
                fillcolor('#565353')#permet de définir la couleur de remplissage
                if m[a][b] == 'Pb':
                    fillcolor('#F8F8F8')#permet de définir la couleur de remplissage
                begin_fill()#permet le remplissage de la pièce
                circle(x/5)
                end_fill()#permet le remplissage de la pièce
                xb=xcor()#enregistre la position du crayon
                yb=ycor()#enregistre la position du crayon
                fillcolor('#565353')#permet de définir la couleur de remplissage
                if m[a][b] == 'Pb':
                    fillcolor('#F8F8F8')#permet de définir la couleur de remplissage
                begin_fill()#permet le remplissage de la pièce
                forward(int(x/7))#début du dessin du pion
                right(15)
                forward(int(x/14))
                right(35)
                forward(int(x/7))
                right(35)#85
                forward(int(x/14))
                right(95)#180
                forward(int(x/7))
                forward(int(x/28))
                left(100)
                forward(int(x/14))
                left(5)
                forward(int(x/14))
                left(20)
                forward(int(x/7))
                left(5)
                forward(int(x/14))
                right(20)
                forward(int(x/14)) 
                right(110)
                for i in range(2):
                    forward(int(x/7))
                forward(int(x/28))
                penup()#permet de pas voir le mouvement du crayon
                setx(xb)#permet de téleporter le crayon
                sety(yb)#permet de téleporter le crayon
                end_fill()#permet le remplissage de la pièce
                pendown()#permet de repositionner le crayon sans trace
                fillcolor('#565353')#permet de définir la couleur de remplissage
                if m[a][b] == 'Pb':
                    fillcolor('#F8F8F8')#permet de définir la couleur de remplissage
                begin_fill()#permet le remplissage de la pièce
                forward(int(x/7))
                left(15)
                forward(int(x/14))
                left(35)
                forward(int(x/7))
                left(35)#85
                forward(int(x/14))
                left(95)#180
                forward(int(x/7))
                forward(int(x/28))
                right(100)
                forward(int(x/14))
                right(5)
                forward(int(x/14))
                right(20)
                forward(int(x/7))
                right(5)
                forward(int(x/14))
                left(20)
                forward(int(x/14))
                right(70)
                right(180)
                for i in range(2):
                    forward(int(x/7))
                forward(int(x/28))#fin du dessin du pion
                end_fill()#permet le remplissage de la pièce
                penup()#permet de pas voir le mouvement du crayon
                setx(xa)#permet de téleporter le crayon
                sety(ya)#permet de téleporter le crayon
                pencolor('#000000')#définit la couleur du crayon
            forward(x)
        backward(x*8)
        right(90)
        forward(x)
        left(90)
        update()
        
def plateau_blanc():
    """ Fonction permettant d'initialiser une matrice 9x9 avec la présence des pièces aux emplacements de départ, vu du côté du joueur blanc;
    elle retourne la matrice"""
    m=[]
    for i in range(9): # création de la matrice vide
        m.append(['  ']*9)
    for i in range(1,9): # création coordonnées
        m[8][i]=' '+chr(96+i)
    m[8][0]='/'
    for i in range(8): # création coordonnées
        m[i][0]=str(8-i)
    p_n=['Tn','Cn','Fn','Dn','Rn','Fn','Cn','Tn']
    p_b=['Tb','Cb','Fb','Db','Rb','Fb','Cb','Tb']
    for i in range(1,9): # Application des pièces à leurs positions initiales 
        m[1][i] = 'Pn'
        m[6][i] = 'Pb'
        m[0][i] = p_n[i-1]
        m[7][i] = p_b[i-1]
    return m

def plateau_noir():
    """ Fonction permettant d'initialiser une matrice 9x9 avec la présence des pièces aux emplacements de départ, vu du côté du joueur noir;
    elle retourne la matrice"""
    m=[]
    for i in range(9): # création de la matrice vide
        m.append(['  ']*9)
    for i in range(1,9): # création coordonnées
        m[0][i]=' '+chr(96+(9-i))
    m[0][0]='/'
    for i in range(8): # création coordonnées
        m[i+1][0]=str(i+1)
    p_n=['Tn','Cn','Fn','Rn','Dn','Fn','Cn','Tn']
    p_b=['Tb','Cb','Fb','Rb','Db','Fb','Cb','Tb']
    for i in range(1,9): # Application des pièces à leurs positions initiales
        m[7][i] = 'Pn'
        m[2][i] = 'Pb'
        m[8][i] = p_n[i-1]
        m[1][i] = p_b[i-1]
    return m


def promotion(coord,piece):
    """ Fonction permettant de vérifier la promotion d'un pion arrivant sur la dernière ligne du camp adverse;
    elle prend en paramètre dest qui cooreespond à la destination voulu de la piece,
    et prend en paramètre piece qui correspond à la piece joué;
    retourne soit la piece de promotion si la promotion est possible ou la piece entrée en paramètre si
    la promotion n'est pas possible"""
    promot = "" # stocker la promotion 
    if coord[1]==7 and piece == "Pn": # Les noirs sont ils éligible à la promotion 
        promot = textinput("Promotion","Quelle promotion (Dn,Tn,Fn,Cn) :") # Choix de la promotion pas le joueur
        while promot != "Dn" and promot != "Tn" and promot != "Fn" and promot != "Cn":
            promot = textinput("Promotion","Quelle promotion (Dn,Tn,Fn,Cn) :")
        return promot
    elif coord[1]==0 and piece == "Pb": #Les blancs sont ils éligible à la promotion 
        promot = textinput("Promotion","Quelle promotion (Db,Tb,Fb,Cb) :") # Choix de la promotion pas le joueur
        while promot != "Db" and promot != "Tb" and promot != "Fb" and promot != "Cb":
            promot = textinput("Promotion","Quelle promotion (Dn,Tn,Fn,Cn) :")
        return promot
    else:
        return piece # pas de promotion
    
    
def simul(coord_d,coord_a,piece,coord_roi,verif_echec,m):
    """ Fonction permettant de creer une matrice m2 pour faire une simulation du coup demandé, dans le but de verifier si ce coup 
    engendre un echec si oui retourne True, si non retourn False;
    prend en paramètre : coord_d = coordonnée de départ de la piece joué
    coord_a = coordonnée d'arrivée de la piece joué
    piece = piece joué
    verif_ecehc = Rn ou Rb pour savoir sur quel roi verifier l'échec
    m = matrice du jeu"""
    m2 = copy.deepcopy(m) # copie la matrice sans qu'elle soit relié entre elles
    m2[coord_a[1]][coord_a[0]] = piece # simulation du coup dans la matrice copié
    m2[coord_d[1]][coord_d[0]] = '  ' # simulation du coup dans la matrice copié
    if piece[0] == "R": # cas spécial si le roi est la pièce bougé
        coord_roi = coord_a
    if len(echec(coord_roi,verif_echec,m2)) == 0: # vérification si le coup demandé n'engendre pas un echec sur son propre roi (découverte)
        return True
    else:
        return False
    
def verif_deplacement(coord_depart,coord_arrive,m,trait,coord_roi,save_coup):
    """ Fonction permettant de vérifier si le coup demandé par le joueur est autorisé dans les règles des échecs.
    Elle prend en paramètre : coord_depart = coordonnée de départ de la pièce demandé par le joueur sous format (x,y),
    coord_arrive = coordonnée de destination de la pièce demandé par le joueur sous format (x,y),
    m = matrice représentant l'état de l'échiqier durant la partie,
    trait = prend les valeurs 0 ou 1, 0 = trait au blanc , 1 = trait au noir,
    coord_roi = coordonnée du roi du joueur qui joue sous format (x,y),
    save_coup = liste de tuple : (coord_depart,coord_arrive,piece) qui correspond à l'historique des coups de la partie.
    La fonction renvoie un tuple (True ou False, coup spécial) en indice 0 = True si déplacement autorisé ou False si déplacement non autorisé
    en indice 1 = une valeur string correspondant à un coup spécial comme 'pion passé' , 'petit roque' ou 'grand roque' (cf cahier des charges)."""
    p_n=['Tn','Cn','Fn','Rn','Dn','Fn','Cn','Tn','Pn']
    p_b=['Tb','Cb','Fb','Rb','Db','Fb','Cb','Tb','Pb']
    coord_depart_save = coord_depart
    vecteur_deplacement = (coord_arrive[0]-coord_depart[0],coord_arrive[1]-coord_depart[1])
    piece = m[coord_depart[1]][coord_depart[0]]
    verif_echec = m[coord_roi[1]][coord_roi[0]]
    if coord_arrive[0]>8 or coord_arrive[0]<1 or coord_arrive[1]>7 or coord_arrive[1]<0: # vérifie si la case de destination est dans l'échiquier de 8x8
        return (False,None)
    
    elif m[coord_arrive[1]][coord_arrive[0]] in p_n and piece in p_n or m[coord_arrive[1]][coord_arrive[0]] in p_b and piece in p_b:
        return (False,None)
    
    elif (trait == 0 and piece not in p_b) or (trait == 1 and piece not in p_n): # vérifie que le joueur joue une piece correspondant à sa couleur
        return (False,None)
    
    
    elif (piece == "Cb" or piece == "Cn") and (vecteur_deplacement == (-1,2) or vecteur_deplacement == (1,2) or vecteur_deplacement == (2,1) or vecteur_deplacement == (2,-1) or vecteur_deplacement == (1,-2) or vecteur_deplacement == (-1,-2) or vecteur_deplacement == (-2,-1) or vecteur_deplacement == (-2,1)): # vérifie le mouvement si la piece est un cavalier
        return (simul(coord_depart_save,coord_arrive,piece,coord_roi,verif_echec,m),None)
        
    elif (piece == "Fb" or piece == "Fn" or piece == "Db" or piece == "Dn") and (vecteur_deplacement[0] == vecteur_deplacement[1] or vecteur_deplacement[0] == (vecteur_deplacement[1]*(-1))): # Vérifie le mouvement en diagonale pour un fou ou une dame
        while coord_depart != coord_arrive:
            coord_depart = (int(coord_depart[0] +(vecteur_deplacement[0] / abs(vecteur_deplacement[0]))),int(coord_depart[1] +(vecteur_deplacement[1] / abs(vecteur_deplacement[1]))))
            if ((m[coord_depart[1]][coord_depart[0]] in p_n and piece == 'Fb' or piece == 'Db') or (m[coord_depart[1]][coord_depart[0]] in p_b and piece == 'Fn' or piece == 'Dn')) and coord_depart == coord_arrive:
                return (simul(coord_depart_save,coord_arrive,piece,coord_roi,verif_echec,m),None)
            elif m[coord_depart[1]][coord_depart[0]] != '  ':
                return (False,None)
        return (simul(coord_depart_save,coord_arrive,piece,coord_roi,verif_echec,m),None)
    
    elif (piece == "Tb" or piece == "Tn" or piece == "Db" or piece == "Dn") and ((vecteur_deplacement[0]==0 and (vecteur_deplacement[1]<0 or vecteur_deplacement[1]>0)) or ((vecteur_deplacement[0]<0 or vecteur_deplacement[0]>0) and vecteur_deplacement[1]==0)): # Vérifie le mouvement vertical et horizontal pour une tour ou une dame
        while coord_depart != coord_arrive:
            if vecteur_deplacement[0]==0 and (vecteur_deplacement[1]>0 or vecteur_deplacement[1]<0) :
                coord_depart = (coord_depart[0],int(coord_depart[1] +(vecteur_deplacement[1] / abs(vecteur_deplacement[1]))))
                if ((m[coord_depart[1]][coord_depart[0]] in p_n and (piece == 'Tb' or piece == 'Db')) or (m[coord_depart[1]][coord_depart[0]] in p_b and (piece == 'Tn' or piece == 'Dn'))) and coord_depart == coord_arrive:
                    return (simul(coord_depart_save,coord_arrive,piece,coord_roi,verif_echec,m),None)
                elif m[coord_depart[1]][coord_depart[0]] != '  ':
                    return (False,None)
            else:
                coord_depart = (int(coord_depart[0] +(vecteur_deplacement[0] / abs(vecteur_deplacement[0]))),coord_depart[1])
                if ((m[coord_depart[1]][coord_depart[0]] in p_n and (piece == 'Tb' or piece == 'Db')) or (m[coord_depart[1]][coord_depart[0]] in p_b and (piece == 'Tn' or piece == 'Dn'))) and coord_depart == coord_arrive:
                    return (simul(coord_depart_save,coord_arrive,piece,coord_roi,verif_echec,m),None)
                elif m[coord_depart[1]][coord_depart[0]] != '  ':
                    return (False,None)
        return (simul(coord_depart_save,coord_arrive,piece,coord_roi,verif_echec,m),None)
    
    elif ((piece == "Rn" and coord_depart == (5,0)) or (piece == "Rb" and coord_depart == (5,7))) and vecteur_deplacement == (2,0) and m[coord_depart[1]][coord_depart[0]+1]=='  ' and m[coord_depart[1]][coord_depart[0]+2]== '  ' : # Vérifie le petit roque
        for elt in save_coup:
            if piece == elt[2]:
                return (False,None)
            elif "T"+piece[1] == elt[2] and elt[0] == (coord_depart[0]+3,coord_depart[1]):
                return (False,None)
        if echec(coord_depart,piece,m) == [] and echec((coord_depart[0]+1,coord_depart[1]),piece,m) == [] and echec((coord_depart[0]+2,coord_depart[1]),piece,m) == [] :
            return (True,"petit roque")
        else:
            return (False,None)
    
    elif ((piece == "Rn" and coord_depart == (5,0)) or (piece == "Rb" and coord_depart == (5,7))) and vecteur_deplacement == (-2,0) and m[coord_depart[1]][coord_depart[0]-1]=='  ' and m[coord_depart[1]][coord_depart[0]-2]== '  ' and m[coord_depart[1]][coord_depart[0]-3]== '  ' : # Vérifie le grand roque
        for elt in save_coup:
            if piece == elt[2]:
                return (False,None)
            elif "T"+piece[1] == elt[2] and elt[0] == (coord_depart[0]+3,coord_depart[1]):
                return (False,None)
        if echec(coord_depart,piece,m) == [] and echec((coord_depart[0]-1,coord_depart[1]),piece,m) == [] and echec((coord_depart[0]-2,coord_depart[1]),piece,m) == [] and echec((coord_depart[0]-3,coord_depart[1]),piece,m) == [] :
            return (True,"grand roque")
        else:
            return (False,None)
        
    elif (piece == "Rb" or piece == "Rn") and (vecteur_deplacement == (-1,0) or vecteur_deplacement == (-1,1) or vecteur_deplacement == (0,1) or vecteur_deplacement == (1,1) or vecteur_deplacement == (1,0) or vecteur_deplacement == (1,-1) or vecteur_deplacement == (0,-1) or vecteur_deplacement == (-1,-1)) and ((m[coord_arrive[1]][coord_arrive[0]] in p_b and piece in p_n) or (m[coord_arrive[1]][coord_arrive[0]] in p_n and piece in p_b) or (m[coord_arrive[1]][coord_arrive[0]] == '  ')) : # vérifie mouvement du roi en déplacement d'une case autours de lui
        return (simul(coord_depart_save,coord_arrive,piece,coord_roi,verif_echec,m),None)
    
    elif piece == "Pn" and coord_depart[1]==4 and (vecteur_deplacement == (1,1) or vecteur_deplacement == (-1,1)) and save_coup[-1] == ((coord_depart[0]+vecteur_deplacement[0],coord_depart[1]+2),(coord_depart[0]+vecteur_deplacement[0],coord_depart[1]),'Pb'): # Vérifie la prise en passant par les noirs (cf cahier des charges)
        if simul(coord_depart_save,coord_arrive,piece,coord_roi,verif_echec,m) == True:
            return (True,"pion passé")
        else:
            return (False,None)
    
    elif piece == "Pb" and coord_depart[1]==3 and (vecteur_deplacement == (1,-1) or vecteur_deplacement == (-1,-1)) and save_coup[-1] == ((coord_depart[0]+vecteur_deplacement[0],coord_depart[1]-2),(coord_depart[0]+vecteur_deplacement[0],coord_depart[1]),'Pn'): # Vérifie la prise en passant par les blancs (cf cahier des charges)
        if simul(coord_depart_save,coord_arrive,piece,coord_roi,verif_echec,m) == True:
            return (True,"pion passé")
        else:
            return (False,None)
    
    elif ((piece == "Pn" and vecteur_deplacement == (0,2)) or (piece == "Pb" and vecteur_deplacement == (0,-2))) and ((piece == "Pn" and m[coord_depart[1]][0] == '7') or (piece == "Pb" and m[coord_depart[1]][0] == '2')): # Vérifie le coup spécial du pion où il avance de 2 cases si c'est son 1er coup (cf cahier des charges)
        if piece == "Pn" and m[coord_arrive[1]][coord_arrive[0]] == '  ' and m[coord_arrive[1]-1][coord_arrive[0]] == '  ':
            return (simul(coord_depart_save,coord_arrive,piece,coord_roi,verif_echec,m),None)
        elif piece == "Pb" and m[coord_arrive[1]][coord_arrive[0]] == '  ' and m[coord_arrive[1]+1][coord_arrive[0]] == '  ':
            return (simul(coord_depart_save,coord_arrive,piece,coord_roi,verif_echec,m),None)
        else:
            return (False,None)
    
    elif (piece == "Pn" and vecteur_deplacement == (0,1)) or (piece == "Pb" and vecteur_deplacement == (0,-1)): # Vérifie un déplacement vers l'avant d'un pion
        if m[coord_arrive[1]][coord_arrive[0]] == '  ':
            return (simul(coord_depart_save,coord_arrive,piece,coord_roi,verif_echec,m),None)
        else:
            return (False,None)
        
    elif ((piece == "Pn" and (vecteur_deplacement == (-1,1) or vecteur_deplacement == (1,1))) or (piece == "Pb" and (vecteur_deplacement == (1,-1) or vecteur_deplacement == (-1,-1)))) and ((m[coord_arrive[1]][coord_arrive[0]] in p_b and piece == 'Pn') or (m[coord_arrive[1]][coord_arrive[0]] in p_n and piece == 'Pb')): # vérifie le déplacament si le pion mange une piece adverse
        return (simul(coord_depart_save,coord_arrive,piece,coord_roi,verif_echec,m),None)
    else:
        return (False,None)

def echec(coord,piece,m):
    """ Fonction permettant de détecté s'il y a échec au roi.
    Elle prend en paramètre : coord = coordonnée du roi ou l'on doit vérifier l'échec sous format (x,y),
    piece = Rb ou Rn, Roi blanc ou Roi noir,
    m = matrice représentant l'état de l'échiqier durant la partie,
    Elle retourne une liste attaque contenant des tuples : (piece attaquant le roi, vecteur directeur de l'attaque, coordonnée de la pièce qui attaque le roi)"""
    attaque = []
    coord_save = coord
    p_n=['Tn','Fn']
    p_b=['Tb','Fb']
    p_n_2=['Cn','Rb']
    p_b_2=['Cb','Rb']
    dico_depl={'T':[(1,0),(0,1),(-1,0),(0,-1)],
               'F':[(-1,-1),(1,1),(1,-1),(-1,1)],}
    dico_depl_2 = {'C':[(-1,2),(2,-1),(1,2),(2,1),(-2,-1),(-1,-2),(-2,1),(1,-2)],
                   'R':[(1,0),(1,1),(-1,-1),(0,1),(-1,0),(0,-1),(1,-1),(-1,1)],
                   'Pb':[(-1,1),(1,1)],
                   'Pn':[(1,-1),(-1,-1)]}
    if piece == "Rn": # Vérifie l'échec sur le Roi blanc
        for p in p_b: # vérifie si le roi est attaqué sur les axes vertical, horizontal et diagonal
            for d in dico_depl[p[0]]: 
                 while (1<=coord[0]<=8 and 0<=coord[1]<=7):
                     if m[coord[1]][coord[0]] != '  ' and m[coord[1]][coord[0]] != 'Rn':
                         if m[coord[1]][coord[0]] == p or m[coord[1]][coord[0]] == 'Db':
                             attaque.append([p,d,coord])
                         break
                     coord = (coord[0]+d[0],coord[1]+d[1])
                 coord=coord_save
        coord=coord_save
        for p in p_b_2: # vérifie si le roi est attaqué par un cavalier ou le roi adverse
            for d in dico_depl_2[p[0]]:
                 coord = (coord[0]+d[0],coord[1]+d[1])
                 if coord[0]<=8 and coord[0]>=1 and coord[1]>=0 and coord[1]<=7:
                     if m[coord[1]][coord[0]] != '  ' and m[coord[1]][coord[0]] != 'Rn':
                         if m[coord[1]][coord[0]] == p:
                             attaque.append([p,d,coord])
                 coord=coord_save
        coord=coord_save
        p = 'Pb'
        for d in dico_depl_2['Pb']: # Vérifie si le roi est attaqué par un pion adverse
                 coord = (coord[0]+d[0],coord[1]+d[1])
                 if coord[0]<=8 and coord[0]>=1 and coord[1]>=0 and coord[1]<=7:
                     if m[coord[1]][coord[0]] != '  ' and m[coord[1]][coord[0]] != 'Rn':
                         if m[coord[1]][coord[0]] == 'Pb':
                             attaque.append([p,d,coord])
                 coord=coord_save
        return attaque
    if piece == "Rb": # Vérifie léchec sur le roi noir
        for p in p_n: # vérifie si le roi est attaqué sur les axes vertical, horizontal et diagonal
            for d in dico_depl[p[0]]:
                 while (1<=coord[0]<=8 and 0<=coord[1]<=7):
                     if m[coord[1]][coord[0]] != '  ' and m[coord[1]][coord[0]] != 'Rb':
                         if m[coord[1]][coord[0]] == p or m[coord[1]][coord[0]] == 'Dn':
                             attaque.append([p,d,coord])
                         break
                     coord = (coord[0]+d[0],coord[1]+d[1])
                 coord=coord_save
        coord=coord_save
        for p in p_n_2: # vérifie si le roi est attaqué par un cavalier ou le roi adverse
            for d in dico_depl_2[p[0]]:
                 coord = (coord[0]+d[0],coord[1]+d[1])
                 if coord[0]<=8 and coord[0]>=1 and coord[1]>=0 and coord[1]<=7:
                     if m[coord[1]][coord[0]] != '  ' and m[coord[1]][coord[0]] != 'Rb':
                         if m[coord[1]][coord[0]] == p:
                             attaque.append([p,d,coord])
                 coord=coord_save
        coord=coord_save
        p = 'Pn'
        for d in dico_depl_2['Pn']: # Vérifie si le roi est attaqué par un pion adverse
                 coord = (coord[0]+d[0],coord[1]+d[1])
                 if coord[0]<=8 and coord[0]>=1 and coord[1]>=0 and coord[1]<=7:
                     if m[coord[1]][coord[0]] != '  ' and m[coord[1]][coord[0]] != 'Rb':
                         if m[coord[1]][coord[0]] == 'Pn':
                             attaque.append([p,d,coord])
                 coord=coord_save
        return attaque
def echec_mat(m,coord_roi,trait,attaque,save_coup):
    """ Fonction permettant de vérifier s'il y a échec et mat, si oui retourne True sinon False;
    prend en paramètre : m = matrice du jeu
    coord_roi = coordonnée du roi où on doit vérifier l'échec et mat
    trait = valeur binaire en fonction du tour du joueurs( tour au blanc ou noir)
    attaque = liste des attaques de mise en échec du roi donné par la fonction echec
    save_coup = liste de tous les coups joué depuis le début de la partie"""
    Etat = {'Pn' : [], 
            'Tn' : [],
            'Cn' : [],
            'Fn' : [],
            'Dn' : [],
            'Rn' : [],
            'Pb' : [],
            'Tb' : [],
            'Cb' : [],
            'Fb' : [],
            'Db' : [],
            'Rb' : [],}
    p_n = ['Pn','Cn','Fn','Dn','Tn']
    p_b = ['Pb','Cb','Fb','Db','Tb']
    save_del = []
    for y in range(8):
        for x in range(1,9):
            if m[y][x] != '  ':
                Etat[m[y][x]].append((x,y)) # Récuperer les coordonnées de chaque pièces sur l'échiquier  
    dico_depl_2 = {'C':[(-1,2),(2,-1),(1,2),(2,1),(-2,-1),(-1,-2),(-2,1),(1,-2)],
                   'R':[(1,0),(1,1),(-1,-1),(0,1),(-1,0),(0,-1),(1,-1),(-1,1)],
                   'Pb':[(-1,-1),(1,-1)],
                   'Pn':[(1,1),(-1,1)]}
    for i in dico_depl_2['R']: # Vérifie si le roi peut bouger autours de lui
        if verif_deplacement(coord_roi,(coord_roi[0]+i[0],coord_roi[1]+i[1]),m,trait,coord_roi,save_coup)[0] == True:
            return False
    
    if trait == 0:
        pieces = p_b
    else:
        pieces = p_n
    for a in range(len(attaque)):
        if attaque[a][0][0] == 'T' or attaque[a][0][0] == 'F': # Vérifie si une piece possède le déplacement pour obstruer la ligne ou les lignes d'attaque
            depl = (attaque[a][1][0]*(-1),attaque[a][1][1]*(-1))
            coord = attaque[a][2]
            while coord != coord_roi:
                for c in range(5):
                    for c2 in range(len(Etat[pieces[c]])):
                        if verif_deplacement(Etat[pieces[c]][c2],coord,m,trait,coord_roi,save_coup)[0] == True:
                            return False
                coord = (coord[0]+depl[0],coord[1]+depl[1])
            save_del.append(a)
    for q in save_del: # supprime les attaques au roi qui ont été verifié
        del attaque[q]
    save_del = []

    if len(attaque) == 0: # Si tout a été vérifié alors il y a échec et mat
        return True
    
    for j in range(len(attaque)): # Vérifie les attaques restantes
        depl = (attaque[j][1][0]*(-1),attaque[j][1][1]*(-1))
        coord = attaque[j][2]
        for g in range(5):
            for g2 in range(len(Etat[pieces[g]])):
                if verif_deplacement(Etat[pieces[g]][g2],coord,m,trait,coord_roi,save_coup)[0] == True:
                    return False
    
    return True
                    
          
def partie():
    """ Fonction permettant de lancer la partie d'échec avec l'affichege, ceci est le squelette d'une partie ;
    cette fonction retourne rien mais permet de terminer la parte"""
    user32 = ctypes.windll.user32 # Permet d'obtenir les dimmensions de l'écran pour l'adapter à la fenêtre turtle
    xx = user32.GetSystemMetrics(0) # Permet d'obtenir les dimmensions de l'écran pour l'adapter à la fenêtre turtle
    yy = user32.GetSystemMetrics(1) # Permet d'obtenir les dimmensions de l'écran pour l'adapter à la fenêtre turtle
    setup (width= xx, height= yy, startx=0, starty=0) # Appliquer les dimmensions de l'écran à la fenêtre turtle
    yy = 800
    coup = 0 # variable comptant les coups
    print("Jouons aux Echecs !!!! Lets GO")
    nom_blanc = textinput("Joueurs","Joueur Blanc :") # obtenir le nom du joueur jouant les blancs
    nom_noir = textinput("Joueurs","Joueur Noir :") # obtenir le nom du joueur jouant les noirs
    jeu_blanc = plateau_blanc() # la variable jeu blanc stocke la matrice de jeu vu du côté blanc , les coordonnées sont calculées en fonction de cette matrice
    jeu_noir = plateau_noir() # la variable jeu blanc stocke la matrice de jeu vu du côté noir
    trait = 0 # Définir c'est a qui de joué, 0 = tour au blanc , 1 = tour au noir
    piece_joue = "" # variable stockant le nom de la piece joué
    destination = "" # variable stockant les coordonnées de destination format lettre-chiffre
    pose_actuel = "" # variable stockant les coordonnées de destination lettre-chiffre
    save_coup = [] # variable stockant une liste de tuple : (coord_depart,coord_arrive,piece) qui correspond à l'historique des coups de la partie 
    annonce_blanc = "A "+nom_blanc+' de jouer, trait au blanc' # variable stockant la phrase d'annonce du tour des blancs 
    annonce_noir = "A "+nom_noir+' de jouer, trait au noir' # variable stockant la phrase d'annonce du tour des noirs
    Echec_et_mat = False # variable stockant True ou False en fonction s'il y a echec et mat ou pas 
    while 0 != 1: # Boucle infinie, arret à l'echec et mat
        affiche_echec = "" # variable stockant "Rn" ou "Rb" si il y a echec sur le roi noir ou le roi blanc
        if trait == 0: # Si le tour est au blanc      
            for y in range(len(jeu_blanc)): # Parcours la matrice de jeu 
                for x in range(len(jeu_blanc[0])): # Parcours la matrice de jeu 
                    if jeu_blanc[y][x] == 'Rb': # Recherche de la position du Roi blanc
                        list_attq = echec((x,y),"Rb",jeu_blanc) # Vérification si le roi blanc est en échec au roi
                        coord_roi = (x,y) # variable stockant les coordonnées du roi blanc
                        if len(list_attq) >= 1: # Si le roi blanc est en échec
                            affiche_echec = "Rb" # on stocke la valeur "Rb" dans affiche_echec pour indiquer à l'affichage que le roi blanc est en échec
                            if echec_mat(jeu_blanc,coord_roi,trait,list_attq,save_coup) == True: # Vérification de l'échec et mat sur le roi blanc
                                Echec_et_mat = True # on stocke la valeur True dans la variable Echec_et_mat 
                            
            echiquier(int(yy/10),jeu_blanc,affiche_echec,coup) # fait appel à la fonction echiquier pour afficher le plateau du côté blanc en turtle
            if Echec_et_mat == True: # Si il y a echec et mat sur les blancs
                text_fin = "Echec et Mat, " + nom_blanc +" a perdu avec les noirs." # variable stockant le texte de fin de partie
                textinput(text_fin,"Renseigner la zone pour terminer la partie :") # affiche une entrée textuel qui permet de geler la position de fin de partie, quand le joueur appuie sur ok, la fenetre turtle se ferme
                bye() # ferme la fenetre turtle
                return # sort de la fonction partie et termine la partie
            pose_actuel = textinput(annonce_blanc,"Position de la piece a joue :") # demande au joueur les coordonnées de la piece qu'il veut bouger, elles sont stocké dans la variable pose_actuel sous format lettre-chiffre
            destination = textinput(annonce_blanc,"Case de destination :") # demande au joueur les coordonnées de destination de la piece qu'il veut bouger, elles sont stocké dans la variable destination sous format lettre-chiffre
            while len(pose_actuel)!=2 or len(destination)!=2 or not(97<=ord(pose_actuel[0])<=104) or not(49<=ord(pose_actuel[1])<=56) or not(97<=ord(destination[0])<=104) or not(49<=ord(destination[1])<=56): # Detecte si le joueur fait une erreur de syntaxe 
                pose_actuel = textinput("Erreur de syntaxe","Position de la piece a joue :")
                destination = textinput("Erreur de syntaxe","Case de destination :")
            coord_depart = (int(ord(pose_actuel[0])-96),8-int(pose_actuel[1])) # traduit le format lettre-chiffre stocké dans pose_actuel en un tuple (x,y) de valeur int
            coord_arrive = (int(ord(destination[0])-96),8-int(destination[1])) # traduit le format lettre-chiffre stocké dans destination en un tuple (x,y) de valeur int
            while verif_deplacement(coord_depart,coord_arrive,jeu_blanc,trait,coord_roi,save_coup)[0] == False: # fait appel à la fonction verif_deplacement pour verifier si le déplacement demandé par le joueur est autorisé dans les règles du jeu (cf cahier des charges)
                pose_actuel = textinput("Deplacement non autorise","Position de la piece a joue :") # le programme redemande au joueur de déplacer une piece car le déplacement demandé précédement n'était pas autorisé
                destination = textinput("Deplacement non autorise","Case de destination :")
                while len(pose_actuel)!=2 or len(destination)!=2 or not(97<=ord(pose_actuel[0])<=104) or not(49<=ord(pose_actuel[1])<=56) or not(97<=ord(destination[0])<=104) or not(49<=ord(destination[1])<=56) : # Detecte si le joueur fait une erreur de syntaxe 
                    pose_actuel = textinput("Erreur de syntaxe","Position de la piece a joue :")
                    destination = textinput("Erreur de syntaxe","Case de destination :")
                coord_depart = (int(ord(pose_actuel[0])-96),8-int(pose_actuel[1]))
                coord_arrive = (int(ord(destination[0])-96),8-int(destination[1]))
        else: # Si le tour est au noir
            for y in range(len(jeu_blanc)): # Parcours la matrice de jeu 
                for x in range(len(jeu_blanc[0])): # Parcours la matrice de jeu 
                    if jeu_blanc[y][x] == 'Rn':  # Recherche de la position du Roi noir
                        list_attq = echec((x,y),"Rn",jeu_blanc) # Vérification si le roi noir est en échec au roi
                        coord_roi = (x,y)  # variable stockant les coordonnées du roi noir
                        if len(list_attq) >=1: # Si le roi noir est en échec
                            affiche_echec = "Rn" # on stocke la valeur "Rn" dans affiche_echec pour indiquer à l'affichage que le roi noir est en échec
                            if echec_mat(jeu_blanc,coord_roi,trait,list_attq,save_coup) == True:  # Vérification de l'échec et mat sur le roi noir
                                Echec_et_mat = True # on stocke la valeur True dans la variable Echec_et_mat
                            
            echiquier(int(yy/10),jeu_noir[1:],affiche_echec,coup) # fait appel à la fonction echiquier pour afficher le plateau du côté noir en turtle
            if Echec_et_mat == True: # Si il y a echec et mat sur les noir
                text_fin = "Echec et Mat, " + nom_noir +" a perdu avec les noirs." # variable stockant le texte de fin de partie
                textinput(text_fin,"Renseigner la zone pour terminer la partie :") # affiche une entrée textuel qui permet de geler la position de fin de partie, quand le joueur appuie sur ok, la fenetre turtle se ferme
                bye() # ferme la fenetre turtle
                return # sort de la fonction partie et termine la partie
            pose_actuel = textinput(annonce_noir,"Position de la piece a joue :")  # demande au joueur les coordonnées de la piece qu'il veut bouger, elles sont stocké dans la variable pose_actuel sous format lettre-chiffre
            destination = textinput(annonce_noir,"Case de destination :") # demande au joueur les coordonnées de destination de la piece qu'il veut bouger, elles sont stocké dans la variable destination sous format lettre-chiffre
            while len(pose_actuel)!=2 or len(destination)!=2 or not(97<=ord(pose_actuel[0])<=104) or not(49<=ord(pose_actuel[1])<=56) or not(97<=ord(destination[0])<=104) or not(49<=ord(destination[1])<=56) : # Detecte si le joueur fait une erreur de syntaxe 
                pose_actuel = textinput("Erreur de syntaxe","Position de la piece a joue :")
                destination = textinput("Erreur de syntaxe","Case de destination :")
            coord_depart = (int(ord(pose_actuel[0])-96),8-int(pose_actuel[1])) # traduit le format lettre-chiffre stocké dans pose_actuel en un tuple (x,y) de valeur int
            coord_arrive = (int(ord(destination[0])-96),8-int(destination[1])) # traduit le format lettre-chiffre stocké dans destination en un tuple (x,y) de valeur int
            while verif_deplacement(coord_depart,coord_arrive,jeu_blanc,trait,coord_roi,save_coup)[0] == False: # fait appel à la fonction verif_deplacement pour verifier si le déplacement demandé par le joueur est autorisé dans les règles du jeu (cf cahier des charges)
                pose_actuel = textinput("Deplacement non autorise","Position de la piece a joue :") # le programme redemande au joueur de déplacer une piece car le déplacement demandé précédement n'était pas autorisé
                destination = textinput("Deplacement non autorise","Case de destination :")
                while len(pose_actuel)!=2 or len(destination)!=2 or not(97<=ord(pose_actuel[0])<=104) or not(49<=ord(pose_actuel[1])<=56) or not(97<=ord(destination[0])<=104) or not(49<=ord(destination[1])<=56) : # Detecte si le joueur fait une erreur de syntaxe 
                    pose_actuel = textinput("Erreur de syntaxe","Position de la piece a joue :")
                    destination = textinput("Erreur de syntaxe","Case de destination :")
                coord_depart = (int(ord(pose_actuel[0])-96),8-int(pose_actuel[1]))
                coord_arrive = (int(ord(destination[0])-96),8-int(destination[1]))
        
        # Déplacement des pièces dans la matrice de jeu
        if verif_deplacement(coord_depart,coord_arrive,jeu_blanc,trait,coord_roi,save_coup)[1] == "pion passé": # Déplacement spécial : pion passé
            jeu_blanc[coord_depart[1]][coord_depart[0]+(coord_arrive[0]-coord_depart[0])] = '  '
            jeu_noir[int(pose_actuel[1])][(9-(ord(pose_actuel[0])-96))+((9-(ord(destination[0])-96))-(9-(ord(pose_actuel[0])-96)))] = '  '
        if verif_deplacement(coord_depart,coord_arrive,jeu_blanc,trait,coord_roi,save_coup)[1] == "petit roque": # Déplacement spécial : petit roque
            jeu_blanc[coord_depart[1]][coord_depart[0]+1] = jeu_blanc[coord_depart[1]][coord_depart[0]+3]
            jeu_blanc[coord_depart[1]][coord_depart[0]+3] = '  '
            jeu_noir[int(pose_actuel[1])][(9-(ord(pose_actuel[0])-96))-1] = jeu_noir[int(pose_actuel[1])][(9-(ord(pose_actuel[0])-96))-3]
            jeu_noir[int(pose_actuel[1])][(9-(ord(pose_actuel[0])-96))-3] = '  '
        if verif_deplacement(coord_depart,coord_arrive,jeu_blanc,trait,coord_roi,save_coup)[1] == "grand roque": # Déplacement spécial : grand roque
            jeu_blanc[coord_depart[1]][coord_depart[0]-1] = jeu_blanc[coord_depart[1]][coord_depart[0]-4]
            jeu_blanc[coord_depart[1]][coord_depart[0]-4] = '  '
            jeu_noir[int(pose_actuel[1])][(9-(ord(pose_actuel[0])-96))+1] = jeu_noir[int(pose_actuel[1])][(9-(ord(pose_actuel[0])-96))+4]
            jeu_noir[int(pose_actuel[1])][(9-(ord(pose_actuel[0])-96))+4] = '  '
        piece_joue = jeu_blanc[8-int(pose_actuel[1])][ord(pose_actuel[0])-96] # stocke l'abréviation de la piece demandé par le joueur (cf cahier des charges)
        piece_joue = promotion(coord_arrive,piece_joue) # fait appel à la fonction promotion qui verifie si le joueur a le droit à une promotion et demande la promotion au joueur si oui
        jeu_blanc[8-int(pose_actuel[1])][ord(pose_actuel[0])-96] = '  ' # la case initiale de la pièce devient vide
        jeu_noir[int(pose_actuel[1])][9-(ord(pose_actuel[0])-96)] = '  ' # la case initiale de la pièce devient vide
        jeu_blanc[8-int(destination[1])][ord(destination[0])-96] = piece_joue # la case de destination de la piece stocke l'abréviation de la pièce dans la matrice (cf cahier des charges)
        jeu_noir[int(destination[1])][9-(ord(destination[0])-96)] = piece_joue # la case de destination de la piece stocke l'abréviation de la pièce dans la matrice (cf cahier des charges)
        coup += 1 # Augmente de 1 le compteur des coups 
        save_coup.append((coord_depart,coord_arrive,piece_joue)) # ajoute les coordonnées de départ , les coordonnées d'arrivée et la pièce déplacé dans l'historique des coups
        trait = (trait-1)*(-1) # Le tour passe au joueur adverse
partie() # lancer la partie