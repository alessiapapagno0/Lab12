from database.DB_connect import DBConnect

class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """
    def get_collegamenti_from_db(self, anno_scelto):
        cnx = DBConnect.get_connection()
        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None
        cursor = cnx.cursor()
        #scelgo di fare una query semplice e poi calcolo il peso con codice Python
        query = """ SELECT id_magazzino1,id_magazzino2,distanza,tipo_strada
                    FROM rotta r
                    WHERE anno<=%s """
        try:
            cursor.execute(query, (anno_scelto,))
            dati = cursor.fetchall()
            collegamenti ={}
            for row in dati:
                id1 = row[0]
                id2 = row[1]
                distanza = float(row[2])
                tipo_strada = row[3]
                #calcolo il peso in base al tipo della strada
                if tipo_strada == "autostrada":
                    peso = distanza
                elif tipo_strada == "statale":
                    peso = distanza*1.5
                elif tipo_strada == "sterrata":
                    peso = distanza*2
        # creo un dizionario che ha come chiave una tupla contenente i due id e come chiave il peso dell'arco
                rotta=(id1,id2)
                collegamenti[rotta] = peso

        except Exception as e:
            print(f"Errore durante la query get_collegamenti_from_db: {e}")
            collegamenti = None
        finally:
            cursor.close()
            cnx.close()
        # restituisce una lista di tuple tipo [(1,2), (3,4)]
        return collegamenti


#ora faccio una funzione che mi permette di recuperare le informazioni per la stampa della seconda parte dell'esercizio
    def get_info_magazzini_from_db(self,id_magazzino):
        cnx = DBConnect.get_connection()
        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None
        cursor = cnx.cursor()
        # scelgo di fare una query semplice e poi calcolo il peso con codice Python
        query = """ SELECT nome,citta FROM magazzino WHERE id=%s """
        try:
            cursor.execute(query, (id_magazzino,))
            dati = cursor.fetchall()
        except Exception as e:
            print(f"Errore durante la query get_info_magazzini_from_db: {e}")
            dati = None
        finally:
            cursor.close()
            cnx.close()
        return dati


