import subprocess

def get_deployments():
    """Retorna lista de deployments disponibles (sus nombres)"""
    try:
        result = subprocess.run(
            ["kubectl", "get", "deployments", "-o", "jsonpath={.items[*].metadata.name}"],
            capture_output=True,
            text=True,
            check=True
        )
        deployments = result.stdout.strip().split()
        return deployments
    except subprocess.CalledProcessError as e:
        return []

def find_deployment(name: str):
    """Busca deployment cuyo nombre contenga la cadena 'name'"""
    deployments = get_deployments()
    for d in deployments:
        if name in d:
            return d
    return None

def scale_deployment(name: str, replicas: int):
    deployment_name = find_deployment(name)
    if not deployment_name:
        return {"status": "error", "error": f"Deployment que contenga '{name}' no encontrado."}
    try:
        result = subprocess.run(
            ["kubectl", "scale", "deployment", deployment_name, f"--replicas={replicas}"],
            capture_output=True,
            text=True,
            check=True
        )
        return {"status": "success", "output": result.stdout.strip()}
    except subprocess.CalledProcessError as e:
        return {"status": "error", "error": e.stderr.strip()}
    
def get_pod_logs(pod_name: str):
    try:
        result = subprocess.run(
            ["kubectl", "logs", pod_name],
            capture_output=True,
            text=True,
            check=True
        )
        return {"status": "success", "logs": result.stdout}
    except subprocess.CalledProcessError as e:
        return {"status": "error", "error": e.stderr}