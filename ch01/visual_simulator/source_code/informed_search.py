#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Oct 30 10:19:53 2026

@author: kaluza
"""

import heapq
from collections import Counter


# def gbfs(problema, inicio, meta, h):
# 	# Cola de prioridad con la heurística del nodo inicial, el nodo inicial y el camino hacia el nodo inicial.
#     priorityQueue = [(h[inicio], inicio, [inicio])]
#     visitados = set()

#     while priorityQueue:
#     	# Con heappop se extrae el mínimo valor de heurística, el nodo correspondiente y el camino para llegar a él.
#         heuristica, nodo, camino = heapq.heappop(priorityQueue)
#         if nodo == meta:
#             return camino, visitados
# 		# Si se cumple esta condición, inicia un nuevo ciclo while.
#         if nodo in visitados:
#             continue

#         visitados.add(nodo)

#         for sucesor in problema[nodo]:
#             if sucesor not in visitados:
#                 nuevo_camino = camino + [sucesor]
# 				# Se inserta el sucesor, su heurística y el camino que lleva a él en la cola de prioridad.
#                 heapq.heappush(
#                     priorityQueue,
#                     (h[sucesor], sucesor, nuevo_camino)
#                 )

#     return None

def gbfs(problema, inicio, meta, h):
    
    # Cola de prioridad con la heurística del nodo inicial, el nodo inicial y el camino hacia el nodo inicial.
    priorityQueue = [(h[inicio], inicio, [inicio],0)]
    visitados = set()
    while priorityQueue:
    	# Con heappop se extrae el mínimo valor de heurística, el nodo correspondiente y el camino para llegar a él.
        heuristica, nodo, camino, costo_actual = heapq.heappop(priorityQueue)# El costo de cada nodo se extrae solamente para 
        #conocer el costo de la ruta seleccionada. Este no se usa para definir la ruta como si lo hace UCS.
        if nodo == meta:
            return camino, visitados, costo_actual
		# Si se cumple esta condición, inicia un nuevo ciclo while.
        if nodo in visitados:
            continue

        visitados.add(nodo)

        for sucesor, costo_accion in problema[nodo]:
            if sucesor not in visitados:
                nuevo_costo = costo_actual + costo_accion
                nuevo_camino = camino + [sucesor]
				# Se inserta el sucesor, su heurística y el camino que lleva a él en la cola de prioridad.
                heapq.heappush(
                    priorityQueue,
                    (h[sucesor], sucesor, nuevo_camino, nuevo_costo)# El costo de cada nodo se guarda solamente para saber el costo total
                    #para llegar a la meta. Este no se usa para definir la ruta como si se hace en UCS.
                )

    return None


def a_star(problema, h, inicio, meta):
    
    priorityQueue = [(h[inicio], 0, inicio, [inicio])]# Se crea la cola de prioridad con el costo del nodo inicial , el nodo inicial y su ruta
    
    costos = {inicio: 0}# Diccionario para actualizar costos acumulados
    expansiones = Counter()# Permite contar el número de veces que aparece un nodo

    while priorityQueue:
        f_actual, costo_actual, nodo_actual, camino = heapq.heappop(priorityQueue)# Se extrae el costo total, el costo acumulado, el nodo y la ruta hacia él
		
		# Descartar entradas obsoletas
        if costo_actual > costos[nodo_actual]:
            continue

        if nodo_actual == meta:
            return camino, costo_actual, expansiones, costos

        expansiones[nodo_actual] += 1 # Se incrementa cada vez que un nodo es expandido

        for sucesor, costo_accion in problema[nodo_actual]:
            nuevo_costo = costo_actual + costo_accion

            if sucesor not in costos or nuevo_costo < costos[sucesor]:# Se actualizan costos de nodos cuando hay rutas mejores hacia ellos
            
                costos[sucesor] = nuevo_costo
                f_sucesor = nuevo_costo + h[sucesor]

                heapq.heappush(
                    priorityQueue,
                    (f_sucesor, nuevo_costo, sucesor, camino + [sucesor])
                )

    return None