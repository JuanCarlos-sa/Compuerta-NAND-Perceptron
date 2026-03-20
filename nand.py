import random

#-------------------------MODELO--------------------------

class Perceptron:
    def __init__(self):
        # Resultado = x1 * w1 + x2 * w2 + bias
        self.w1 = random.uniform(-1,1)
        self.w2 = random.uniform(-1,1)
        self.bias = random.uniform(-1,1)
        
    def prediccion(self, x1, x2):
        # Calcular la salida de 0 o 1
        resultado = x1 * self.w1 + x2 * self.w2 + self.bias
        
        if resultado >= 0:
            return 1
        else:
            return 0
#-------------------------FIN MODELO--------------------------

#-------------------------ENTRENAMIENTO--------------------------        
def train(perceptron, tablaNAND, rango_de_aprendizaje = 0.1, generaciones = 20):
    print ("Pesos iniciales: ")
    print ("w1: ", round(perceptron.w1,2),
            "w2: ", round(perceptron.w2,2),
            "bias: ", round(perceptron.bias,2)
    )
    
    # Entrenamiento por generaciones
    for generacion in range (generaciones):
        # Recorremos la tabla NAND
        for x1, x2, y_real in tablaNAND:
            
            y_prediccion = perceptron.prediccion(x1, x2) # Realiza la operación del perceptron
            error = y_real - y_prediccion
            
            perceptron.w1 += rango_de_aprendizaje * error * x1
            perceptron.w2 += rango_de_aprendizaje * error * x2
            perceptron.bias += rango_de_aprendizaje * error
            
        print (f"Generacion {generacion+1}: "
                f"w1 = {round(perceptron.w1,2)} "
                f"w2 = {round(perceptron.w2,2)} "
                f"bias = {round(perceptron.bias,2)}"
        )
        
#-------------------------FIN ENTRENAMIENTO-------------------------- 

#-------------------------PRUEBA--------------------------           
def prueba(perceptron, tablaNAND):
    print ("\nResultados finales de la compuerta NAND:")
    
    for x1, x2, _ in tablaNAND:
        resultado = perceptron.prediccion(x1, x2)
        
        print (f"{x1} NAND {x2} = {resultado}")
        
def main ():
    # Tabla de verdad NAND
    #       0, 0 = 1
    #       0, 1 = 1
    #       1, 0 = 1
    #       1, 1 = 0
    tablaNAND = [
        (0, 0, 1),
        (0, 1, 1),
        (1, 0, 1),
        (1, 1, 0)
    ]
    
    perceptron = Perceptron()
    
    train(perceptron, tablaNAND, rango_de_aprendizaje = 0.1, generaciones = 20)
    
    prueba(perceptron, tablaNAND)
#-------------------------FIN PRUEBA--------------------------

if __name__ == "__main__":
    main()