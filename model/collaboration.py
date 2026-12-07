from dataclasses import dataclass
from model.station import Station

@dataclass
class Collaboration:
    station_id1: Station
    station_id2: Station
    p:int


    def __str__(self):
        return f'{self.station_id1} - {self.station_id2}- {self.p}'
