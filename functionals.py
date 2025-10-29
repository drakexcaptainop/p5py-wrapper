from .P5 import P5, pg


def ellipse( x, y, rad ):
    ctx = P5()
    pg.draw.ellipse( ctx.screen, ctx.fill, pg.Rect( 
        x-rad, y-rad, rad * 2, rad * 2
     ), rad )   

def createCanvas(width=400, height=400):
    ctx = P5()
    ctx._createCanvas( width, height )

def stroke(r, g=None, b=None):
    if g==None:
        g = b = r
    ctx = P5()
    ctx.stroke = (r, g, b)

def background(r, g, b):
    if g==None:
        g = b = r
    ctx = P5()
    ctx.background = (r, g, b) 

def fill(r, g=None, b=None):
    if g==None:
        g = b = r
    ctx = P5()
    ctx.fill = (r, g, b) 