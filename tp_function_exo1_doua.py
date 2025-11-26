
scores=[]

taille=int(input("Enter the number of students"))
for i in range(taille):
    note=float(input("Enter the score of student "))
    scores.append(note)

score_sup=[]
score_inf=[]
for score in scores:
    if score > (sum(scores) / len(scores)):
       score_sup.append(score) 
    else:
        score_inf.append(score)
def analyze_scores(scores):
    score={
       " average" : sum(scores) / len(scores),
        "notes_sup":score_sup,
       "notes_inf":score_inf
        }
    return score
result=analyze_scores(scores)
print(result)