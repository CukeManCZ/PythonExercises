
import math
from PIL import Image, ImageDraw
from PIL import ImageFont


""" This file contains base class for Huddle up / Tucnaci game for ALP 2026/27
    Do not modify this file. Write your functions to player.py
"""    


class Player:
    def __init__(self, studentName, myColor):
        self.board = {}    #dict of board, use self.board[p][q] to acess cell (p,q)
        self.studentTag = "PinguinGeek"  
        self.studentName = studentName
        self.tournament = 0   #filled by Brute, if True, player is run in tournament mode
        self.myColor = myColor #-1 or 1
        self.floe = []
        self.tunnels = []


        #internal variables used for drawing and working with board
        # DejaVuSans ships with Linux; on Windows fall back to Arial, then Pillow's built-in font
        self._font = None
        for fontName in ("DejaVuSans.ttf", "arial.ttf"):
            try:
                self._font = ImageFont.truetype(fontName, 20)
                break
            except OSError:
                pass
        if self._font is None:
            self._font = ImageFont.load_default()
        self._size = 15   #int, for computing size of board

        self._images = {}

        self._images[1] =  Image.open("images/penguinSmallBlue.png").resize((70,70))
        self._images[2] =  Image.open("images/penguinBigBlue.png").resize((70,70))
        self._images[-1] =  Image.open("images/penguinSmallRed.png").resize((70,70))
        self._images[-2] =  Image.open("images/penguinBigRed.png").resize((70,70))

        #create empty board as a dictionary, 61 cells in hexagonal huddle-up shape
        for p in range(-self._size,self._size):
            for q in range(-self._size, self._size):
                if self.distance(0,0,p,q) <= 4:
                    if not p in self.board:
                        self.board[p] = {}
                    self.board[p][q] = 0

        #this is for visualization and to synchronize colors between png/js
        self._colors = {}
        self._colors[0] = "#ffffff" #white
        self._colors["grey"] = "#eaebed"
        self._colors[1] = "#791e94"
        self._colors[2] = "#791e94"
        self._colors[-1] = "#de6449"
        self._colors[-2] = "#de6449"
        self._colors["tunnel"] = "#B2E4EC"
        self._colors["floe"] = "#a3bac3"

    def inBoard(self,p,q):
        """ return True if (p,q) is valid coordinate """
        if not p in self.board:
            return False
        if not q in self.board[p]:
            return False
        return True

    def saveImage(self, filename, colorCells = {}, colorLines = []):
        """ draw actual board to png. Empty cells are white, -1 = red, 1 = green, other values according to
            this list 
            -1 red, 0 = white, 1 = green 
            colorCells is dict of coordinates and colors, e.g.
            colorCells[(3,4)] = #RRGGBB #will use color #RRGGBB to highlight cell (3,4)
            colorLines is list of extra lines to be drawn in format
            colorLines = [ line1, line2 ,.... ], where each line is [#RRGGBB, p1, q1, p2,q2] - will draw line from cell (p1,q1) to cell (p2,q2)
        """
        def figure2image(figure):
            if abs(figure) == 1 or abs(figure) ==2:
                return self._images[figure]

        def pq2hexa(p,q):
            cx = cellRadius*(math.sqrt(3)*p + math.sqrt(3)/2*q) + cellRadius + width/2
            cy = cellRadius*(0*p + 3/2*q) + cellRadius + height / 2

            pts = []
            for a in [30,90,150,210,270,330]:
                nx = cx + cellRadius * math.cos(a*math.pi/180)
                ny = cy + cellRadius * math.sin(a*math.pi/180)
                pts.append(nx)
                pts.append(ny)
            return cx,cy, pts

        cellRadius = 50
        cellWidth = int(cellRadius*(3**0.5))
        cellHeight = 2*cellRadius

        #width = cellWidth*self.size # + cellRadius*1
        #        height = cellHeight*self.size

        width = cellWidth*(self._size//2 + 4)
        height = cellHeight*(self._size//2 + 1)

        img = Image.new('RGB',(width,height),"white")

        draw = ImageDraw.Draw(img)

        lineColor = (50,50,50)
        
        for p in self.board:
            for q in self.board[p]:
                figure = self.board[p][q]
                cx,cy, pts = pq2hexa(p,q)
                color = self._colors[0] #white is defaut
                if (p,q) in self.tunnels or [p,q] in self.tunnels:
                    color = self._colors["tunnel"]
                if (p,q) in self.floe or [p,q] in self.floe:
                    color = self._colors["floe"]
                if (p,q) in colorCells:
                    color = colorCells[(p,q)]

                draw.polygon(pts,fill=color)

                pts.append(pts[0])
                pts.append(pts[1])
                draw.line(pts,fill="black", width=1)
                draw.text([cx-3,cy-3], "{} {}".format(p,q), fill="black", anchor="mm", font = self._font)
                if not self.isEmpty(p,q, self.board):
                    impaste = figure2image(figure)
                    w,h = impaste.size
                    icx = int(cx - w/2)
                    icy = int(cy - h/2)
                    if impaste != None:
                        img.paste(impaste, (int(icx),int(icy)), impaste )
        for line in colorLines:
            color, p1, q1, p2, q2 = line
            cx1,cy1, _ = pq2hexa(p1,q1)
            cx2,cy2, _ = pq2hexa(p2,q2)
            draw.line([cx1,cy1,cx2,cy2], fill=color, width=2)
        img.save(filename)

    def print(self, board):
        for p in board:
            for q in board[p]:
                value =board[p][q]
                if value == "":
                    value = ".."
                print(value, end="  ")
            print()


    def isEmpty(self,p,q, board):
        """ return true if cell (p,q) is empty. We assume that 0 is there """
        return board[p][q] == 0


    def distance(self,p1,q1,p2,q2):
        """ return distance between two cells (p1,q1) and (p2,q2)  """
        def a2c(p,q):
            x = p
            z = q
            y = -x -z
            return x,y,z
        x1,y1,z1 = a2c(p1,q1)
        x2,y2,z2 = a2c(p2,q2)
        dist = (  abs(x1-x2) + abs(y1-y2) + abs(z1-z2) ) // 2
        return dist



