# lightweight smoke test — requires local mosquitto to be running
import time
from simulator.comms.mqtt_client import MQTTClient

def test_mqtt_connect():
    c = MQTTClient('localhost', 1883)
    ok = c.connect(timeout=2)
    assert ok
