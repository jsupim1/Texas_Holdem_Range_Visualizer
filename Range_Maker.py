import itertools
import numpy


norm = numpy.power(2,15);

def v(card):
    if card == 'A':
        return 14
    if card == 'K':
        return 13
    if card == 'Q':
        return 12
    if card == 'J':
        return 11
    if card == 'T':
        return 10
    else:
        return int(card)

def revv(value):
    if value == 14:
        return 'A'
    if value == 13:
        return 'K'
    if value == 12:
        return 'Q'
    if value == 11:
        return 'J'
    if value == 10:
        return 'T'
    else:
        return str(value)



def MakeRange(Instructions):

# Instructions is a list of dictionaries, each dictionary
# describing certain sub-range.

# Structure of each dictionary:
# inst = {'type': (suited/unsuited/pairs), 'Low': (lowest combo), 'High': (highest combo)}
# For example:
# {'type': 'suited', 'Low': 'K9', 'High': 'KQ'}
# {'type': 'pairs', 'Low': '2', 'High': '9'}

    R = [];

    suits = {'c', 'd', 'h', 's'};
    suitpairs = list(itertools.combinations(suits, 2));
    

    for instance in Instructions:
        if instance['type'] == 'pairs':
            if 'Low' in instance.keys():
                for p in range(v(instance['Low']), v(instance['High'])+1):
                    for suitpair in suitpairs:
                        R.append([revv(p) + suitpair[0], revv(p) + suitpair[1]]);

            else:
                p = instance['Rank'];
                for suitpair in suitpairs:
                        R.append([p + suitpair[0], p + suitpair[1]])

        elif instance['type'] == 'suited':
            if 'Low' in instance.keys():
                q = instance['Low'][0];
                for p in range(v(instance['Low'][1]), v(instance['High'][1])+1):
                    for suit in suits:
                        R.append([q + suit, revv(p) + suit]);
            else:
                q = instance['Rank'][0];
                p = instance['Rank'][1];
                for suit in suits:
                    R.append([q + suit, p + suit]);

                

        elif instance['type'] == 'unsuited':
            if 'Low' in instance.keys():
                q = instance['Low'][0];
                for p in range(v(instance['Low'][1]), v(instance['High'][1])+1):
                    for suitpair in suitpairs:
                        R.append([q + suitpair[0], revv(p) + suitpair[1]]);
                        R.append([q + suitpair[1], revv(p) + suitpair[0]]);
            else:
                q = instance['Rank'][0];
                p = instance['Rank'][1];
                for suitpair in suitpairs:
                    R.append([q + suitpair[0], p + suitpair[1]]);
                    R.append([q + suitpair[1], p + suitpair[0]]);



    return R



    
