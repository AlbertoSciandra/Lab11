import networkx as nx
from database.dao import DAO
from model.station import Station
from model.collaboration import Collaboration

class Model:
    def __init__(self):
        self.lista_stazioni = []
        self.dizionario_stazioni={}
        self.G = None

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO
        self.G = nx.Graph()
        if len(self.lista_stazioni)==0:
            self.lista_stazioni = DAO.read_all_stations()
            for a in self.lista_stazioni:
                self.dizionario_stazioni[a.station_id] = a

        collaboration = DAO.read_all_collaborations(year, self.dizionario_stazioni)

        for c in collaboration:
            u = self.dizionario_stazioni.get(c.station_id1)
            v = self.dizionario_stazioni.get(c.station_id2)

            if u and v:
                self.G.add_edge(u, v)

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        # TODO
        if self.G is None:
            return []
        return list(self.G.nodes)

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO
        if self.G is None or node not in self.G:
            return 0
        return self.G.degree(node)


    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO
        if self.G is None:
            return 0
        return nx.number_connected_components(self.G)

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """
        # TODO

        visitati = []
        da_visitare = [start]

        while len(da_visitare) > 0:
            corrente = da_visitare.pop()

            if corrente not in visitati:
                visitati.append(corrente)

                for vicino in self.G.neighbors(corrente):
                    if vicino not in visitati and vicino not in da_visitare:
                        da_visitare.append(vicino)
        if start in visitati:
            visitati.remove(start)

        return visitati
