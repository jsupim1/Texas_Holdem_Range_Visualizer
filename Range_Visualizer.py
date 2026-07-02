# Import stuff here
import tkinter as tk
import Range_Explorer as RExp

import HandStrengthEvaluator as FE
import itertools
import pandas as pd
import numpy as np
import operator
import Range_Maker

from colors import rgb, hex
import time

    
# Create new instance of TK and initialize the GUI window
win = tk.Tk()
win.geometry("1000x600");

win.title('EquitiesVsRange')
global colors
global CursorColor
global LastObject
CursorColor = "white";
LastObject = []; 


ranks = 'AKQJT98765432';

width = 30;
height = 36;
gap = 5;

class Table:

    def __init__(self, X, Y):

        self.can = tk.Canvas(win, width = 400, height = 480);
        
        # Drawing a table of hole cards
        for i in range(0,13):
            for j in range(0,13):
                if j < i:
                    t = ranks[j] + ranks[i] + 's';
                    t2 = t;
                if j == i:
                    t = ranks[i] + 'p';
                    t2 = str(ranks[i]) + str(ranks[i]);
                if i < j:
                    t = ranks[i] + ranks[j] + 'o';
                    t2 = t;

            
                self.can.create_rectangle(gap/2 + width*i, gap/2 + height*j,
                                     -gap/2+ width*(i+1), -gap/2 + height*(j+1),
                                    fill = "white", tags = (t, 'white'));
                self.can.create_text(gap/2 + width*(i+2/5), gap/2 + height*(j+1/3),
                                   text = t2, font = ("Times", 8));
                #tk.Label(can, text = 'A', bg = '').place(x = gap/2 + width*i,
                                            #y = gap/2 + height*j);
            
        self.can.bind('<Button-1>', self.Message);   # Click
        self.can.bind('<B1-Motion>', self.Message2); # Move

        self.can.place(x = X, y = Y)

        

    def Message(self, event):
        x = self.can.canvasx(event.x);
        y = self.can.canvasx(event.y);
        self.ActivateOnClick(x,y);
        #print("Clicked at (" + str(x) + ", " + str(y) + ").");

    def Message2(self, event):
        x = self.can.canvasx(event.x);
        y = self.can.canvasx(event.y);
        self.Activate(x,y);
        #print("Moved at (" + str(x) + ", " + str(y) + ").");


    def ActivateOnClick(self, x,y):

        c = self.can;

        global CursorColor
        global LastObject
        try:
            CurrentObject = c.find_overlapping(x,y, x,y)[0];
        except:
            return 0
        
        LastObject = CurrentObject;
        
        if "white" in c.gettags(CurrentObject):
            c.itemconfig(CurrentObject, fill = "blue");
            t = c.gettags(CurrentObject)[0];
            print(t);
            c.addtag("blue", "withtag", t);
            c.dtag(CurrentObject, "white");
            CursorColor = "blue";
        else:
            c.itemconfig(CurrentObject, fill = "white");
            t = c.gettags(CurrentObject)[0];
            print(t);
            c.addtag("white", "withtag", t);
            c.dtag(CurrentObject, "blue");
            CursorColor = "white";

    def Activate(self, x,y):

        c = self.can;

        global CursorColor
        global LastObject
        try:
            CurrentObject = c.find_overlapping(x,y, x,y)[0];
        except:
            return 0

        if LastObject != CurrentObject:
            LastObject = CurrentObject;
            if "white" in c.gettags(CurrentObject) and CursorColor == "blue":
                c.itemconfig(CurrentObject, fill = "blue");
                t = c.gettags(CurrentObject)[0];
                print(t);
                c.addtag("blue", "withtag", t);
                c.dtag(CurrentObject, "white");
            if "blue" in c.gettags(CurrentObject) and CursorColor == "white":
                c.itemconfig(CurrentObject, fill = "white");
                t = c.gettags(CurrentObject)[0];
                print(t);
                c.addtag("white", "withtag", t);
                c.dtag(CurrentObject, "blue");

def SelectedRange(table):
    Range = table.can.find_withtag("blue");
    Result = [];
    for cards in Range:
        t = table.can.gettags(cards)[0];
        Result.append(t);

    return Result
  
def Compute():

    exec_start = time.time();

    b2 = b.get();
    L = int(len(b2)/3)+1;
    
    board = [];
    for i in range(0, L):
        board.append(b2[3*i: 3*i+2]);

    print(board);

    player.can.delete("result");

    for swap in [0,1]:

        
        OppRange = SelectedRange(opponent);
        PlayerRange = SelectedRange(player);
        if swap:
            hold = OppRange
            OppRange = PlayerRange
            PlayerRange = hold
        #print(PlayerRange)
        
            
        
        Instructions = [];
        for cards in OppRange:
            if cards[1] == 'p':
                Instructions.append({'type': 'pairs', 'Rank': cards[0]});
            
            elif cards[2] == 's':
                Instructions.append({'type': 'suited', 'Rank': cards[0:2]});

            elif cards[2] == 'o':
                Instructions.append({'type': 'unsuited', 'Rank': cards[0:2]});



        OppRange = Range_Maker.MakeRange(Instructions);

        PlayerRanges = [];
        t = [];
        i = [];
        j = [];

        for cards in PlayerRange:
            Instructions = [];
            if cards[1] == 'p':
                Instructions.append({'type': 'pairs', 'Rank': cards[0]});
                t.append(cards[0] + cards[0]);
                i.append(ranks.index(cards[0]));
                j.append(ranks.index(cards[0]));
            elif cards[2] == 'o':
                Instructions.append({'type': 'unsuited', 'Rank': cards[0:2]});
                t.append(cards[0:2] + 'o');
                i.append(ranks.index(cards[0]));
                j.append(ranks.index(cards[1]));
            elif cards[2] == 's':
                Instructions.append({'type': 'suited', 'Rank': cards[0:2]});
                t.append(cards[0:2] + 's');
                i.append(ranks.index(cards[1]));
                j.append(ranks.index(cards[0]));


            PlayerRanges.append(Range_Maker.MakeRange(Instructions));


        # We treat the player range as a collection of ranges and compute
        # the equity for each sub-range separately
        e = RExp.ComputeEquity(PlayerRanges, OppRange, board);
        #print(e);

        if swap == 0:
            active_player = player
        else:
            active_player = opponent

        for it in range(0, len(PlayerRanges)):

            c = PlayerRange[it];
            Equity = (0.5*e[it][0] + e[it][1]);
            print(c)
            print(Equity)
        
            color = '#' + str(rgb(min(255, int(2*255*(1-Equity))),
                              min(255, int(2*255*Equity)), 0).hex)
            x = gap/2 + width*(i[it]+2/5);
            y = gap/2 + height*(j[it]+2/3);
            Obj = active_player.can.find_overlapping(x,y, x,y)[0]

            active_player.can.create_text(x, y,
                           text = str(100*Equity)[0:4], font = ("Times", 7), tag = "result");
            active_player.can.itemconfig(Obj, fill = color);
        
        exec_finish = time.time();
        #print(exec_time);
        print(exec_finish - exec_start);
    
    
def Reset():
    global player
    global opponent
    print(SelectedRange(player))
    player.can.delete("all");
    opponent.can.delete("all");
    player = Table(0,0)
    opponent = Table(500, 0)
    

global player
global opponent
player = Table(0,0)
opponent = Table(500, 0)

tk.Button(win, text = "Compute", command = Compute).place(x = 160, y = 510);
tk.Button(win, text = "Reset", command = Reset).place(x = 240, y = 510);

b = tk.Entry(win);
b.place(x = 200, y = 540);



#cantext.place(x=0, y=0);

win.mainloop()
