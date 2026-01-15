from simulator.qkd.bb84 import BB84

def test_bb84_runs():
    sim = BB84(num_qubits=50, sample_fraction=0.2, eavesdrop=False)
    res = sim.run()
    assert 'qber' in res
    assert 'alice_key_bits' in res
