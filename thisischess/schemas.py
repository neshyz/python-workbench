

'''
    Pydantic utiliza typehints etc para los modelos de datos utiles para la persistencia y validacion de datos
    basicamente xd
'''
from pydantic import BaseModel, ConfigDict, Field


# clase FidePlayerBase hereda de BaseModel
class FidePlayerBase(BaseModel):
    
    '''
        Pydantic utiliza estas clases y typehints para validar la data en tiempo de ejecución
        Claro y despues con esta clase la voy a pasar de una a FASTAPI y me la va a rellenar
        haciamos esto en spring con los modelos era buenisimo


        No. Realmente, es mas que eso. Es puramente para persistencia, aparentemente.

        Son modelos de persistencia. Creo que voy a reiniciar el proyecto, o hacer uno de cero, para entrar en esto de lleno.
    '''
    title: str = Field(min_length=1, max_length=16)
    blitz: int = Field()
    rapid: int = Field()
    standard: int = Field()
    gender: str = Field(min_length=1, max_length=2)
    