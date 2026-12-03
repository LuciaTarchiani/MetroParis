from model.fermata import Fermata
from model.model import Model

model = Model()
print("nuemro nodi: ", model.get_numnodi())
model.buildGraphPesato()
print("nuemro nodi: ", model.get_numnodi())
print("numero archi:", model.get_numarchi())

source = Fermata(2,"Abbesses",2.33855,48.8843)
nodiBFS = model.getBFSNodesFromEdges(source)
print(len(nodiBFS))
for i in range(0,10):
    print(nodiBFS[i])

nodiDFS = model.getDFSNodesFromEdges(source)
print(len(nodiDFS)) # le len dovranno essere uguali ma l'ordine nei vettori deve essere divero
for i in range(0,10):
    print(nodiDFS[i])

print("======================================")

print("archi con peso 2: ")
archiMaggiori = model.gerArchiPesoMaggiore()
for a in archiMaggiori:
    print(a[0], "->", a[1], "peso: ", a[2]["weight"])
