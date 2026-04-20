"""
Stands — Taxi and bus stand information.
"""

from transit.data_loader import load_stands


def list_stands() -> list:
    """Return all stands."""
    return load_stands()


def search_stands(query: str) -> list:
    """Search stands by name or service."""
    stands = load_stands()
    results = []
    query_lower = query.lower().strip()
    
    for stand in stands:
        name_match = query_lower in stand["name"].lower()
        service_match = any(query_lower in s.lower() for s in stand.get("services", []))
        route_match = any(query_lower in r.lower() for r in stand.get("routes_from_here", []))
        
        if name_match or service_match or route_match:
            results.append(stand)
    
    return results


def format_stand(stand: dict) -> str:
    """Format a stand for display."""
    lines = []
    lines.append(f"📍 {stand['name']}")
    lines.append(f"   Location: {stand['location']}")
    lines.append(f"   Type: {stand['type'].replace('_', ' ').title()}")
    lines.append(f"   Timing: {stand.get('timing', 'Check locally')}")
    
    services = stand.get("services", [])
    if services:
        lines.append(f"   Services: {', '.join(services)}")
    
    routes = stand.get("routes_from_here", [])
    if routes:
        lines.append(f"   Routes: {', '.join(routes)}")
    
    tips = stand.get("tips")
    if tips:
        lines.append(f"   💡 {tips}")
    
    return "\n".join(lines)


def format_stands_list(stands: list) -> str:
    """Format multiple stands."""
    lines = []
    lines.append(f"📍 TAXI & BUS STANDS IN LEH")
    lines.append(f"{'='*40}\n")
    
    for stand in stands:
        lines.append(format_stand(stand))
        lines.append("")
    
    return "\n".join(lines)
