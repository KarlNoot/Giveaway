import random

boleto_ganador = random.randint(1, 100)

class Sorteo:
    def __init__(self, premio_total,value1, value2, value3):
        self.premio_total = premio_total
        self.value1 = value1
        self.value2 = value2
        self.value3 = value3

    def adivinar_proceso(self):
        """
        Determina el premio ganado por el usuario en función de los números ingresados y el premio total.

        Args:
                premio_total (int): El monto total del premio.
                value1 (int): El primer número ingresado por el usuario.
                value2 (int): El segundo número ingresado por el usuario.
                value3 (int): El tercer número ingresado por el usuario.

        Returns:
                str: Un mensaje indicando el premio ganado por el usuario o si no ha ganado ningún premio.
        """
        if self.value1 == boleto_ganador:
            return f"Felicidades! Has ganado el premio mayor. {self.premio_total}"
        elif self.value2 == boleto_ganador:
            return f"Has ganado el segundo premio. {(self.premio_total/100)*50}"
        elif self.value3 == boleto_ganador:
            return f"Has ganado el tercer premio. {(self.premio_total/100)*10}"
        else:
            return "Lo siento, no has ganado ningún premio."