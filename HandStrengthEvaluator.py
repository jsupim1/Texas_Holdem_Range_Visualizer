import itertools
import pandas as pd
import numpy
import operator
import time


norm = 2**20;

highranks = 'TJQKA';

global X

file = pd.read_csv(r"OffsuitStrengths.txt")
X = numpy.asarray(file);
#print(X.shape)
#print(X[0:3])
X = X.reshape((13,13,13,13,13))
#print('Read')


def Value(c):
    v = c[0];
    if v in highranks:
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

def Suit(c):
    s = c[1];
    return s

#def Suits(cards):
#    v = [];
#    for c in cards:
#        v.append(Suit(c));
#    return v

def MaxValue(cards):

    return max(Values(cards))


def FindFlush(configuration):

    suits = {'c': 0, 'd': 0, 'h': 0, 's': 0};
    for c in configuration:
        suits[Suit(c)] = suits[Suit(c)] + 1;

    M = max(suits.items(), key = operator.itemgetter(1));
    if M[1] > 4:
        return M[0];
    else:
        return 0


def FindStraight(cards):

    cs = cards;
    s = 1<<Value(cs[0])|1<<Value(cs[1])|1<<Value(cs[2])|1<<Value(cs[3])|1<<Value(cs[4])

    if (s/(s&-s) == 31):
        return 2**max(Values(cs))/norm
    if (s == 4111):
        return 2**5/norm
    
    return 0


def Strength(configuration):

    global X
    #file = pd.read_csv(r"OffsuitStrengths.txt", sep = ',')
    #X = numpy.asarray(file);
        
    conf_const = configuration;

    Flush = FindFlush(configuration);


    S = 0;

    # Check if there is a flush or a straight flush

    # Let's ignore flushes for a moment
    # Flush = 0;
    #
    
    if Flush != 0:
        configuration = [];
        for c in conf_const:
            if Suit(c) == Flush:
                configuration.append(c); # Only the suited cards are relevant, so throw away the rest

        Subsets = itertools.combinations(configuration, 5);

        IS = 0;
        for cards in Subsets:
            IS = max(IS, FindStraight(cards));
            
        if IS > 0:
            return 10 + IS
        else:
            l = len(configuration);
            v = Values(configuration)[(l-5):l];
            return 3.5 + sum(2**v)/norm

    else:
        Subsets = itertools.combinations(configuration, 5);
        
        for cards in Subsets:
            index = Values(cards);
            #print(X.shape)

            S = max(S, X[14-index[0], 14-index[1], 14-index[2], 14-index[3], 14-index[4]]);

        return S








    
