import csv
import os
import random

NUM_ITEMS=21

def markov1(agg, steps):
    state=random.randint(0, NUM_ITEMS-1)
    preceds=[set() for _ in range(NUM_ITEMS)]
    for ranking in agg:
        for i in range(len(ranking)):
            for content in ranking[0:i]:
                preceds[content].add(ranking[i])
    preceds=[list(item) for item in preceds]
    print(preceds)
    visits=[0]*NUM_ITEMS
    for _ in range(steps):
        if(preceds[state]):
            state=random.choice(preceds[state])
        visits[state]+=1
    return visits

def markov2(agg, steps):
    state=random.randint(0, NUM_ITEMS-1)
    visits=[0]*NUM_ITEMS
    for _ in range(steps):
        ranking=random.choice(agg)
        while state not in ranking:
            ranking=random.choice(agg)
        state=random.choice(ranking[0:ranking.index(state)+1])
        visits[state]+=1
    return visits

def markov3(agg, steps):
    state=random.randint(0, NUM_ITEMS-1)
    visits=[0]*NUM_ITEMS
    for _ in range(steps):
        ranking=random.choice(agg)
        while state not in ranking:
            ranking=random.choice(agg)
        newState=random.choice(ranking)
        if(ranking.index(newState)<ranking.index(state)):
            state=newState
        visits[state]+=1
    return visits

def markov4(agg, steps):
    state=random.randint(0, NUM_ITEMS-1)
    preceds=[[0]*NUM_ITEMS for _ in range(NUM_ITEMS)]
    half=len(agg)//2
    for ranking in agg:
        for i in range(len(ranking)):
            for content in ranking[i+1:NUM_ITEMS]:
                preceds[i][content]+=1
    visits=[0]*NUM_ITEMS
    for _ in range(steps):
        newState=random.randint(0, NUM_ITEMS-1)
        if(preceds[newState>half]):
            state=newState
        visits[state]+=1
    return visits

def markovCont(agg, steps):
    state=random.randint(0, NUM_ITEMS-1)
    visits=[0]*NUM_ITEMS
    preferences=[]
    for i in range(NUM_ITEMS):
        temp=[0]*NUM_ITEMS
        for ranking in agg:
            for item in ranking:
                if(item==i):
                    break
                temp[item]+=1
        preferences.append(temp)
    itens=range(NUM_ITEMS)
    for _ in range(steps):
        state=random.choices(itens, weights=preferences[state])[0]
        visits[state]+=1
    return visits

scores=[0]*NUM_ITEMS
occ=[0]*NUM_ITEMS

agg=[]

for input in os.listdir("./data"):
    cleanName=input.split(".")[0]
    res=[]
    with open("./data/"+input, "r", encoding='utf-8') as f, open("./out/"+cleanName+".csv", "w") as out:
        for line in f:
            write=csv.writer(out, delimiter="|")
            temp=line.strip().split("{")
            if(len(temp)!=1):
                temp[1]=temp[1].split(",")
                for content in temp[1]:
                    content=int(content)
                    occ[content]+=1
                    res.append(content)
                    write.writerow([temp[0].strip(), content])
    step=1/(len(res)-1)
    for content, score in zip(res, [i*step for i in range(len(res))]):
        scores[content]+=score
    agg.append(res)

mostFrequent=max(occ)
for i in range(NUM_ITEMS):
    scores[i]=scores[i]/occ[i]

print(occ)
print(scores)

with open("Itens base.txt", "r", encoding='utf-8') as f:
    lines=[item.strip() for item in f]

comb=zip(scores, occ, lines)

comb=sorted(comb, key=lambda x: x[0])
print(comb)

with open("outBorda.csv", "w", encoding='utf-8') as f:
    write=csv.writer(f, delimiter=";")
    for score, oc, line in comb:
        write.writerow([line, score, oc])

scores=markov1(agg, 100000)
comb=zip(scores, occ, lines)

comb=sorted(comb, key=lambda x: x[0], reverse=True)
print(comb)

with open("outmarkov1.csv", "w", encoding='utf-8') as f:
    write=csv.writer(f, delimiter=";")
    for score, oc, line in comb:
        write.writerow([line, score, oc])

scores=markov2(agg, 100000)
comb=zip(scores, occ, lines)

comb=sorted(comb, key=lambda x: x[0], reverse=True)
print(comb)

with open("outmarkov2.csv", "w", encoding='utf-8') as f:
    write=csv.writer(f, delimiter=";")
    for score, oc, line in comb:
        write.writerow([line, score, oc])

scores=markov3(agg, 100000)
comb=zip(scores, occ, lines)

comb=sorted(comb, key=lambda x: x[0], reverse=True)
print(comb)

with open("outmarkov3.csv", "w", encoding='utf-8') as f:
    write=csv.writer(f, delimiter=";")
    for score, oc, line in comb:
        write.writerow([line, score, oc])

scores=markov4(agg, 100000)
comb=zip(scores, occ, lines)

comb=sorted(comb, key=lambda x: x[0], reverse=True)
print(comb)

with open("outmarkov4.csv", "w", encoding='utf-8') as f:
    write=csv.writer(f, delimiter=";")
    for score, oc, line in comb:
        write.writerow([line, score, oc])

scores=markovCont(agg, 100000)
comb=zip(scores, occ, lines)

comb=sorted(comb, key=lambda x: x[0], reverse=True)
print(comb)

with open("outMarkovCont.csv", "w", encoding='utf-8') as f:
    write=csv.writer(f, delimiter=";")
    for score, oc, line in comb:
        write.writerow([line, score, oc])