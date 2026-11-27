from dataclasses import dataclass

@dataclass(frozen=True)
class Provider:
    id: str
    name: str
    category: str
    implementation_status: str
    notes: str

PROVIDERS = [
    Provider("wireguard", "WireGuard", "vpn", "planned", "Modern Layer 3 VPN; requires a Linux node agent."),
    Provider("softether", "SoftEther VPN", "vpn", "planned", "Multi-protocol VPN server; provider-specific deployment required."),
    Provider("openvpn", "OpenVPN", "vpn", "planned", "TLS-based VPN; provider-specific deployment required."),
    Provider("ikev2-ipsec", "IKEv2/IPsec", "vpn", "planned", "Requires IPsec server and certificate/key lifecycle management."),
    Provider("l2tp-ipsec", "L2TP/IPsec", "vpn", "planned", "Legacy option; can be provided by SoftEther or a dedicated IPsec stack."),
    Provider("sstp", "SSTP", "vpn", "planned", "Implementation depends on selected server software."),
    Provider("shadowsocks", "Shadowsocks", "proxy", "planned", "Encrypted proxy; not a full IP VPN."),
    Provider("xray", "Xray/V2Ray", "proxy", "planned", "Proxy platform; protocol and transport configuration required."),
    Provider("psiphon", "Psiphon", "circumvention", "planned", "Separate client/server ecosystem; not a generic VPN daemon."),
]

def list_providers() -> list[dict]:
    return [provider.__dict__ for provider in PROVIDERS]
