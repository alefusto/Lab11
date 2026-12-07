import networkx as nx
from database.dao import DAO
from model.stazione import Stazione


class Model:
    def __init__(self):
        self.G = nx.Graph()

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        self.G.clear() # Svuoto il grafo dagli archi precedenti
        self._nodes = DAO.get_dati_stazione() # Salvo i nodi tutti assieme dalla lista degli oggetti Stazione
        self._edges = DAO.get_dati_tratta() # Salvo la lista di tratte (archi) dalla lista di oggetti Tratta
        if self._nodes is None or self._edges is None:
            return
        diz_id = {f.id: f for f in self._nodes}  # Associa ogni ID intero al corrispondente oggetto Stazione, messo qui perché se self._nodes è None non viene sollevato TypeError
        for t in self._edges:
            if t.anno <= year and t.id_stazione1 != t.id_stazione2: # Controllo la condizione e di non stare creando un collegamento tra lo stesso nodo
                self.G.add_edge(diz_id[t.id_stazione1], diz_id[t.id_stazione2]) # Creo l'arco tra le due stazioni
                # Non ho bisogno di aggiungere i nodi con add_nodes_from, dato che la condizione la trovo nella tratta (anno) e add_edge aggiunge autom. al grafo solo i nodi che appartengono ad un arco

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        return self.G.nodes()

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        return self.G.degree(node) # Metodo chiamabile sul grafo

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        return nx.number_connected_components(self.G) # Non è un metodo chiamabile sul grafo, è una funzione nx; solo per grafi NON ORIENTATI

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

        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_recursive(start)

        if set(a) == set(b): # Verifico che abbiano gli stessi elementi: così confermo che i due metodi sono equivalenti
            return a # Restituisco uno dei due
        else:
            return None


    def get_reachable_bfs_tree(self, start) -> list[Stazione]: # Primo algoritmo (bfs_tree())

        albero_visita = nx.bfs_tree(self.G, start) # Effettuo visita in ampiezza, restituendo un nuovo grafo orientato con esclusivamente i nodi raggiungibili da start e gli archi percorsi per raggiungerli
        lista_nodi = list(albero_visita.nodes()) # Estraggo i nodi (che di default sono oggetti NodeView, non modificabili) da questo nuovo grafo, e li inserisco in una lista
        lista_nodi.remove(start) # Tolgo start (non fa parte dei nodi di cui necessito, è solo il punto di partenza per estrarli
        return lista_nodi


    def get_reachable_recursive(self, start) -> list[Stazione]: # Secondo algoritmo, suddiviso in due metodi

        visitati = [start] # Lista di vicini "visitati", è una memoria condivisa dei nodi visitati, il nodo start viene inserito subito per evitare di essere rivisitato
        self._ricorsione(start, visitati) # Chiamo l'algoritmo ricorsivo con parametri start e la lista visitati
        visitati.remove(start) # Come nel primo caso, rimuovo start dal risultato (eseguita solo quando l'intera catena di chiamate ricorsive è terminata)
        return visitati


    def _ricorsione(self, nodo_corrente, visitati):

        for vicino in self.G.neighbors(nodo_corrente): # Scorro i vicini del nodo corrente
            if vicino not in visitati: # Costituisce la condizione di arresto implicita della ricorsione:
                # quando un nodo ha tutti i vicini già presenti in visitati, non viene eseguito,
                # il ciclo for termina e la chiamata corrente si chiude
                visitati.append(vicino) # Se un nodo vicino non è nella lista, lo aggiungo
                self._ricorsione(vicino, visitati) # Mette temporaneamente in pausa il ciclo for su nodo_corrente
                # e apre una nuova esplorazione spostandosi su vicino.
                # Non appena il ramo che parte da vicino sarà stato esplorato fino in fondo, l'esecuzione tornerà a questo punto
                # e il ciclo for riprenderà dal vicino successivo di nodo_corrente
