import paho.mqtt.client as mqtt

class MQTTClient:
    def __init__(self, host="localhost", port=1883, client_id=None):
        # Use callback_api_version to support Paho MQTT 2.x
        self.client = mqtt.Client(
            client_id=client_id or "quantum-iot-sim",
            callback_api_version=mqtt.MQTTv311  # Use MQTT v3.1.1 callback API
        )
        self.host = host
        self.port = port

    def connect(self):
        self.client.connect(self.host, self.port)
        self.client.loop_start()  # Start background thread

    def publish(self, topic, payload, qos=0):
        self.client.publish(topic, payload, qos=qos)

    def subscribe(self, topic, qos=0):
        self.client.subscribe(topic, qos=qos)

    def set_on_message(self, callback):
        self.client.on_message = callback

    def disconnect(self):
        self.client.loop_stop()
        self.client.disconnect()
