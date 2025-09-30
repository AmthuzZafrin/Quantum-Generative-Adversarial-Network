from qiskit_ibm_runtime import QiskitRuntimeService

service = QiskitRuntimeService()  # loads saved account

# List available backends
backends = service.backends()
print("✅ Connected to IBM Quantum!")
for backend in backends:
    print("-", backend.name, backend.status().status_msg)
