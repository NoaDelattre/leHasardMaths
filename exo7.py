from random import*

liste = ['Florentin', 'Raphael', 'Julie', 'Enzo', 'Romuald', 'Grégoire', 'Dorian', 'Yanis']

tailleListeBinomes = len(liste)/2
#print(int(tailleListeBinomes))

groupes = []


# Version 2.2
for i in range(len(liste)):
    for j in range(2):
        binomes = []
        eleve1 = choice(liste) # str
        binomes.append(eleve1)
        eleve2 = choice(liste) # str 
        binomes.append(eleve2)
    groupes.append(binomes)
    liste.pop(liste.index(eleve1))
    liste.pop(liste.index(eleve2))
print(groupes)












# Version 2.1 
#for i in range(len(liste)):
    #for j in range(2):
        #binomes = []
        #eleve1 = choice(liste) # str
        #eleve2 = choice(liste) # str 
        #binomes.append(eleve1)
        #binomes.append(eleve2)
    #groupes.append(binomes)
    #liste.pop(eleve1)
    #liste.pop(liste[eleve2])
#print(groupes)








# Version 2.0
#for i in range(len(liste)):
    #for j in range(2):
        #binomes = []
        #eleve1 = choice(liste)
        #eleve2 = choice(liste)
        #binomes.append(eleve1)
        #binomes.append(eleve2)
    #groupes.append(binomes)
#print(groupes)