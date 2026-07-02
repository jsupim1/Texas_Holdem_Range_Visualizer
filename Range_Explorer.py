import os
##os.chdir('D:\Kuba\Poker\Program')


import HandStrengthEvaluator as FE
import itertools
import pandas as pd
import numpy
import operator
import Range_Maker
import time

Deck = ['Ac', 'Ad', 'Ah', 'As', 'Kc', 'Kd', 'Kh', 'Ks', 'Qc', 'Qd', 'Qh', 'Qs',
        'Jc', 'Jd', 'Jh', 'Js','Tc', 'Td', 'Th', 'Ts','9c', '9d', '9h', '9s',
        '8c', '8d', '8h', '8s','7c', '7d', '7h', '7s','6c', '6d', '6h', '6s',
        '5c', '5d', '5h', '5s','4c', '4d', '4h', '4s','3c', '3d', '3h', '3s',
        '2c', '2d', '2h', '2s'];


#def Strengths(Range1, Range2):



# Here we are going to compute equity for each (type of)
# holding in Range 1 separately.
# def ComputeEquityHandByHand(Range1, Range2, board):


def CleanUp(Range, board):
    Range1New = [];
    for HoleCards in Range:
        commoncards = set(HoleCards).intersection(set(board));
        if len(commoncards) == 0:
            Range1New.append(HoleCards);

    return Range1New;


def ComputeEquity(PlayerRanges, OppRange, board):
    

    #################################################
    # From both ranges, remove those holdings that already
    # intersect the board and are therefore impossible

    for Range in PlayerRanges:
        Range = CleanUp(Range, board);

    OppRange = CleanUp(OppRange, board);

    ##################################################
    # Remove board cards from the deck

    for card in board:
        if card in Deck:
            Deck.remove(card);
    ##################################################
            

    Hands_won = [0 for i in range(0, len(PlayerRanges))];
    Hands_split = [0 for i in range(0, len(PlayerRanges))];
    Hands_lost = [0 for i in range(0, len(PlayerRanges))];

    for runout in itertools.combinations(Deck, 5 - len(board)):

        #print(runout);
        
        PlayerRangesRiver = [];
        OppRangeRiver = [];

        for Range in PlayerRanges:
            PlayerRangesRiver.append(CleanUp(Range, runout));

        OppRangeRiver = CleanUp(OppRange, runout);
  
        #print(OppRangeRiver)
        Strengths = {};

        runout = list(runout)

    # Save all strengths of the player's and the opponent's hands that will occur
        for HoleCards in OppRangeRiver:
            Strengths[HoleCards[0]+HoleCards[1]] = FE.Strength(HoleCards+board+runout);
        for Range in PlayerRangesRiver:
            for HoleCards in Range:
                Strengths[HoleCards[0]+HoleCards[1]] = FE.Strength(HoleCards+board+runout);


        it = 0;
        
        for Range in PlayerRangesRiver:

            #print(Range);
            
            RangesMergedRiver = list(itertools.product(Range, OppRangeRiver));
            RangesMergedRiverNew = [];

            for Deal in RangesMergedRiver: # Remove deals in which holdings intersect with one another

                commoncards = set(Deal[0]).intersection(set(Deal[1]));
                if len(commoncards) == 0:
                    RangesMergedRiverNew.append(Deal);

            RangesMergedRiver = RangesMergedRiverNew;

            #print(RangesMergedRiver)
        
            for Deal in RangesMergedRiver:

                HC1 = Deal[0][0] + Deal[0][1];
                HC2 = Deal[1][0] + Deal[1][1];
        
                S1 = Strengths[HC1];
                S2 = Strengths[HC2];

        

                if S1 > S2:
                    Hands_won[it] = Hands_won[it] + 1;
                    #print(HC1, HC2, runout)
                if S1 < S2:
                    Hands_lost[it] = Hands_lost[it] + 1;
                if S1 == S2:
                    Hands_split[it] = Hands_split[it] + 1;

            it += 1;



    return [[Hands_split[it]/(Hands_won[it]+Hands_split[it] + Hands_lost[it]),
            Hands_won[it]/(Hands_won[it]+Hands_split[it] + Hands_lost[it])] for it in range(0, len(PlayerRanges))]


