import tkinter as tk
from tkinter import simpledialog

from PIL.BlpImagePlugin import BLP1Decoder
from mpl_toolkits.axes_grid1.axes_size import AxesY
from numpy.ma.core import append

#List for star information
StarMassL = []
StarOrbitalRadiusL = []
StarDistanceL = []
StarPair = ["A1","A2","B1","B2","C1","C2","D1"]
StarData = []

def StarCalculations (NumOfStar, D1pos):
    if 1 < NumOfStar <= 7:
        AMass = StarMassL[0]
        BMass = StarMassL[1]
        ADistance = StarDistanceL[0]
        radius = ADistance * (BMass/(AMass+BMass))
        StarData.append(radius)


def star (NumOfStar, currentStar):
    if 1 <= NumOfStar <= 7:
        if NumOfStar == 1 and currentStar == 0:
            #used to use tkinter to create a window to answer within
            ROOT = tk.Tk()
            ROOT.withdraw()
            StarMass = simpledialog.askstring(title="Star Mass of",
                                                prompt="Enter star mass:", )
            StarMassL.append(StarMass)
            StarOrbitalRadius = simpledialog.askstring(title="Star Orbital Radius",
                                                         prompt="Enter Orbital Radius:", )
            StarOrbitalRadiusL.append(StarOrbitalRadius)

        if currentStar <= 5 and NumOfStar > 1:
            #For systems with more than one star
            ROOT = tk.Tk()
            ROOT.withdraw()

            StarMass = simpledialog.askstring(title="Star Mass of",
                                                prompt="Enter star mass in order of Pairs of stars like ((A1, A2) and (B1, B2)) and (C1 and C2) and D1:", )
            StarMassL.append(StarMass)
            StarPartnerDistance = simpledialog.askstring(title="Star Distance from partner star",
                                                         prompt="Enter Distance from partner star in order of Pairs of stars like ((A1, A2) and (B1, B2)) and (C1 and C2) and D1:", )
            StarPartnerDistance.append(StarPartnerDistance)

            currentStar += 1
            star(NumOfStar, currentStar)
    if NumOfStar == 7 and currentStar == 6:
        D1posL = input("Which pair is D1 connected to: A,B,C?",)
        D1posL = D1posL.upper()
        if D1posL == "A":
            D1pos = 1
        if D1posL == "B":
            D1pos = 2
        if D1posL == "C":
            D1pos = 3
        ROOT = tk.Tk()
        ROOT.withdraw()

        StarMass = simpledialog.askstring(title="Star Mass of D1",
                                          prompt="Enter star mass of star D1:", )
        StarMassL.append(StarMass)
        StarPartnerDistance = simpledialog.askstring(title="Star Distance from centre of partner Pair",
                                                     prompt="Enter Distance from centre of partner Pair of star D1:", )
        StarPartnerDistance.append(StarPartnerDistance)
        StarCalculations(NumOfStar, D1pos)
