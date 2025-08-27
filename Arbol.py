# El conteo en cada poligono del arbol siempre va a iniciar desde 1
class Nodo:
    def __init__(self, estructura, nnodos, NodoConexion):
        self.Estructura = estructura  # Identificador del nodo
        self.Nnodos = nnodos         # Dato numérico asociado al nodo(numero de nodos de la estructura)
        self.padre = None            # Apuntador al nodo padre
        self.hijos = []              # Lista de nodos hijos
        self.datos_recibidos = []    # Lista para almacenar datos recibidos de los hijos
        self.NodoConexion = NodoConexion

    def agregar_hijo(self, hijo):
        hijo.padre = self
        self.hijos.append(hijo)

    def recibir_datos(self, datos):
        """Método para recibir datos de un hijo."""
        self.datos_recibidos.append(datos)
        print(f"Poligono {self.Estructura} recibió datos {datos} de un hijo.")

    def imprimir_datos_recibidos(self):
        """Imprime todos los datos recibidos por este nodo."""
        print(f"Poligono {self.Estructura} ha recibido los siguientes datos: {self.datos_recibidos}")

    def ordenar_y_combinar(self):
        """Ordena los datos por el tercer valor de cada tupla y combina si hay repetidos."""
        if not self.datos_recibidos:
            return []

        # Ordenar por el tercer valor (de mayor a menor)
        datos_ordenados = sorted(self.datos_recibidos, key=lambda x: x[2], reverse=False)

        # Combinar valores si el tercer número es el mismo
        datos_finales = []
        i = 0
        while i < len(datos_ordenados):
            actual = list(datos_ordenados[i])  
            j = i + 1

            while j < len(datos_ordenados) and datos_ordenados[j][2] == actual[2]:
                actual[0] *= datos_ordenados[j][0]  
                actual[1] *= datos_ordenados[j][1]  
                j += 1  

            datos_finales.append(tuple(actual))  
            i = j  

        return datos_finales

    def CalculaAlphaBeta(self):
        Nnodos = self.Nnodos
        Alpha = 1
        Beta = 1

        AlphaC = 0
        BetaC = 1

        for x in range(self.Nnodos-1):
            #print("Va a imprimir este mensaje por cada nodo en la estructura")
            # Calculo para la linea principal
            Aux = Alpha
            Alpha = Alpha + Beta
            Beta  = Aux
            #print(Alpha ," , ",Beta)

            # Calculo para el ciclo
            AuxC = AlphaC
            AlphaC = AlphaC + BetaC
            BetaC  = AuxC

        SumaAlphaBeta = Alpha + Beta
        NewAlpha = SumaAlphaBeta - BetaC
        Beta = Alpha
        Alpha = NewAlpha

        return Alpha, Beta

    def CalculaAlphaBetaConConexion(self):
        Nnodos = self.Nnodos
        Alpha = 1
        Beta = 1

        AlphaC = 0
        BetaC = 1

        #Ahora debo de ordenar los datos de acuerdo a su nodo
        resultado = self.ordenar_y_combinar()
        #print(f"Datos combinados y ordenados para Poligono {self.Estructura}: {resultado}")
        
        #print("el nodo al que se conecta es:  ",resultado[0][2])
        #print("El tamano de resultado es: ", len(resultado)-1)
        '''Necesito una varible que me vaya recorriendo resultado para poder ir calculando'''
        Auxiliar = 0
        ''' Este for lo que hace es recorrer el poligono por cada uno de sus nodos'''
        for i in range(1,Nnodos+1):
            if(i==resultado[Auxiliar][2]):
                # Calculo para la linea principal
                Aux = Alpha
                Alpha = Alpha + Beta
                Beta  = Aux

                # Calculo para el ciclo
                AuxC = AlphaC
                AlphaC = AlphaC + BetaC
                BetaC  = AuxC

                if i == 1:
                    Alpha = 1
                    Beta = 1
                    #print("Lp: ", Alpha ," , ",Beta)
                    AlphaC = 0
                    BetaC = 1
                else:
                    #print("Lp: ", Alpha ," , ",Beta)
                    pass

                Alpha = Alpha * resultado[Auxiliar][0]
                Beta  = Beta * resultado[Auxiliar][1]

                AlphaC = AlphaC * resultado[Auxiliar][0]
                BetaC  = BetaC * resultado[Auxiliar][1]

                #print("Aqui se multiplica: ", resultado[Auxiliar][2])
                if Auxiliar < len(resultado)-1:
                    Auxiliar = Auxiliar + 1
            elif i != 1:
                # Calculo para la linea principal
                Aux = Alpha
                Alpha = Alpha + Beta
                Beta  = Aux
                #print("Lp: ", Alpha ," , ",Beta)

                # Calculo para el ciclo
                AuxC = AlphaC
                AlphaC = AlphaC + BetaC
                BetaC  = AuxC
                #print("Calculo normal")
            else:
                Alpha = 1
                Beta = 1
                #print("Lp: ", Alpha ," , ",Beta)
                AlphaC = 0
                BetaC = 1

        SumaAlphaBeta = Alpha + Beta
        NewAlpha = SumaAlphaBeta - BetaC
        Beta = Alpha
        Alpha = NewAlpha

        return Alpha, Beta


class Arbol:
    def __init__(self, nodo_raiz):
        self.Nodo_raiz = nodo_raiz      # Nodo raíz del árbol
        self.Nodos_hoja = []           # Lista de nodos hoja inicial

    def encontrar_hojas(self):
        """Encuentra todas las hojas del árbol."""
        hojas = []

        def dfs(nodo):
            if not nodo.hijos:  # Si no tiene hijos, es una hoja
                hojas.append(nodo)
            for hijo in nodo.hijos:
                dfs(hijo)

        dfs(self.Nodo_raiz)
        self.Nodos_hoja = hojas

    def recorrer_desde_hojas(self):
        """Recorre el árbol desde las hojas hasta la raíz correctamente."""
        self.encontrar_hojas()
        hojas_actuales = self.Nodos_hoja
        procesados = set()  # Conjunto de nodos ya procesados

        while hojas_actuales:
            nuevas_hojas = []  # Lista de nodos a procesar en la siguiente iteración

            for hoja in hojas_actuales:
                if hoja in procesados:
                    continue  # Evitar procesar nodos repetidos

                print(f"Visitando hoja: {hoja.Estructura}")

                # Decidir qué función usar para calcular Alpha y Beta
                if not hoja.datos_recibidos:
                    alpha, beta = hoja.CalculaAlphaBeta()
                else:
                    #if hoja != self.Nodo_raiz:
                    alpha, beta = hoja.CalculaAlphaBetaConConexion()

                if hoja != self.Nodo_raiz:
                    #NodoConexion = int(input("Ingrese el nodo del poligono padre donde se guardara el conteo del poligono hijo: "))
                    datos_a_enviar = (alpha, beta, hoja.NodoConexion)
                else:
                    #En esta parte no se mandan datos a un padre
                    #print(f"Visitando Nodo Raiz: {hoja.Estructura}")
                    print("\n-----------------------------------------------------------------------")
                    print("El total de CI es: ", alpha)

                if hoja.padre:
                    hoja.padre.recibir_datos(datos_a_enviar)

                procesados.add(hoja)  # Marcar el nodo como procesado

                # Si el padre ya ha recibido datos de todos sus hijos, agregarlo a la siguiente iteración
                if hoja.padre:
                    hijos_procesados = all(hijo in procesados for hijo in hoja.padre.hijos)
                    if hijos_procesados and hoja.padre not in procesados:
                        nuevas_hojas.append(hoja.padre)

            # Depuración: Verificar cuáles serán los próximos nodos a visitar
            #print("Nuevas hojas para la siguiente iteración:", [nodo.Estructura for nodo in nuevas_hojas])

            # Si nuevas_hojas está vacía y aún no hemos visitado la raíz, terminamos el bucle
            if not nuevas_hojas and self.Nodo_raiz not in procesados:
                print("Error: No hay más nodos por procesar, pero la raíz no ha sido visitada.")
                break

            hojas_actuales = nuevas_hojas  # Pasar a la siguiente capa de nodos

            '''for nodo in hojas_actuales:
                nodo.imprimir_datos_recibidos()'''

        print("Recorrido completo, llegamos al nodo raíz.")
