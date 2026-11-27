# VPN Builder AI

Multi-protocol VPN management control-plane starter.

## Supported provider adapters (registry scaffold)
- WireGuard
- SoftEther VPN
- OpenVPN
- IKEv2/IPsec
- L2TP/IPsec (typically via SoftEther or a dedicated IPsec server)
- SSTP (implementation depends on the selected server)
- Shadowsocks
- Xray/V2Ray
- Psiphon (separate client/server ecosystem; not a generic VPN daemon)

## Run locally
```bash
docker compose up --build
```
API: http://localhost:8000  
Health: http://localhost:8000/health  
Providers: http://localhost:8000/api/v1/providers  
Readiness: http://localhost:8000/api/v1/readiness

## Important status
This repository is an initial control-plane scaffold. It does **not** yet provision real VPN servers, create tunnels, manage credentials, or deploy node agents. Those require provider-specific implementations and one or more Linux VPS nodes. Do not expose this API publicly before adding authentication, authorization, secrets management, audit logging, and network restrictions.

Vercel may host a web dashboard or lightweight API facade; VPN traffic/data-plane tunnels must run on suitable Linux servers, not Vercel serverless functions.
