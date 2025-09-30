# Quantum GAN (QGAN) Project

This project implements a **Quantum Generative Adversarial Network (QGAN)** using IBM Quantum free plan and VSCode. It demonstrates integration of **quantum computing with classical machine learning**.

## Project Components

- **Quantum Generator (`generator.py`)**: Parameterized quantum circuit (PQC) generating fake samples.
- **Classical Discriminator (`discriminator.py`)**: Neural network distinguishing real vs fake samples.
- **Training Loop (`train.py`)**: Alternates training generator and discriminator.
- **Simulator / Backend**: Local simulator (`AerSimulator`) or IBM Quantum devices (`ibm_brisbane`, `ibm_torino`).

## Requirements

- Python 3.11+
- Qiskit & Qiskit-Aer
- PyTorch
- Numpy

## How to Run

1. Install dependencies:
```bash
pip install -r requirements.txt

2. Run generator:

python generator.py

3. Run discriminator test:

python discriminator.py


4. Train QGAN:

python train.py
