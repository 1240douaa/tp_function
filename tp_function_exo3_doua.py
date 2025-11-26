etudiants=[]
moyennes=[]

taille=int(input("Enter the number of students"))
for i in range(taille):
    etudiant=input("Enter the name of student ")
    etudiants.append(etudiant)
    moyenne=float(input("Enter the average score of student "))
    moyennes.append(moyenne)
map_maj=map(lambda x:x.upper(),etudiants)
def filtrage (map_maj,moyennes):
    resultat=[]
    for nom,moyenne in zip(map_maj,moyennes):
        if moyenne>=12:
            resultat.append((nom,moyenne))
    return resultat
resultat=filtrage(map_maj,moyennes)
print(resultat)