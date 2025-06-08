from utils.olasilik import rastgele_esya

class Passenger:
    def __init__(self, passenger_id):
        self.id = passenger_id
        self.bag = [rastgele_esya() for _ in range(5, 11)]
