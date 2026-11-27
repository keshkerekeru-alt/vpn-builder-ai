from fastapi import FastAPI
from app.providers import list_providers

app = FastAPI(
    title="VPN Builder AI",
    version="0.1.0",
    description="Multi-protocol VPN control-plane starter",
)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/api/v1/providers")
def providers():
    return {"count": len(list_providers()), "providers": list_providers()}

@app.get("/api/v1/readiness")
def readiness():
    return {
        "control_plane": "scaffold",
        "vpn_node_agent": "not_implemented",
        "real_tunnel_provisioning": "not_implemented",
        "authentication": "not_implemented",
        "production_ready": False,
    }
