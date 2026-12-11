import networkx as nx
from database.dao import DAO
import copy

class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        self.G = nx.Graph()
        self.dao = DAO()
    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        nodi = set()
        info = self.dao.get_collegamenti_from_db(year)
        #prendo gli elementi del dizionario
        for key,value in info.items():
            #estraggo gli id dalla chiave del dizionario e le aggiungo ad un insieme
            id1=key[0]
            id2=key[1]
            nodi.add(id1)
            nodi.add(id2)
            #creo gli archi aggiungendo il peso
            self.G.add_edge(id1,id2,weight=value)
        self.G.add_nodes_from(nodi)

        return self.G

    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        pesi = []
        #prendo il peso presente sugli archi del grafo e lo aggiungo ad una lista
        for id1,id2,peso in self.G.edges(data=True):
            pesi.append(peso["weight"])
        if len(pesi) == 0:
            return None,None
        else:
            return min(pesi), max(pesi)


    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        #faccio la stessa cosa della funzione precedente smistando i pesi in due listeP06s
        pesi = []
        minori =  []
        maggiori = []
        for id1, id2, peso in self.G.edges(data=True):
            pesi.append(peso["weight"])
        if len(pesi) == 0:
            return None,None
        for n in pesi:
            if n < soglia:
                minori.append(n)
            elif n > soglia:
                maggiori.append(n)
        return len(minori), len(maggiori)


    """Implementare la parte di ricerca del cammino minimo"""
    def calcola_cammino_minimo_ricorsione(self,soglia):
        #inizio assegnando valori alle soluzioni
        self._pesoMigliore = float("inf")
        self._soluzioneMigliore = None
        #dato che non abbiamo un nodo di partenza, creo una lista e un dizionario al cui interno è presente solo un nodo
        for nodo in self.G.nodes():
            parziale = [nodo]
            visitati = {nodo}
            #chiamo la funzione ricorsiva
            self.ricorsione(nodo,soglia,parziale,0,visitati)
        if self._soluzioneMigliore is None:
            return []
        return self._soluzioneMigliore


    def ricorsione(self,nodo,soglia,parziale,costo,visitati):
        #prendo il peso dei vicini del nodo di partenza
        for vicino in self.G.neighbors(nodo):
            peso = self.G[nodo][vicino]["weight"]
            #se ancora non ho visitato quella soluzione, aggiorno i dati
            if peso > soglia and vicino not in visitati:
                nuovo_costo = costo + peso
                parziale.append(vicino)
                visitati.add(vicino)
                #controllo che ho visitato almeno 3 nodi
                if len(parziale)>=3:
                    #se la soluzione trovata è quella conveniente aggiorno i dati
                    if nuovo_costo<self._pesoMigliore:
                        self._pesoMigliore = nuovo_costo
                        self._soluzioneMigliore = copy.deepcopy(parziale)
                self.ricorsione(vicino,soglia,parziale,nuovo_costo,visitati)
                parziale.pop()
                visitati.remove(vicino)

#questa funzione mi serve a passare al controller le informazioni dei magazzini che ho estratto dal database nel dao
    def get_info_magazzino(self,id_magazzino):
        return self.dao.get_info_magazzini_from_db(id_magazzino)