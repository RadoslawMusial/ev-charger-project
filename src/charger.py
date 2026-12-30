import requests
from enum import Enum




class State (Enum):
    AVAILABLE = 1
    CHARGING = 2
    FAULT = 3
    NOT_AVAILABLE = 4


class Charger:
    def __init__(self):
        self.state = State.AVAILABLE

    def start(self):
        if self.state != State.AVAILABLE:
            raise ValueError("Charger Not Available")
        self.state = State.CHARGING

    def stop(self):
        if self.state != State.CHARGING:
            raise ValueError("There is not charging session")
        self.state = State.AVAILABLE

    def fail(self):
        if self.state == State.FAULT:
            raise ValueError("Charger is in FAULT state")
        self.state = State.FAULT

    def reset (self):
        if self.state == State.CHARGING:
            raise ValueError ("YOu can not rest charger during charging session !")
        self.state = State.AVAILABLE

    def charging (self):
        if self.state != State.AVAILABLE:
            raise ValueError(f"Charging session can non be started - charger in {State} ")
        self.state = State.CHARGING








        

