# train.py
import torch
import torch.nn as nn
import torch.optim as optim
import numpy as np
from generator import QuantumGenerator
from discriminator import Discriminator
from qiskit_aer import AerSimulator

# -----------------------------
# Hyperparameters
# -----------------------------
num_qubits = 2
num_layers = 2
shots = 256
batch_size = 32
num_epochs = 50
lr_disc = 0.01
lr_gen = 0.01

# -----------------------------
# Initialize components
# -----------------------------
# Quantum generator
gen = QuantumGenerator(num_qubits=num_qubits, num_layers=num_layers)

# Discriminator
disc = Discriminator(input_dim=num_qubits, hidden_dim=8)

# Optimizers
opt_disc = optim.Adam(disc.parameters(), lr=lr_disc)

# Loss function
criterion = nn.BCELoss()

# Aer simulator backend
backend = AerSimulator()

# -----------------------------
# Real data (example: XOR / simple patterns)
# -----------------------------
real_samples = np.array([[0,0],[0,1],[1,0],[1,1]])
real_samples = torch.tensor(real_samples, dtype=torch.float32)

# -----------------------------
# Training loop
# -----------------------------
for epoch in range(num_epochs):
    # -------------------------
    # Train Discriminator
    # -------------------------
    disc.train()
    opt_disc.zero_grad()

    # Sample fake data from quantum generator
    gen_params = np.random.rand(len(gen.params))
    fake_samples_np = gen.sample(gen_params, backend=backend, shots=batch_size)
    fake_samples = torch.tensor(fake_samples_np[:batch_size], dtype=torch.float32)

    # Prepare inputs and labels
    x = torch.cat([real_samples, fake_samples], dim=0)
    y = torch.cat([torch.ones(len(real_samples),1), torch.zeros(len(fake_samples),1)], dim=0)

    # Discriminator forward
    y_pred = disc(x)
    loss_disc = criterion(y_pred, y)
    loss_disc.backward()
    opt_disc.step()

    # -------------------------
    # Train Generator (simple approach)
    # -------------------------
    # For simplicity, we’ll just update generator parameters randomly
    # Real QGAN training requires gradient-free optimization like COBYLA, SPSA, etc.
    gen_params = np.random.rand(len(gen.params))  # new random params

    if (epoch+1) % 5 == 0:
        print(f"Epoch [{epoch+1}/{num_epochs}] | Discriminator Loss: {loss_disc.item():.4f}")

# -----------------------------
# Test generator after training
# -----------------------------
gen_params = np.random.rand(len(gen.params))
samples = gen.sample(gen_params, backend=backend, shots=10)
print("Generated samples after training:\n", samples)
