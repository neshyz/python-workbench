from classes.movement_behaviour import *

class ChessPiece:
    # Funciones, constructores, variables, pueden y por defecto tienen tipado dinamico, pero se recomienda fortalecer el tipado
    # especificandolo e incluso las herramientas IDE te ayudan dando error si no lo haces.
    # Me parece estupido que un lenguaje o entorno de desarrollo tenga por defecto funcionar mal,
    # y que sea trabajo del dev solucionarlo.
    # Mi principal queja es que al escribir en python siento que esta diseñado para que un cerebro tiktok
    # no se pierda, es tan alto nivel que no puedo ni oler algo tan basico como no sé, una cadena de texto,
    # esta todo tan abstraído que no se ni que estoy programando en realidad

    def __init__(self, name: str, movement: MovementBehaviour):

        # no entiendo por qué, y para mi no tiene sentido y es abstracción hasta el absurdo,
        # se define la propiedad de una clase dentro del mismo constructor, nunca lo vi y
        # no se, algo tan simple como primero definir tus propiedades y despues asignarlas cuando
        # se te da la gana, pero no, en python quieren que el codigo sea mas corto, porque
        # de alguna manera piensan que codigo corto es codigo mejor?
        self.name = name
        self.movement = movement


    def show_chess_movements(self):
        print(f"tu {self.name} se mueve:\n\
            {self.movement.forw_ang} {self.movement.forw} {self.movement.forw_ang}\n\
            {self.movement.left} X {self.movement.right}\n\
            {self.movement.backw_ang} {self.movement.backw} {self.movement.backw_ang}"
        )