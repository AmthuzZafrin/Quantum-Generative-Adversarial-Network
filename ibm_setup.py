from qiskit_ibm_runtime import QiskitRuntimeService

# Replace with your API token from IBM Quantum dashboard
QiskitRuntimeService.save_account(
    channel="ibm_quantum_platform",
    token="YOUR API KEY",
    overwrite=True
)

print("✅ IBM Quantum account saved successfully!")
