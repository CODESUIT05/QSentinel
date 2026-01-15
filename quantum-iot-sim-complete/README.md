# Quantum Secure IoT Simulator — Starter

Quickstart:

1. Create and activate virtualenv:
```
python -m venv .venv
# On Windows
.venv\Scripts\activate
# On mac/linux
source .venv/bin/activate
pip install -e .
```

2. Run Mosquitto locally (or use docker-compose):
```
docker compose up -d mosquitto
```

3. Run orchestrator (example):
```
python -m simulator.orchestrator --config experiments/example_experiment.yml
```

This starter simulates BB84 in software (Qiskit simulator), derives an AES key with HKDF, then encrypts a sample MQTT message and verifies decryption.
