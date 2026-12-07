from database.DB_connect import DBConnect
from model.connessione import Connessione
from model.fermata import Fermata


class DAO():

    @staticmethod
    def getAllFermate():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = "SELECT * FROM fermata"
        cursor.execute(query)

        for row in cursor:
            result.append(Fermata(**row))
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def hasconn(u : Fermata, v : Fermata):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """
                select *
                from connessione c
                where c.id_stazA = %s and c.id_stazP = %s
                """
        cursor.execute(query, (u.id_fermata, v.id_fermata))

        for row in cursor:
            result.append(row)
        cursor.close()
        conn.close()
        # se la len è > 0 avrò un return True, altrimenti avrò return False
        return len(result) > 0

    @staticmethod
    def getvicini(u: Fermata):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """
                select *
                from connessione c
                where c.id_stazP = %s
                """
        cursor.execute(query, (u.id_fermata,))

        for row in cursor:
            result.append(Connessione(**row))
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getAllEdges():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = "SELECT * FROM connessione"
        cursor.execute(query)

        for row in cursor:
            result.append(Connessione(**row))
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getAllEdgesPesati():
        # con questo approccio i pesi degli archi ce li calcoliamo già nella query
        # e non nel model
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT id_stazP , id_stazA , count(*) as peso
                FROM connessione
                GROUP BY id_stazP ,id_stazA 
                ORDER BY peso DESC 
        """
        cursor.execute(query)

        for row in cursor:
            result.append((row["id_stazP"], row["id_stazA"], row["peso"]))
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getAllEdgesVel():
        # con questo approccio i pesi degli archi ce li calcoliamo già nella query
        # e non nel model
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                    SELECT c.id_stazP , c.id_stazA , max(l.velocita ) as v
                    from connessione c, linea l
                    where c.id_linea  = l.id_linea 
                    group by c.id_stazP , c.id_stazA 
                    order by v asc
            """
        cursor.execute(query)

        for row in cursor:
            result.append((row["id_stazP"], row["id_stazA"], row["v"]))
        cursor.close()
        conn.close()
        return result

