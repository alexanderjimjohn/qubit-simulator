import numpy as np
import math

class Qubit:
    def __init__(self, alpha=1.0, beta=0.0):
        self.alpha = complex(alpha, 0)
        self.beta = complex(beta, 0)
        self.normalize()
    
    def normalize(self):
        norm = math.sqrt(abs(self.alpha)**2 + abs(self.beta)**2)
        if norm > 0:
            self.alpha /= norm
            self.beta /= norm
    
    def apply_hadamard(self):
        new_alpha = (self.alpha + self.beta) / math.sqrt(2)
        new_beta = (self.alpha - self.beta) / math.sqrt(2)
        self.alpha = new_alpha
        self.beta = new_beta
    
    def apply_pauli_x(self):
        temp = self.alpha
        self.alpha = self.beta
        self.beta = temp
    
    def apply_pauli_y(self):
        temp = self.alpha
        self.alpha = -1j * self.beta
        self.beta = 1j * temp
    
    def apply_pauli_z(self):
        self.beta = -self.beta
    
    def measure(self):
        prob_zero = abs(self.alpha)**2
        prob_one = abs(self.beta)**2
        
        outcome = np.random.choice([0, 1], p=[prob_zero, prob_one])
        
        if outcome == 0:
            self.alpha = complex(1.0, 0)
            self.beta = complex(0.0, 0)
        else:
            self.alpha = complex(0.0, 0)
            self.beta = complex(1.0, 0)
        
        return outcome
    
    def get_probabilities(self):
        return {
            "|0>": abs(self.alpha)**2,
            "|1>": abs(self.beta)**2
        }
    
    def get_state(self):
        return f"{self.alpha:.3f}|0> + {self.beta:.3f}|1>"
    
    def __str__(self):
        probs = self.get_probabilities()
        return f"State: {self.get_state()}\nProbabilities: |0>={probs['|0>']:.3f}, |1>={probs['|1>']:.3f}"

def main():
    print("Qubit Simulator")
    print("=" * 40)
    
    qubit = Qubit(1.0, 0.0)
    print("\nInitial qubit (|0>):")
    print(qubit)
    
    print("\nApplying Hadamard gate:")
    qubit.apply_hadamard()
    print(qubit)
    
    print("\nApplying Pauli-X gate:")
    qubit.apply_pauli_x()
    print(qubit)
    
    print("\nApplying Hadamard again:")
    qubit.apply_hadamard()
    print(qubit)
    
    print("\nMeasuring qubit:")
    result = qubit.measure()
    print(f"Measurement result: {result}")
    print(qubit)

if __name__ == "__main__":
    main()

