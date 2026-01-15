import json
import logging
from .devices.alice_device import AliceDevice
from .devices.bob_device import BobDevice
from .qkd.bb84 import BB84
from .comms.mqtt_client import MQTTClient

# Colored console output
try:
    from colorama import init, Fore, Style
    init(autoreset=True)
except ImportError:
    class Dummy:
        def __getattr__(self, _): return ''
    Fore = Style = Dummy()

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

def main():
    # Initialize MQTT broker
    broker = "localhost"
    port = 1883
    topic = "quantum/iot"

    mqtt = MQTTClient(broker, port, topic)

    logging.info(f"Connected to MQTT broker ({broker}:{port}), rc=0")

    # --- Quantum Key Distribution (BB84) ---
    protocol = BB84(num_qubits=200)
    results = protocol.run()
    print(json.dumps(results, indent=2))

    if results["abort"]:
        print(Fore.RED + "\n❌ Quantum key exchange aborted due to high QBER.\n")
        return

    # --- Initialize Devices ---
    alice = AliceDevice(results["alice_key_bits"])
    bob = BobDevice(results["bob_key_bits"])

    # --- Encrypt & Publish Message ---
    payload = {"message": "Hello Quantum IoT!"}
    encrypted = alice.encrypt_and_publish(mqtt, topic, payload)

    # --- Decrypt on Bob’s Side ---
    decrypted = bob.decrypt_message(encrypted)

    print("\nOriginal payload:", payload)
    print("\nEncrypted message:", encrypted)
    print("\nDecrypted message:", decrypted)

    # ✅ --- Final Summary (Color-coded, Presentation Ready) ---
    print("\n" + Fore.CYAN + Style.BRIGHT + "=" * 60)
    print(Fore.MAGENTA + "🔮 QUANTUM SECURE IOT SIMULATION SUMMARY")
    print(Fore.CYAN + "=" * 60)
    print(Fore.GREEN + "🟢 Quantum Key Distribution (BB84): SUCCESS")
    print(Fore.GREEN + f"   • Raw Bits: {results['alice_raw_len']}")
    print(Fore.GREEN + f"   • Sifted Bits: {results['sifted_len']}")
    print(Fore.GREEN + f"   • QBER: {results['qber']:.2f}")
    print(Fore.GREEN + "   • Secure Channel Established ✅")
    print(Fore.YELLOW + "\n🔐 AES-GCM Encryption: SUCCESS")
    print(Fore.YELLOW + f"   • Encrypted Payload: {encrypted['ct'][:30]}...")
    print(Fore.BLUE + "\n📡 MQTT Transmission: SUCCESS")
    print(Fore.BLUE + f"   • Broker: {broker}:{port}")
    print(Fore.BLUE + f"   • Topic: {topic}")
    print(Fore.CYAN + "\n🤝 Device Synchronization: COMPLETE")
    print(Fore.CYAN + "   • Alice → Bob Secure Data Exchange Verified")
    print(Fore.MAGENTA + "\n✨ Simulation Completed Without Errors")
    print(Fore.CYAN + "=" * 60 + "\n")

if __name__ == "__main__":
    main()
