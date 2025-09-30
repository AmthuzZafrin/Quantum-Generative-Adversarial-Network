from qiskit_ibm_runtime import QiskitRuntimeService

# Replace with your API token from IBM Quantum dashboard
QiskitRuntimeService.save_account(
    channel="ibm_quantum_platform",
    token="u2L0aL7FRPvFuhjQHUDdsB6okiINUywwHNTRflt3VrU9",
    overwrite=True
)

print("✅ IBM Quantum account saved successfully!")
