from classes.pawn import *




# Podemos asegurarnos de que pawn sea Pawn
pawn: Pawn = Pawn()
# Sin embargo, estamos de acuerdo en que queda raro?

#  Pawn = Pawn()

pawn.show_chess_movements()


# y lo peor es que pawn todavía puede teoricamente ser un integer
pawn = 1
# esto dara error en el IDE, pero no en ejecucion

# al usar type hinting este metodo (is_integer) ya no funciona por algun motivo?  me da error:
#  "Type of "is_integer" is unknown"
# o sea de funcionar funciona pero el IDE llora y no queremos que llore
# todo se soluciona no haciendo estas idioteces y listo, usar type hints como corresponde
if(pawn.is_integer()):
    print("ahora soy un integer!!!")
else:
    print(f"no soy un integer soy un {pawn.__class__}")