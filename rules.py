def check_rules(config):
    issues = []

    if config.get("storage", {}).get("public") == True:
        issues.append({
            "issue": "Storage bucket is public",
            "risk": 8,
            "fix": "Disable public access to the storage bucket"
        })

    if config.get("storage", {}).get("encryption") == False:
        issues.append({
            "issue": "Encryption is disabled",
            "risk": 7,
            "fix": "Enable encryption for data at rest"
        })

    open_ports = config.get("network", {}).get("open_ports", [])

    if 22 in open_ports:
        issues.append({
            "issue": "SSH port open",
            "risk": 5,
            "fix": "Restrict SSH access using IP whitelist"
        })

    if config.get("access", {}).get("admin_access") == True:
        issues.append({
            "issue": "Admin access enabled",
            "risk": 6,
            "fix": "Use role-based access instead of admin access"
        })

    return issues