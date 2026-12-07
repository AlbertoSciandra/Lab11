from dataclasses import dataclass


@dataclass
class Station:
    station_id: int
    station_name: str
    localita: str
    altitudine: float
    binari: int
    attiva: str


    def __str__(self):
        return f"{self.station_id}-{self.station_name}-{self.localita}-{self.altitudine}-{self.binari}-{self.attiva}"

    def __hash__(self):
        return hash(self.station_id)
