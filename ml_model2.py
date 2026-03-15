import numpy as np
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestRegressor

# Example training dataset
# Each column corresponds to one security category score
X = np.array([
    [0.8,0.7,0.6,0.7,0.8,0.7,0.9,0.8],
    [0.6,0.5,0.7,0.6,0.7,0.5,0.8,0.6],
    [0.4,0.3,0.4,0.5,0.3,0.4,0.6,0.5],
    [0.9,0.8,0.7,0.8,0.9,0.8,0.9,0.9]
])

# security score labels for training
y = np.array([0.78,0.65,0.45,0.88])

model = RandomForestRegressor()
model.fit(X,y)

def compute_security_score(features):

    InputValidation      = features[0]
    Authentication       = features[1]
    DependencySecurity   = features[2]
    CryptoStrength       = features[3]
    SecretManagement     = features[4]
    ErrorHandling        = features[5]
    SecureCommunication  = features[6]
    CodeQuality          = features[7]

    score = (
        0.2 * InputValidation +
        0.15 * Authentication +
        0.15 * DependencySecurity +
        0.1 * CryptoStrength +
        0.1 * SecretManagement +
        0.1 * ErrorHandling +
        0.1 * SecureCommunication +
        0.1 * CodeQuality
    )

    return score


def vulnerability_distribution(features):

    labels = [
        "Input Validation",
        "Authentication",
        "Dependency Security",
        "Crypto Strength",
        "Secret Management",
        "Error Handling",
        "Secure Communication",
        "Code Quality"
    ]

    vulnerabilities = 1 - np.array(features)

    plt.bar(labels, vulnerabilities)
    plt.xticks(rotation=45)
    plt.ylabel("Vulnerability Level")
    plt.title("Vulnerability Distribution")
    plt.show()


# Example input from static analysis
features = [0.7,0.6,0.5,0.8,0.6,0.7,0.9,0.8]

score = compute_security_score(features)

print("Security Score:",score)

vulnerability_distribution(features)