# Purpose         : TO draw different objects by cs1graphics
# Language used   : Python 2
# Concepts Used   : cs1graphics

# ================================= PROJECT EXPLANATION ===========================================

# I create a canvas and set the background to represent the sky.
# I create a town environment that includes roads, buildings, a hotel, trees, and traffic lights.
# I create natural objects such as the sun, moon, clouds, and stars.
# I create animations for the sun rising and setting to show day and night.
# I create moving vehicles such as a truck and a school bus that travel on the road.
# I create a man character who walks to the hotel and returns back.
# I create air objects like a helicopter and birds and animate their movements.
# I create a night scene by changing the background color and turning on building lights.
# I create a day scene again by restoring colors and moving the sun back.
# Finally, I create ending text animations to display “THE END” and “THANK YOU FOR WATCHING”...
# =================================================================================================

# =============================== PSEUDO CODE =====================================

"""START PROGRAM

Import required libraries (cs1graphics, time, math)
Create a canvas and set title and background color

// Create sky objects
Create sun and define sun rising and setting animation
Create moon and define moon movement
Create clouds and place them in the sky

// Create static environment
Draw green ground area
Draw main road and road markings
Draw buildings, hotel, trees, and traffic light


// Create moving vehicles
Create truck and animate it moving across the road
Create school bus and animate it moving in opposite direction

// Create human activity
Create a man character
Animate the man walking to the hotel
Change hotel door color to show entry
Animate the man returning back

// Create air objects
Create helicopter with rotating wings and animate flight
Create birds and animate them flying across the sky

// Day to night transition
Animate sun movement
Change background color to night
Turn on building lights
Create stars and animate twinkling
Move moon across the sky

// Night to day transition
Remove stars
Change background back to day
Reset building colors
Move sun back to starting position

// Final animations
Move second truck across the road
Display "THE END" text with animation
Display "THANK YOU FOR WATCHING","INSTRACTOR NAME" and "DATE" messages

END PROGRAM"""

# =========================== LIBRARIS ================================

from cs1graphics import*
from time import sleep
canvas = Canvas(1200, 600)
canvas.setTitle("MY TOWN")
canvas.setBackgroundColor("cornflowerblue")
import math

# ====================== CREATION OF SUN =====================

Sun=Circle(30,Point(0,600))
Sun.setFillColor("yellow")
Sun.setBorderColor("yellow")
Sun.setDepth(150)
canvas.add(Sun)

# ===================== ANIMATION OF SUN =====================
def sun_rise(Sun):
    w=canvas.getWidth()
    h=canvas.getHeight()
    r=Sun.getRadius()
    x0=w/2.0
    y0=h+r
    max_x=w/2.0-r
    max_y=h
    for angle in range(155):
        rad=(angle/180.0)*math.pi
        x=x0-max_x*math.cos(rad)
        y=y0-max_y*math.sin(rad)
        Sun.moveTo(x,y)
        if angle>120:
            canvas.setBackgroundColor("orange")
        sleep(0.0305)
        
# MAKING A SUN TO RISE AGAIN IN THE MORNING        
def sun_back(Sun):
    w=canvas.getWidth()
    h=canvas.getHeight()
    r=Sun.getRadius()
    x0=w/2.0
    y0=h+r
    max_x=w/2.0-r
    max_y=h
    for angle in range(50):
        rad=(angle/180.0)*math.pi
        x=x0-max_x*math.cos(rad)
        y=y0-max_y*math.sin(rad)
        Sun.moveTo(x-100,y-120)
        sleep(0.0505)

# ============= THE GREEN AREA ====================

green_area=Rectangle(1200,300,Point(600,450))
green_area.setFillColor("darkgreen")
canvas.add(green_area)

# ===============THE MAIN ROAD ====================

road=Rectangle(12000,150,Point(0,440))
road.setFillColor("black")
canvas.add(road)

# =============== THE HOTEL STEAR =================

stear=Rectangle(150,65,Point(690,330))
stear.setFillColor("dark gray")
canvas.add(stear)
stear.setBorderWidth(3)

# ================ STEAR LINE =====================

stearline=Rectangle(10,60,Point(690,330))
stearline.setBorderWidth(5)
stearline.setBorderColor("Black")
stearline.setFillColor("Black")
canvas.add(stearline)

# ======= THE MAIN ROAD LINES AND ZEBRAS ==========

line=Rectangle(100,10,Point(60,430))
line.setFillColor("white")
line.setDepth(50)
line2=line.clone()
line2.moveTo(260,430)
line3=line2.clone()
line3.moveTo(470,430)
line4=line3.clone()
line4.moveTo(650,500)
line5=line4.clone()
line5.moveTo(1080,430)
line6=line5.clone()
line6.moveTo(650,460)
line7=line6.clone()
line7.moveTo(650,420)
line8=line7.clone()
line8.moveTo(650,380)
line9=line8.clone()
line9.moveTo(850,430)
canvas.add(line6)
canvas.add(line7)
canvas.add(line8)
canvas.add(line9)
canvas.add(line)
canvas.add(line2)
canvas.add(line3)
canvas.add(line4)
canvas.add(line5)

# ============== TRAFIC LIGHT ===============
Light=Layer()
lightpole=Rectangle(25,100,Point(900,500))
lightpole.setFillColor("brown")
lightpole.setDepth(-25)
light1=Circle(10,Point(900,450))
light1.setFillColor("green")
light1.setDepth(-25)
light2=Circle(10,Point(900,470))
light2.setDepth(-25)
light2.setFillColor("grey")
light3=Circle(10,Point(900,490))
light3.setFillColor("grey")
light3.setDepth(-25)
Light.moveTo(-102,-185)
Light.add(lightpole)
Light.add(light1)
Light.add(light2)
Light.add(light3)
canvas.add(Light)

# ============= CREATION MOON & ANIMATION ===================

moonlayer=Layer()
moon1 = Circle(25, Point(100, 50))
moon1.setFillColor("white")
moon1.setBorderWidth(0)
moon2 = Circle(25, Point(115, 40))
moon2.setFillColor("midnightblue")
moon2.setBorderWidth(0)
moonlayer.moveTo(-150,25)
moonlayer.add(moon1)
moonlayer.add(moon2)
moonlayer.setDepth(101)
canvas.add(moonlayer)

def animate_amoon():
    for i in range(300):
        moonlayer.move(2,0)
        sleep(0.001)
        
# ============================= CLOUD CREATION ==============================
cloudlayer = Layer()
topclouds = [(8, 12, 12), (10, 30, 10),(8, 45, 8),(10, 60, 10),(8, 78, 12)]
bottomclouds = [(10, 18, 20),(10, 37, 22),(10, 52, 22),(10, 72, 20)]

for r, xPos, yPos in topclouds + bottomclouds:
    cloud1 = Circle(r)
    cloud1.setFillColor("white")
    cloud1.setBorderColor("white")
    cloud1.setBorderWidth(2)
    cloud1.move(xPos, yPos)
    cloudlayer.add(cloud1)
cloudlayer.setDepth(140)
cloudlayer.scale(1.8)
cloudlayer.move(980,25)
canvas.add(cloudlayer)

# ======================== BUILDINGS ========================
buildinglayer=Layer()
biuld=Rectangle(150,350,Point(285,250))
biuld.setFillColor("tan")
biuld.setBorderColor("black")
biuld.setBorderWidth(3)
win=Square(55,Point(250,130))
win.setBorderWidth(3)
win.setBorderColor("gray")
win.setFillColor("navy")
win2=win.clone()
win2.moveTo(320,130)
win3=win.clone()
win3.moveTo(250,215)
win4=win.clone()
win4.moveTo(320,215)
win5=win.clone()
win5.moveTo(250,300)
win6=win.clone()
win6.moveTo(320,300)
win7=Rectangle(50,40,Point(320,375))
win7.setFillColor("navy")
door=Rectangle(60,80,Point(255,385))
door.setFillColor("navy")
door.setBorderColor("brown")
door.setBorderWidth(3)

B=Layer()
B.add(biuld)
B.add(win)
B.add(win2)
B.add(win3)
B.add(win4)
B.add(win5)
B.add(win6)
B.add(win7)
B.add(door)
buildinglayer.add(B)
building2=buildinglayer.clone()
buildinglayer.moveTo(650,-40)
buildinglayer.scale(0.8)
buildinglayer.setDepth(20)
buildinglayer.add(building2)
building2.moveTo(-730,0)
building2.scale(1)
canvas.add(buildinglayer)

# ======================= HOTEL BUILDING & WINDOWS =======================

h=Rectangle(300,150,Point(350,250))
h.setFillColor("tan")
h.setBorderColor("black")
h.setBorderWidth(3)

# DOOR AND WINDOWS
h1=Square(30,Point(250,200))
h1.setFillColor("white")
h1.setBorderWidth(3)
h2=h1.clone()
h2.moveTo(300,200)
h3=h1.clone()
h3.moveTo(350,200)
h4=h1.clone()
h4.moveTo(300,250)
h5=h1.clone()
h5.moveTo(350,250)
h6=h1.clone()
h6.moveTo(250,250)
h7=h1.clone()
h7.moveTo(250,300)
h8=h1.clone()
h8.moveTo(300,300)
h9=h1.clone()
h9.moveTo(350,300)

H=Layer()
H.add(h)
H.add(h1)
H.add(h2)
H.add(h3)
H.add(h4)
H.add(h5)
H.add(h6)
H.add(h7)
H.add(h8)
H.add(h9)
hh=Rectangle(100,30,Point(450,230))
hh.setFillColor("white")
hh.setBorderColor("black")
hh.setBorderWidth(3)
H.add(hh)
hd=Rectangle(50,70,Point(400,290))
hd.setFillColor("navy")
hd.setBorderColor("black")
hd.setBorderWidth(3)
H.add(hd)
hs=hd.clone()
hs.moveTo(460,290)
H.add(hs)
H.setDepth(-30)

# ====================== HOTTEL BANNER ===============================

hb=Rectangle(200,50,Point(350,150))
hb.setFillColor("deepskyblue")
hb.setBorderWidth(5)
H.add(hb)
banner=Text("SKY LIGHT HOTEL",15,Point(350,150))
H.add(banner)
H.scale(1.3)
H.moveTo(130,-123)
H.setDepth(20)
canvas.add(H)

# ========================= CREATION OF TREES ======================

Tree=Layer()
tree=Polygon(Point(250,275),Point(210,375),Point(290,375))
tree.setFillColor("green")
bark=Rectangle(10,30,Point(250,390))
bark.setFillColor("darkgoldenrod")
Tree.setDepth(50)
Tree.add(tree)
Tree.add(bark)
canvas.add(Tree)
Tree.moveTo(-80,-85)
tree1=Tree.clone()
tree1.moveTo(-160,-43)
canvas.add(tree1)
tree2=Tree.clone()
tree2.moveTo(820,-43)
canvas.add(tree2)
tree3=tree2.clone()
tree3.moveTo(745,-90)
canvas.add(tree3)

# ================================= TRUCK ===============================================
truck=Layer()
body1=Polygon (Point(100,290),Point(100,305),Point(260,305),Point(360,305),
               Point(360,255),Point(320,255),Point(320,210),Point(260,210),Point(260,290))
body1.setFillColor("red")
truck.add(body1)
load=Rectangle(140,125,Point(180,230))
load.setFillColor("blue")
loadtext=Text("LOAD",25,Point(180,230))
loadtext.setFontColor("yellow")
loadtext.setDepth(-5)
truck.add(loadtext)
truck.add(load)

# ============================ TIRES(Gomma in amharic) ==================================

tire1=Circle(14,Point(160,306))
truck.add(tire1)
tire1.setFillColor("gray")
tire2=Circle(14,Point(300,306))
truck.add(tire2)
tire2.setFillColor("gray")
ladder=Polygon(Point(102,297),Point(102,250),Point(107,250),Point(107,297))
truck.add(ladder)
ladder.setFillColor("red")
truck.scale(0.7)
truck.setDepth(2)
truck.scale(1.4)
canvas.add(truck)
truck.moveTo(-380,180)
truck2=truck.clone()
canvas.add(truck2)
truck2.scale(0.7)
truck2.moveTo(-400,270)

# ANIMATION OF TRACK
def animatea_atruck():
    for i in range(900):
        truck.move(2,0)
        sleep(0.0000006)
animatea_atruck()

# =========================== SCHOOL BUS ========================================
bus=Layer()       
b=Polygon(Point(40,40),Point(160,40),Point(160,80),
          Point(20,80),Point(20,60),Point(40,60))
b.setFillColor('yellow')
b.scale(1.8)
b.moveTo(0,270)
bus.add(b)
t1=Circle(15,Point(25,340))
t1.setFillColor('white')
bus.add(t1)
t2=Circle(15,Point(175,340))
t2.setFillColor('white')
bus.add(t2)
t=Text('school bus',20)
t.move(100,320)
bus.add(t)
bus.moveTo(1100,50)
canvas.add(bus)

# ANIMATION OF A BUS
def animate_abus():
    for i in range(1040):
        bus.move(-2,0)
animate_abus()

# =========================== A MAN GOING TO A HOTEL ============================

man=Layer()
z=Circle(5, Point(10,270))
z.setDepth(-15)
z.setFillColor("yellow")
z1=Polygon(Point(0,275),Point(20,275),Point(20,285),Point(15,285),Point(15,280),Point(15,295),
           Point(5,295),Point(5,280),Point(5,285),Point(0,285),Point(0,275))
z1.setDepth(-25)
z1.setFillColor("purple")
z2=Rectangle(5,15,Point(9,300))
z2.setFillColor("white")
z2.setDepth(-20)
z3=z2.clone()
z3.moveTo(12,300)
Z=Layer()
Z.add(z)
Z.add(z1)
Z.add(z2)
Z.add(z3)
Z.moveTo(300,100)
man.add(Z)
man.scale(1.7)
canvas.add(man)
man.moveTo(126,-20)

# =========================== HELICOPTER =====================================

helicopter=Layer()
L=Polygon(Point(125,80),Point(50,90),Point(50,80),Point(40,80),Point(40,90),
          Point(20,90),Point(20,100),Point(125,120),Point(125,80))
L.setBorderColor("black")
L.setFillColor("purple")
helicopter.add(L)

h11=Circle(40,Point(150,100))
h11.setFillColor("purple")
h11.setBorderColor("purple")
helicopter.add(h11)

h2=h11.clone()
h2.setFillColor("lightblue")
h2.moveTo(250,100)
helicopter.add(h2)

h23=Square(80,Point(200,100))
h23.setFillColor("purple")
h23.setBorderColor("purple")
helicopter.add(h23)

h4=Path(Point(160,130),Point(160,150),Point(140,150),Point(260,150),Point(240,130))
h4.setBorderWidth(5)
h4.setBorderColor("black")
helicopter.add(h4)

h5=Square(20,Point(200,50))
h5.setFillColor("black")
helicopter.add(h5)
helicopter.setDepth(-30)
canvas.add(helicopter)

# ====================== HELICOPTER WINGS ===============================

w1=Path(Point(200,50),Point(125,50))
w1.setBorderColor("black")
w1.setBorderWidth(10)
w1.setDepth(-32)
canvas.add(w1)

w2=w1.clone()
w2.rotate(90)
w2.setDepth(-32)
canvas.add(w2)

w3=w1.clone()
w3.rotate(270)
w3.setDepth(-32)
canvas.add(w3)

w4=w1.clone()
w4.flip()
w4.setDepth(-32)
canvas.add(w4)

# =================== ANIMATION OF HELICOPTER =======================

for i in range(300):
     helicopter.move(4,0)
     w1.rotate(40)
     w1.move(4,0)
     w2.rotate(40)
     w2.move(4,0)
     w3.rotate(40)
     w3.move(4,0)
     w4.rotate(40)
     w4.move(4,0)
     sleep(0.00001)
     
# ===================== TRAFIC LIGHT ON AND OF =========================

light1.setFillColor("grey")     
light3.setFillColor("red")

# ANIMATION OF A MAN TO A HOTEL
U=380
V=280
for i in range(U):
    man.move(0,-1)
    sleep(0.01)
    if i==V:
        hd.setFillColor("brown")
hd.setFillColor("navy")

# SUN AND CLOUD ANIMATION
for i in range (230):
    cloudlayer.move(1,0)
    sleep(0.0001)
sun_rise(Sun)

# ==================== THE DAY BECOME NIGHT ===================================
def nightDark():
    canvas.setBackgroundColor("midnight blue")
nightDark()

h1.setFillColor("yellow")
h3.setFillColor("yellow")
h9.setFillColor("yellow")
h6.setFillColor("yellow")
h8.setFillColor("yellow")
hb.setFillColor("yellow")
h2.setFillColor("yellow")
h5.setFillColor("yellow")
h7.setFillColor("yellow")
hs.setFillColor("yellow")
hd.setFillColor("yellow")
hh.setFillColor("yellow")

# ================================= CREATION OF STARS ==================================

stars = [Circle(2.5, Point(x, y),) for x, y in [(800,15), (880,40), (1050,15), (1110,15),(1180,30),(930,35),
                                                (1020,17),(100,15), (450,25), (500,18),
                                                (550,30),(175,22), (370,35), (400,15)]]
for s in stars: s.setFillColor('white'), canvas.add(s),s.setBorderWidth(0)

for _ in range(20):
    for s in stars: s.scale(1.5)
    sleep(0.2)
    for s in stars: s.scale(1/1.5)
    sleep(0.2)

# CALLIN OF A MOON TO RISE IN NIGHT
animate_amoon()

# =============================== THE NIGHT BECOME A DAY =================================

for s in stars: s.setFillColor("cornflowerblue")
canvas.setBackgroundColor("cornflowerblue")
win.setFillColor("navy")
h1.setFillColor("white")
h3.setFillColor("white")
h9.setFillColor("white")
h6.setFillColor("white")
h8.setFillColor("white")
hb.setFillColor("deepskyblue")
h2.setFillColor("white")
h5.setFillColor("white")
h7.setFillColor("white")
hs.setFillColor("navy")
hd.setFillColor("navy")
hh.setFillColor("white")

# ===================== CALLING OF SUN TO RISE IN MORNING & CLOUD BACK =========================
sun_back(Sun)
for i in range (220):
    cloudlayer.move(-1,0)
    sleep(0.00000000001)

# =================================== CREATION OF BIRDS =======================================

bird1=Path(Point(250, 85), Point(270, 70), Point(280, 80), Point(290, 70), Point(310, 85))
bird1.setBorderWidth(5)
bird1.setBorderColor("black")
bird1.setDepth(100)
bird1.moveTo(1200, 30)
canvas.add(bird1)

bird2=Path(Point(250, 85), Point(270, 70), Point(280, 80), Point(290, 70), Point(310, 85))
bird2.setBorderWidth(5)
bird2.setBorderColor("black")
bird2.setDepth(100)
bird2.moveTo(1160, 80)
canvas.add(bird2)

bird3=Path(Point(250, 85), Point(270, 70), Point(280, 80), Point(290, 70), Point(310, 85))
bird3.setBorderWidth(5)
bird3.setBorderColor("black")
bird3.setDepth(100)
bird3.moveTo(1140, 30)
canvas.add(bird3)

bird4=Path(Point(250, 85), Point(270, 70), Point(280, 80), Point(290, 70), Point(310, 85))
bird4.setBorderWidth(5)
bird4.setBorderColor("black")
bird4.setDepth(100)
bird4.moveTo(1120, 80)
canvas.add(bird4)

bird5=Path(Point(250, 85), Point(270, 70), Point(280, 80), Point(290, 70), Point(310, 85))
bird5.setBorderWidth(5)
bird5.setBorderColor("black")
bird5.setDepth(100)
bird5.moveTo(1100, 70)
canvas.add(bird5)

bird6=Path(Point(250, 85), Point(270, 70), Point(280, 80), Point(290, 70), Point(310, 85))
bird6.setBorderWidth(5)
bird6.setBorderColor("black")
bird6.setDepth(100)
bird6.moveTo(1190, 60)
canvas.add(bird6)

# ============================ ANIMATION OF BIRDS =============================

def animate_birds():
    for i in range (45):
        bird1.flip(90)
        bird2.flip(90)
        bird3.flip(90)
        bird4.flip(90)
        bird5.flip(90)
        bird6.flip(90)
        bird1.move(-40,0)
        bird2.move(-37,0)
        bird3.move(-40,0)
        bird4.move(-37,0)
        bird5.move(-40,0)
        bird6.move(-37,0)
        bird1.scale(0.95)
        bird2.scale(0.95)
        bird3.scale(0.95)
        bird4.scale(0.95)
        bird5.scale(0.95)
        bird6.scale(0.95)
        sleep (0.15)
animate_birds()

# ANIMATION OF A MAN OUT OF A HOTEL

X=0
Y=50
Z=380
for i in range(Z):
    man.move(0,1)
    sleep(0.0001)
    if X==0:
        hd.setFillColor("brown")
    elif Y==50:
        hd.setFillColor("navy")    
hd.setFillColor("navy")

# TRAFIC RED LIGHT ON
light3.setFillColor("gray")
light1.setFillColor("green")

# ANIMATION OF A TRUCK-2
def animate_atruck2():
    for i in range(900):
        truck2.move(2,0)
        sleep(0.0000006)
animate_atruck2()

# ============================= CLOSING TEXTS ===============================

end=Text("THE END",90,Point(600,700))
end.setFontColor("red")
canvas.add(end)
end.setDepth(-500)
def endtext():
    for i in range(150):
        end.move(0,-3.5)
endtext()

# ======================== FARE WELL TEXT ======================================

thank=Layer()
than=Text('THANK YOU',45,Point(-500,300))
than.setFontColor("white")
thank.add(than)
fo=Text('FOR',40,Point(600,-300))
fo.setFontColor("yellow")
thank.add(fo)
watch=Text('WATCHING',45,Point(1510,410))
watch.setFontColor("purple")
thank.add(watch)

# ======================== INSTRACTOR NAME ======================================
submitedTo=Text('Submited to Instr.Yared Daba',27,Point(1500,500))
submitedTo.setFontColor("green")
thank.add(submitedTo)

# ======================== DATE TEXT===========================================

Date=Text('JANUARY 2026 G.C ',25,Point(-10,540))
Date.setFontColor("white")
thank.add(Date)
canvas.add(thank)

for i in range(290):
     than.move(2.7,0)
     watch.move(-2.1,0)
     fo.move(0,2.2)
     submitedTo.move(-1.8,0)
     Date.move(3.2,0)
thank.setDepth(-1000)
# =============================== THE END ==================================
