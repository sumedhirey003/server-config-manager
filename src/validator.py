REQUIRED_SERVER_FIELDS = {"name","cpu","memory_gb","ports","role"}
VALID_ENV= {"production","staging","development"}

class ValidationERROR(Exception):
    pass

def validate_config(config: dict) -> None:
    if "environment" not in config:
        raise ValidationERROR("Missing 'environment' key")
    
    if config["environment"] not in VALID_ENV:
        raise ValidationERROR(f"INVALID Environment: {config['environment']}")
    
    servers = config.get("servers", [])
    if not servers:
        raise ValidationERROR("No servers are defined")
    
    used_ports = set()

    for server in servers:
        missing = REQUIRED_SERVER_FIELDS - server.keys()
        if missing:
            raise ValidationERROR(f"SERVER '{server.get(name)}' missing fields: {missing}")
        
        for port in server["ports"]:
            if port in used_ports:
                raise ValidationERROR(f"Port conflict detected: {port}")
            used_ports.add(port)