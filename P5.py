import pygame as pg
import sys


class P5:
    _instance: 'P5' = None
    def __init__(self):
        self.screen: pg.Surface = None 
        self.globalVars = {
            'key': 0,
            'ellipse': 0,
        }
        self.stroke = (255, 0, 0)
        self.fill = (255, 0, 0)
        self.background = (0, 0, 0)
        
    def __new__(cls, *_, **__):
        if cls._instance == None:
            cls._instance = object.__new__( cls )
            cls.__init__( cls._instance )
            cls.__init__ = lambda *_, **__: None
        return cls._instance
    
    def _createCanvas(self, width, height):
        self.screen = pg.display.set_mode( (width, height) )

    def _loop(self, draw, setup):
        setup(  )
        running = True
        while running:
            for event in pg.event.get():    
                if event.type == pg.KEYDOWN:
                    self.globalVars['key'] = event.key
                    print(event.key)
            self.screen.fill( self.background )
            draw(  )
            pg.display.flip()

        pg.quit()



    
