class Coordenadas:
    def __init__(self, lat, lon):
        self.lat = lat
        self.lon = lon

    def __eq__(self, otro):  # equal
        return self.lat == otro.lat and self.lon == otro.lon

    def __lt__(self, otro):  # less than
        return self.lat + self.lon < otro.lat + otro.lon

    def __le__(self, otro):  # less than or equal
        return self.lat + self.lon <= otro.lat + otro.lon


coords = Coordenadas(44, 27)
coords2 = Coordenadas(45, 27)

# Imprime False porque son dos objetos distintos en la memoria (sin métodos)
print(coords != coords2)
print(coords < coords2)
print(coords >= coords2)


"""
    def __ne__(self, otro): # not equal (no es necesario)
        return self.lat != otro.lat or self.lon != otro.lon 
"""
