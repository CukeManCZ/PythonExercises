"""
This is template file for Huddle up player
Modify this file as you wish, write your functions here
 
Write all testing functionaliy under __name__ == "__main__ " (see end of the file)
Note that class Player must be defined in this file
"""
 
import huddle as Base
import random
 
SMALLPINGUIN = 1
BIGPINGUIN = 2
 
 
class Player(Base.Player):
    def __init__(self, name, myColor):
        Base.Player.__init__(self, name, myColor)
 
    def placeRival(self, p, q, figure):
        """ p,q,: integers, where last figure was placed. figure is one of -1,-2, 1 or 2 
            this method determines which of oponents figure is not in the board yet, and place it
            return: p,q, figure
            if figure == 0: than you are the first player on move, so no figures are on the board yet
        """
 
        """ FOR TEACHERS: show how to enumerate all cells in the board, count how many figures has oponent and place one of figure to board """
        print("!!!", p,q, figure)
        if figure != 0: #somebody put a figure on the board before me
            self.board[p][q] = figure #I must update my board
 
        # go through all cells (p,q) on the board
        countOponentSmall = 0
        countOponentBig = 0
 
        freeCells = []
        for p in self.board:
            for q in self.board[p]:
                if self.board[p][q] == -self.myColor*SMALLPINGUIN:  #note that it's negative!!
                    countOponentSmall += 1
                elif self.board[p][q] == -self.myColor*BIGPINGUIN:
                    countOponentBig  += 1
                elif self.board[p][q] == 0 and not [p,q] in self.tunnels:
                    freeCells.append([p,q])
        print(self.studentName, self.myColor, "Oponent has", countOponentSmall, "small and", countOponentBig, "penguins. Free is ", len(freeCells), "cells")
 
        #oponent must have three small and three big pinguins
        if countOponentSmall < 3:  
            #let's place some small figure
            #ideally select free cell based on some heuristic
            #we 'use random one'
            freeCell = random.sample(freeCells,1)[0]    
            p,q = freeCell
            figure = -self.myColor*SMALLPINGUIN
        if countOponentBig < 3:
            #similar as above
            freeCell = random.sample(freeCells,1)[0]
            p,q = freeCell
            figure = -self.myColor*BIGPINGUIN
 
        #we have to write to our own board!!!
        self.board[p][q] = figure
        return p,q,figure
 
    def play(self, oldp, oldq, newp, newq):
        """ 
            input parameters says that a figure was moved from cell (oldp, oldq) to cell (newp, newq), where
            oldCell = [oldp,oldq], newCell = [newp,newq] 
            therefore from self.board[oldp][oldq] to self.board[newp][newq]
 
            this function computes a valid move of my figures (my figures have same sign as self.myColor)
            return [oldp,oldq], [newp, newq] 
        """
 
        # first we have to update our board based on oponent move
        if oldp != None:
            self.board[oldp][oldq], self.board[newp][newq] = self.board[newp][newq], self.board[oldp][oldq]
 
 
        # randomly move my random figure
 
        # find out all my figures and store their cells
        myFigures = []
        for p in self.board:
            for q in self.board[p]:
                if self.board[p][q] * self.myColor > 0:  #this my figure
                    myFigures.append( [p,q] )
 
 
        for _ in range(20): # this is wrong, but just for demonstration..
 
            p,q = random.sample(myFigures,1)[0]  #p,q is where some of my fiugres is
            #test random neighbors of p,q
            dirs = [-1,0,1]
            deltaP = random.sample(dirs,1)[0]
            deltaQ = random.sample(dirs,1)[0]
            newP = p + deltaP
            newQ = q + deltaQ
            if self.inBoard(newP, newQ) and self.board[newP][newQ] == 0:
                #my move is from (p,q) to (newP, newQ):
                figure = self.board[p][q]
                self.board[p][q] = 0  #after move, the cell is empty
                self.board[newP][newQ] = figure
                return p,q, newP, newQ
 
        return 0,0,0,0 #dummy return that will not do anything i the game
 
def testGame():
 
    """ this is simple two-game loop """
 
    p1 = Player("expert", -1 ) 
    p2 = Player("pinguin", 1)  
 
    FLOE = [[-4, 0], [-4, 2], [-3, -1], [-3, 2], [-2, -2], [-2, 2], [-2, 4], [-1, 4], [0, 1], [0, 4], [1, 0], [2, -4], [2, -2], [2, -1], [2, 1], [2, 2], [3, -4], [3, 0], [4, -4], [4, -1]]
    TUNNELS =  [ [-3, 3], [-1, 2], [-2, -1], [0, 3], [0, -2], [-2, 1], [1, 1] ]
 
    p1.floe = FLOE
    p1.tunnels = TUNNELS
    p2.floe = FLOE
    p2.tunnels = TUNNELS
 
    p1.saveImage("game-empty.png")
 
    lastP, lastQ, lastF = 0,0,0
    for i in range(12+1):
        print(lastP, lastQ, lastF)
        lastP, lastQ, lastF = p1.placeRival(lastP, lastQ, lastF)
        p1.saveImage(f"game1-{i:02d}.png")
        p1, p2 = p2, p1
 
    maxIter = 10
    oldp = None
    oldq = None
    newp = None
    newq = None
    for i in range(maxIter):
        oldp, oldq, newp, newq = p1.play(oldp, oldq, newp, newq)
        lines = [ ["#ff00f1", oldp, oldq, newp, newq ] ]
        imgName = f"game2-{i:03d}.png"
        p1.saveImage(imgName, colorLines = lines)
        p1, p2 = p2, p1
 
 
if __name__ == "__main__":
    testGame()