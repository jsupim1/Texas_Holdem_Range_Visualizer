import itertools
import numpy
import operator

filename = "OffsuitStrengths2.txt";

ranks = 'AKQJT98765432';
highranks = 'TJQKA';

norm = 2**20;

Combinations = [];
for i1 in ranks:
    for i2 in ranks:
        for i3 in ranks:
            for i4 in ranks:
                for i5 in ranks:
                    Combinations.append([i1, i2, i3, i4, i5])
                    

def Value(v):
    if str(v) in highranks:
        r = highranks.index(v) + 10;
        return r
    else:
        return int(v)

def Values(Vector):
    v = [];
    for i in Vector:
        v.append(Value(i));

    v = numpy.sort(v);
    return v

def MaxValue(cards):

    return max(Values(cards))

def FindStraight(cards):

    cs = cards;
    s = 1<<cs[0]|1<<cs[1]|1<<cs[2]|1<<cs[3]|1<<cs[4];

    if (s/(s&-s) == 31):
        return 2**max(cs)/norm
    if (s == 16444):
        return 2**5/norm
    
    return 0

def CountPairs(v):

    pairs = 0;
    for cc in itertools.combinations(v, 2):
        if cc[0] == cc[1]:
            pairs = pairs + 1;

    return pairs


def ListPairedCards(v):

    a = [];

    if v[4] == v[3] and v[3] > v[2]:
        a.append(v[3]);
        a.append(v[4]);

    if v[4] > v[3] and v[3] == v[2] and v[2] > v[1]:
        a.append(v[2]);
        a.append(v[3]);

    if v[3] > v[2] and v[2] == v[1] and v[1] > v[0]:
        a.append(v[1]);
        a.append(v[2]);

    if v[2] > v[1] and v[1] == v[0]:
        a.append(v[0]);
        a.append(v[1]);

    return a

def ListTripledCards(v):

    a = [];

    if v[4] == v[3] and v[3] == v[2] and v[2] > v[1]:
        a.append(v[2]);
        a.append(v[3]);
        a.append(v[4]);

    if v[4] > v[3] and v[3] == v[2] and v[2] == v[1] and v[1] > v[0]:
        a.append(v[1]);
        a.append(v[2]);
        a.append(v[3]);

    if v[3] > v[2] and v[2] == v[1] and v[1] == v[0]:
        a.append(v[0]);
        a.append(v[1]);
        a.append(v[2]);

    return a
        
def ListQuadrupledCards(v):

    a = [];

    if v[4] == v[3] and v[3] == v[2] and v[2] == v[1]:
        a.append(v[1]);
        a.append(v[2]);
        a.append(v[3]);
        a.append(v[4]);


    if v[3] == v[2] and v[2] == v[1] and v[1] == v[0]:
        a.append(v[0]);
        a.append(v[1]);
        a.append(v[2]);
        a.append(v[3]);

    return a


def Strength(cards):

    cards = Values(cards);
    if cards[0] == cards[4]:
        return 0
    p = CountPairs(cards);
    
    Straight = FindStraight(cards);

    if Straight > 0:
        return 3.25 + Straight;

    if p == 0:
        S = sum(2**cards)/norm;
    
    if p == 1 or p == 2:
        S = p;
        for c in ListPairedCards(cards):
            S = S + 2**c/norm;
        for c in cards:
            S = S + 2**c/(norm**2);

    if p == 3:
        S = 3;
        for c in ListTripledCards(cards):
            S = S + 2**c/norm;
        for c in cards:
            S = S + 2**c/(norm**2);


    if p == 4:
        S = 4;
        for c in ListTripledCards(cards):
            S = S + 2**c/norm;
        for c in ListPairedCards(cards):
            S = S + 2**c/(norm**2);

    if p == 6:
        S = 6;
        for c in ListQuadrupledCards(cards):
            S = S + 2**c/norm;
        for c in cards:
            S = S + 2**c/(norm**2);

    return S

    

X = [];
for index, cards in enumerate(Combinations):
    X.append(Strength(cards));
    if index % 1000 == 0:
        print(index)

# X =  sorted(X, key=lambda X_entry: X_entry[0]) 
    

numpy.savetxt(filename, X, fmt = '%.20f', delimiter = '', newline = '\n');

