import random
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

class BB84:
    def __init__(self, num_qubits=200, sample_fraction=0.1, eavesdrop=False):
        self.num_qubits = int(num_qubits)
        self.sample_fraction = float(sample_fraction)
        self.eavesdrop = bool(eavesdrop)
        self.backend = AerSimulator()

    def _prepare_qubit(self, bit, basis):
        qc = QuantumCircuit(1, 1)
        if basis == 1:
            if bit == 0:
                qc.h(0)
            else:
                qc.x(0)
                qc.h(0)
        else:
            if bit == 1:
                qc.x(0)
        return qc

    def _measure_qubit(self, qc, basis):
        if basis == 1:
            qc.h(0)
        qc.measure(0, 0)
        job = self.backend.run(transpile(qc, self.backend), shots=1)
        result = job.result()
        counts = result.get_counts()
        return int(list(counts.keys())[0])

    def run(self):
        alice_bits = [random.randint(0, 1) for _ in range(self.num_qubits)]
        alice_bases = [random.randint(0, 1) for _ in range(self.num_qubits)]
        bob_bases = [random.randint(0, 1) for _ in range(self.num_qubits)]

        measured = []
        for i in range(self.num_qubits):
            qc = self._prepare_qubit(alice_bits[i], alice_bases[i])
            bob_bit = self._measure_qubit(qc, bob_bases[i])
            measured.append(bob_bit)

        sifted_indices = [i for i in range(self.num_qubits) if alice_bases[i] == bob_bases[i]]
        alice_sifted = [alice_bits[i] for i in sifted_indices]
        bob_sifted = [measured[i] for i in sifted_indices]

        sample_size = max(1, int(len(alice_sifted) * self.sample_fraction)) if len(alice_sifted) > 0 else 0
        sample_indices = random.sample(range(len(alice_sifted)), sample_size) if sample_size > 0 else []
        mismatches = sum(1 for idx in sample_indices if alice_sifted[idx] != bob_sifted[idx]) if sample_size > 0 else 0
        qber = mismatches / sample_size if sample_size > 0 else 0.0

        alice_key = [b for idx, b in enumerate(alice_sifted) if idx not in sample_indices]
        bob_key = [b for idx, b in enumerate(bob_sifted) if idx not in sample_indices]

        abort = qber > 0.11

        return {
            'alice_raw_len': self.num_qubits,
            'sifted_len': len(alice_key),
            'qber': qber,
            'abort': abort,
            'alice_key_bits': alice_key,
            'bob_key_bits': bob_key
        }
