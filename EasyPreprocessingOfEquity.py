import itertools
import numpy
import operator
import time

filename = "OffsuitStrengths.txt";

ranks = 'AKQJT98765432';
highranks = 'TJQKA';

norm = 2**20;



def Hit(Cells):

    for i in len(Cells):
        if Cells[i] != 0 and Cells[i] != 4:
            
            

    

#def PushDown(Cells):


    #for i in [7,6,5,4,3,2,1,0]:
    #    if Cells[i] == []:
    #        for j in range(i+1, 8):
    #            Cells[j-1] = Cells[j]

    #        Cells[7] = [];

    #return Cells;



B = itertools.combinations_with_replacement(range(0, 8), 4);
H = itertools.combinations_with_replacement(range(0, 8), 2);
V = itertools.combinations_with_replacement(range(0, 8), 2);

S = 0;

configurations = [];

for board, hero, villain in itertools.product(B, H, V):
    Cells = [[] for k in range(0,8)];
    for b in board:
        Cells[b].append('B');
    for h in hero:
        Cells[h].append('H');
    for v in villain:
        Cells[v].append('V');

    LEN = [len(Cells[i]) for i in range(0,8)];
    
    if max(LEN) > 4:
        continue

    configurations.append(Cells);

    S = S+1


print(S)
print(configurations[0:5])

for Cells in configurations:

    A = Hit(Cells);
    B = Between(Cells);
    
    
    
    

    
