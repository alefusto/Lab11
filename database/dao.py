from database.DB_connect import DBConnect
from model.stazione import Stazione
from model.tratta import Tratta

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    @staticmethod
    def get_dati_stazione() -> list[Stazione] | None:  # Per i nodi
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor()
        query = """ SELECT *
                    FROM stazione"""
        try:
            cursor.execute(query)
            for row in cursor:
                collegamento = Stazione(
                id = row[0],
                nome = row[1],
                localita = row[2],
                altitudine = row[3],
                binari = row[4],
                attiva = row[5]
                )
                result.append(collegamento)
        except Exception as e:
            print(f"Errore durante la query get_dati_stazione: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result



    @staticmethod
    def get_dati_tratta() -> list[Tratta] | None:  # Per gli archi
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor()
        query = """ SELECT *
                    FROM tratta"""
        try:
            cursor.execute(query)
            for row in cursor:
                collegamento = Tratta(
                id = row[0],
                id_stazione1 = row[1],
                id_stazione2 = row[2],
                distanza = row[3],
                tipo = row[4],
                durata = row[5],
                anno = row[6]
                )
                result.append(collegamento)
        except Exception as e:
            print(f"Errore durante la query get_dati_tratta: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()
        return result


