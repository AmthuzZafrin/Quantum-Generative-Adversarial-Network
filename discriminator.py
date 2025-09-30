# discriminator.py
import torch
import torch.nn as nn
import torch.nn.functional as F

class Discriminator(nn.Module):
    def __init__(self, input_dim=2, hidden_dim=8):
        """
        Classical discriminator for QGAN.
        
        Args:
            input_dim (int): Dimension of input features (2 for 2 qubits).
            hidden_dim (int): Number of neurons in hidden layer.
        """
        super(Discriminator, self).__init__()
        self.fc1 = nn.Linear(input_dim, hidden_dim)
        self.fc2 = nn.Linear(hidden_dim, hidden_dim)
        self.fc3 = nn.Linear(hidden_dim, 1)  # Output: probability of real/fake

    def forward(self, x):
        """
        Forward pass.
        
        Args:
            x (torch.Tensor): Input tensor of shape (batch_size, input_dim)
        Returns:
            torch.Tensor: Probability between 0 and 1
        """
        x = F.relu(self.fc1(x))
        x = F.relu(self.fc2(x))
        x = torch.sigmoid(self.fc3(x))
        return x

# -----------------------------
# Quick test
# -----------------------------
if __name__ == "__main__":
    import torch

    # Create discriminator
    disc = Discriminator(input_dim=2, hidden_dim=8)

    # Fake data samples (batch_size=5, 2 qubits)
    fake_samples = torch.tensor([[0,0],[0,1],[1,0],[1,1],[0,1]], dtype=torch.float32)

    # Forward pass
    output = disc(fake_samples)
    print("Discriminator output:\n", output)
