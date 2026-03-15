from config_scanner import load_config
from rules import check_rules
from ml_model2 import compute_security_score, vulnerability_distribution

def extract_features(config):

    InputValidation = int(config.get("input_validation", False))
    Authentication = int(config.get("authentication", False))
    DependencySecurity = int(config.get("dependency_security", False))
    CryptoStrength = int(config.get("crypto_strength", False))
    SecretManagement = int(config.get("secret_management", False))
    ErrorHandling = int(config.get("error_handling", False))
    SecureCommunication = int(config.get("secure_communication", False))
    CodeQuality = int(config.get("code_quality", False))

    return [
        InputValidation,
        Authentication,
        DependencySecurity,
        CryptoStrength,
        SecretManagement,
        ErrorHandling,
        SecureCommunication,
        CodeQuality
    ]
def main():
    file_path = "sample_config.yaml"

    config = load_config(file_path)

    print("\nScanning configuration...\n")

    issues = check_rules(config)

    if len(issues) == 0:
        print("No configuration issues detected.\n")

    for issue in issues:
        print("Issue:", issue["issue"])
        print("Risk Score:", issue["risk"])
        print("Fix:", issue["fix"])
        print()

    features = extract_features(config)

    score = compute_security_score(features)

    print("Security Score:", score)

    vulnerability_distribution(features)


if __name__ == "__main__":
    main()