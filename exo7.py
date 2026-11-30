from random import*

liste = ['Florentin', 'Raphael', 'Julie', 'Enzo', 'Romuald', 'Grégoire', 'Dorian', 'Yanis']

tailleListeBinomes = len(liste)/2
#print(int(tailleListeBinomes))

groupes = []

for i in range(len(liste)):
    for j in range(2):
        binomes = []
        eleve1 = choice(liste)
        eleve2 = choice(liste)
        binomes.append(eleve1)
        binomes.append(eleve2)
    groupes.append(binomes)
    print(groupes)








#for i in range(len(liste)):
    #choix = choice(liste)
    #binome = []
    #print(list.pop(liste[choix]))
    #groupes.append(choix)