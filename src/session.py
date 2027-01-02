from src.charger import Charger




class ChargingSession(Charger):
    def __init__(self, price_per_kwh, available_kw, wanted_kw_per_car):
        super().__init__()
        self.price_per_kwh = price_per_kwh
        self.energy = 0
        self.power_kw = 60
        self.available_kw = available_kw
        self.wanted_kw_per_car = wanted_kw_per_car

    def start_session(self, power_kw,available_kw, wanted_kw_per_car, payment):
        if available_kw <= 0:
            raise ValueError("Charging session can not be perfomed due to lack of available power")

        if payment.authorize():
            self.power_kw = min(self.wanted_kw_per_car, self.available_kw)
            self.available_kw = self.available_kw - self.power_kw
            super().start()
