from src.charger import Charger



class Station():
    def __init__(self, total_power,chargers, available_chargers):
        self.total_power = total_power
        self.available_kw = total_power
        self.chargers = chargers
        self.available_chargers = available_chargers
        self.power_of_one_charger = 60

    def station_state_checker(self):

        for charger in self.chargers:
            if charger.state == charger.state.FAULT or charger.state == charger.state.NOT_AVAILABLE or charger.state == charger.state:
                self.available_chargers = self.available_chargers - 1
        self.available_kw = self.available_kw - (self.available_chargers* 60)
        return self.available_chargers





