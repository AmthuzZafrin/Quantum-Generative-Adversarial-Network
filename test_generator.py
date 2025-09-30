from generator import QuantumGenerator
from qiskit_aer import AerSimulator
import numpy as np

# Local simulator
backend = AerSimulator()

# Create generator
gen = QuantumGenerator(num_qubits=2, num_layers=2)

# Random parameters
params = np.random.rand(len(gen.params))

# Generate samples
samples = gen.sample(params, backend=backend, shots=100)
print("Generated samples:\n", samples[:10])
