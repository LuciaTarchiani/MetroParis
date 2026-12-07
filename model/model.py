from database.DAO import DAO
import networkx as nx
import geopy.distance

def getPesoTempoPercorrenza(u, v, vel):
    dist = geopy.distance.distance((u.coordX, u.coordY), (v.coordX, v.coordY)).km
    tempo = (dist/vel) * 60  # il risultato è in minuti
    return tempo

class Model:
    def __init__(self):
        self._fermate = DAO.getAllFermate()
        #creiamo sempre il grafo come attributo privato del model
        self._grafo = nx.DiGraph()
        self._idMapFermate = {}
        for f in self._fermate:
            self._idMapFermate[f.id_fermata] = f

    def getBFSNodesFromEdges(self, source):
        #lista di tuple (u,v) che rapprensetano gli archi attraversati durante l'algoritmo bf
        archi = nx.bfs_edges(self._grafo, source)
        nodiBFS = []
        for u,v in archi:
            # andiamo ad aggiungere solo il secondo nodo (ovvero il nodo di arrivo)
            # in quando il nodo di pratenza l'avremo sicuramente già visto in altri archi
            # (in qualche modo saremo arrivari al nodo u)
            nodiBFS.append(v)
        return nodiBFS

    def getBFSNodesFromTree(self,source):
        albero =nx.bfs_tree (self._grafo, source)
        archi = list(albero.edges())
        nodi = list(albero.nodes())
        return nodi

    def getDFSNodesFromTree(self,source):
        albero =nx.dfs_tree (self._grafo, source)
        archi = list(albero.edges())
        nodi = list(albero.nodes())
        return nodi

    def getDFSNodesFromEdges(self, source):
        #lista di tuple (u,v) che rapprensetano gli archi attraversati durante l'algoritmo bf
        archi = nx.dfs_edges(self._grafo, source)
        nodiDFS = []
        for u,v in archi:
            # andiamo ad aggiungere solo il secondo nodo (ovvero il nodo di arrivo)
            # in quando il nodo di pratenza l'avremo sicuramente già visto in altri archi
            # (in qualche modo saremo arrivari al nodo u)
            nodiDFS.append(v)
        return nodiDFS

    def buildGraph(self):
        # come primo passo è sempre bene verificare che il grafo sia vuoto
        self._grafo.clear()
        self._grafo.add_nodes_from(self._fermate)
        self.addedges3()

    def addedges(self):
        #dobbiamo verificare se due fermate hanno una connessione
        for u in self._fermate:
            for v in self._fermate:
                if DAO.hasconn(u,v):
                    # è presente nel database una connessione tra le due fermate
                    # andiamo ad aggiungere l'edge al grafo
                    self._grafo.add_edge(u, v)

    def addedges2(self):
        for u in self._fermate:
            for conn in DAO.getvicini(u):
                v = self._idMapFermate[conn.id_stazA]
                self._grafo.add_edge(u, v)

    def addedges3(self):
        alledges = DAO.getAllEdges()
        for conn in alledges:
            u = self._idMapFermate[conn.id_stazP]
            v = self._idMapFermate[conn.id_stazA]
            self._grafo.add_edge(u, v)

    def buildGraphPesato(self):
        self._grafo.clear()
        self._grafo.add_nodes_from(self._fermate)
        #self.addEdgesPesati()
        self.addEdgesPesatiTempi()

    def addEdgesPesati(self):
        # conto tutte le volte che provo ad aggiungere uno stesso edge
        self._grafo.clear_edges()
        alledges = DAO.getAllEdges()
        for conn in alledges:
            u = self._idMapFermate[conn.id_stazP]
            v = self._idMapFermate[conn.id_stazA]
            if self._grafo.has_edge(u, v):
                self._grafo[u][v]['weight'] += 1
            else:
                self._grafo.add_edge(u, v, weight=1)

    def addEdgesPesati2(self):
        # il calcolo del peso viene delegato alla query SQL,
        # in python il codice sarà facile
        self._grafo.clear_edges()
        alledgesPesati = DAO.getAllEdgesPesati()
        for arco in alledgesPesati:
            u = self._idMapFermate[arco[0]]
            v = self._idMapFermate[arco[1]]
            peso = arco[2]
            self._grafo.add_edge(u, v, weight = peso)

    def addEdgesPesatiTempi(self):
        """Questo metodo crea degli archi in cui il peso è pari al tempo di percorrenza di qell'arco
        ottenuto come rapporto tra la velocità della linea e la distanza delle due stazioni"""
        self._grafo.clear_edges()
        allEdgesVel = DAO.getAllEdgesVel()
        for e in allEdgesVel:
            u = self._idMapFermate[e[0]]
            v = self._idMapFermate[e[1]]
            peso = getPesoTempoPercorrenza(u,v,e[2])
            self._grafo.add_edge(u,v, weight = peso)


    def gerArchiPesoMaggiore(self):
        edges = self._grafo.edges(data=True)
        edgesMaggiori = []
        for e in edges:
            if self._graph.get_edge_data(e[0], e[1])["weight"] > 1:
                edgesMaggiori.append(e)
        return edgesMaggiori

    # abbiamo quindi creato il grafo pesato in cui i pesi rappresentano i tempi di percorrenza
    # tra due fermate, prendendo la linea più veloce.
    # a questo punto possiamo , date due fermate, calcolare il cammino più breve

    def getShortestPath(self, u, v):
        # questa implementazione di dijkstra ci resituisce sia la lunghezza del camino minimo
        # il path stesso
        return nx.single_source_dijkstra(self._grafo, u,v)



    def get_numnodi(self):
        return len(self._grafo.nodes)

    def get_numarchi(self):
        return len(self._grafo.edges)

    @property
    def fermate(self):
        return self._fermate

