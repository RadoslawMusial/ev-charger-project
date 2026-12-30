import pytest
from charger import Charger, State


def test_stop_in_fault_raises_and_keeps_state():
    charger = Charger()
    charger.fail()
    with pytest.raises(ValueError):
        charger.stop()
    assert charger.state == State.FAULT


def test_charging_if_available():
    charger = Charger()
    charger.start()
    with pytest.raises(ValueError):
        charger.reset()
    assert charger.state == State.CHARGING


def test_stop_in_charging():
    charger = Charger()
    charger.charging()
    charger.stop()
    assert charger.state == State.AVAILABLE


def test_reset_in_fail():
    charger = Charger()
    charger.fail()
    charger.reset()
    assert charger.state == State.AVAILABLE


@pytest.mark.parametrize()


