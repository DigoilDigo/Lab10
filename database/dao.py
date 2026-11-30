from database.DB_connect import DBConnect


class DAO:
    @staticmethod
    def get_all_filiali():
        """
        Restituisce la lista di tutte le filiali presenti nel database.
        """
        from model.filiale import Filiale

        conn = DBConnect.get_connection()
        result = []
        if conn is None:
            print("Errore di connessione al database")
            return result

        cursor = conn.cursor(dictionary=True)
        query = """
            SELECT id, codice, nome, citta, provincia, latitudine, longitudine
            FROM filiale
        """
        cursor.execute(query)

        for row in cursor:
            result.append(Filiale(**row))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_all_collegamenti():
        """
        Aggrega i bonifici tra coppie di filiali indipendentemente dalla direzione (A->B e B->A).
        Restituisce una lista di dizionari con: id_filiale_1, id_filiale_2, somma_importi, num_bonifici.
        """
        conn = DBConnect.get_connection()
        result = []
        if conn is None:
            print("Errore di connessione al database")
            return result

        cursor = conn.cursor(dictionary=True)
        query = """
            SELECT 
                LEAST(id_filiale_origine, id_filiale_destinazione) AS id_filiale_1,
                GREATEST(id_filiale_origine, id_filiale_destinazione) AS id_filiale_2,
                SUM(importo) AS somma_importi,
                COUNT(*) AS num_bonifici
            FROM bonifico
            WHERE id_filiale_origine <> id_filiale_destinazione
            GROUP BY 
                LEAST(id_filiale_origine, id_filiale_destinazione),
                GREATEST(id_filiale_origine, id_filiale_destinazione)
        """
        cursor.execute(query)

        for row in cursor:
            result.append(row)

        cursor.close()
        conn.close()
        return result