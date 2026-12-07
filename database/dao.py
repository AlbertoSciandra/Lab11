from encodings import shift_jisx0213

from database.DB_connect import DBConnect
from model.collaboration import Collaboration
from model.station import Station


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def read_all_stations():
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query="""select *
                from stazione"""
        cursor.execute(query)

        result=[]

        for row in cursor:
            s = Station(station_id=row["id"],
                        station_name=row["nome"],
                        localita=row["localita"],
                        altitudine=row["altitudine"],
                        binari=row["binari"],
                        attiva=row["attiva"])
            result.append(s)
        return result


    @staticmethod
    def read_all_collaborations(year, dizionario_stazioni):
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query="""select * 
                from tratta
                WHERE anno <= %s"""
        cursor.execute(query, (year,))

        result=[]
        for row in cursor:
            id_1 = row["id_stazione1"]
            id_2 = row["id_stazione2"]

            if id_1 and id_2:
                c=Collaboration(
                    station_id1=id_1,
                    station_id2=id_2,
                    p=row["distanza"]

                )
            result.append(c)
        return result






