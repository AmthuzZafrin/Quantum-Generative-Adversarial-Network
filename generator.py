# generator.py
from qiskit import QuantumCircuit, transpile
from qiskit.circuit import ParameterVector
import numpy as np

class QuantumGenerator:
    def __init__(self, num_qubits: int = 2, num_layers: int = 2):
        self.num_qubits = num_qubits
        self.num_layers = num_layers
        self.num_params = num_qubits * num_layers * 3
        self.params = ParameterVector("theta", length=self.num_params)
        self.circuit = self._build_circuit()

    def _build_circuit(self) -> QuantumCircuit:
        qc = QuantumCircuit(self.num_qubits)
        param_index = 0
        for layer in range(self.num_layers):
            # single-qubit rotations
            for qubit in range(self.num_qubits):
                qc.rx(self.params[param_index], qubit)
                param_index += 1
                qc.ry(self.params[param_index], qubit)
                param_index += 1
                qc.rz(self.params[param_index], qubit)
                param_index += 1
            # entanglement
            for qubit in range(self.num_qubits):
                qc.cx(qubit, (qubit + 1) % self.num_qubits)
        qc.measure_all()
        return qc

    def get_circuit(self):
        return self.circuit

    def sample(self, parameter_values: np.ndarray, shots: int = 1024, backend=None):
        from qiskit_aer import AerSimulator
        if len(parameter_values) != self.num_params:
            raise ValueError(f"Expected {self.num_params} parameters, got {len(parameter_values)}")

        # Bind parameters using the modern API
        bound_circuit = self.circuit.assign_parameters({p: v for p, v in zip(self.params, parameter_values)})

        # Run circuit
        if isinstance(backend, AerSimulator):
            job = backend.run(bound_circuit, shots=shots)
            result = job.result()
            counts = result.get_counts()
        else:
            # Real IBM backend
            transpiled = transpile(bound_circuit, backend)
            job = backend.run(transpiled, shots=shots)
            result = job.result()
            counts = result.get_counts()

        # Convert bitstrings to arrays
        samples = []
        for bitstring, freq in counts.items():
            sample = [int(bit) for bit in bitstring[::-1]]
            samples.extend([sample] * freq)

        return np.array(samples)

# -----------------------------
# Quick test
# -----------------------------
if __name__ == "__main__":
    from qiskit_aer import AerSimulator

    backend = AerSimulator()
    gen = QuantumGenerator(num_qubits=2, num_layers=2)
    params = np.random.rand(len(gen.params))
    samples = gen.sample(params, backend=backend, shots=100)
    print("Generated samples:\n", samples[:10])
