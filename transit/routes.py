"""
Route Search — Find routes between origins and destinations.
"""

from transit.data_loader import load_routes


def search_routes(origin: str, destination: str) -> list:
    """Search for routes matching origin and destination."""
    routes = load_routes()
    results = []
    
    origin_lower = origin.lower().strip()
    dest_lower = destination.lower().strip()
    
    for route in routes:
        route_origin = route["origin"].lower()
        route_dest = route["destination"].lower()
        served = [d.lower() for d in route.get("destinations_served", [])]
        
        # Check origin match
        origin_match = (
            origin_lower in route_origin or
            route_origin in origin_lower
        )
        
        # Check destination match
        dest_match = (
            dest_lower in route_dest or
            route_dest in dest_lower or
            any(dest_lower in s or s in dest_lower for s in served)
        )
        
        if origin_match and dest_match:
            results.append(route)
    
    return results


def search_destination(destination: str) -> list:
    """Search for all routes going to a destination."""
    routes = load_routes()
    results = []
    
    dest_lower = destination.lower().strip()
    
    for route in routes:
        route_dest = route["destination"].lower()
        served = [d.lower() for d in route.get("destinations_served", [])]
        
        if (
            dest_lower in route_dest or
            route_dest in dest_lower or
            any(dest_lower in s or s in dest_lower for s in served)
        ):
            results.append(route)
    
    return results


def list_all_routes() -> list:
    """Return all routes."""
    return load_routes()


def get_route_by_id(route_id: str) -> dict | None:
    """Get a specific route by ID."""
    routes = load_routes()
    for route in routes:
        if route["id"] == route_id:
            return route
    return None


def format_route_short(route: dict) -> str:
    """Format a route for short display."""
    lines = []
    lines.append(f"🗺️  {route['origin']} → {route['destination']}")
    
    if route.get("via"):
        lines.append(f"   Via: {route['via']}")
    
    # Shared taxi info
    taxi = route.get("shared_taxi")
    if taxi:
        first_dep = taxi["departures"][0] if taxi["departures"] else "N/A"
        lines.append(f"   🚕 Shared Taxi: ₹{taxi['cost_min']}-{taxi['cost_max']} | Departs: {first_dep} onwards | {taxi['duration']}")
    
    # Bus info
    bus = route.get("bus")
    if bus:
        first_dep = bus["departures"][0] if bus["departures"] else "N/A"
        lines.append(f"   🚌 Bus: ₹{bus['cost']} | Departs: {first_dep} | {bus['duration']}")
    
    # Season
    if route.get("season"):
        lines.append(f"   📅 Season: {route['season']}")
    
    return "\n".join(lines)


def format_route_full(route: dict) -> str:
    """Format a route with full details."""
    lines = []
    lines.append(f"{'='*50}")
    lines.append(f"🗺️  {route['origin']} → {route['destination']}")
    if route.get("via"):
        lines.append(f"   Via: {route['via']}")
    lines.append(f"{'='*50}")
    
    # Shared taxi
    taxi = route.get("shared_taxi")
    if taxi:
        lines.append(f"\n🚕 SHARED TAXI")
        lines.append(f"   Departures: {', '.join(taxi['departures'])}")
        lines.append(f"   Cost: ₹{taxi['cost_min']} - ₹{taxi['cost_max']}")
        lines.append(f"   Duration: {taxi['duration']}")
        lines.append(f"   Stand: {taxi['stand']}")
        lines.append(f"   Seats: {taxi['seats']} (leaves when full)")
        if taxi.get("notes"):
            lines.append(f"   Note: {taxi['notes']}")
    
    # Bus
    bus = route.get("bus")
    if bus:
        lines.append(f"\n🚌 BUS")
        lines.append(f"   Operator: {bus['operator']}")
        lines.append(f"   Departures: {', '.join(bus['departures'])}")
        lines.append(f"   Cost: ₹{bus['cost']}")
        lines.append(f"   Duration: {bus['duration']}")
        lines.append(f"   Stand: {bus['stand']}")
        lines.append(f"   Frequency: {bus.get('frequency', 'Check locally')}")
        if bus.get("notes"):
            lines.append(f"   Note: {bus['notes']}")
    
    # Destinations served
    served = route.get("destinations_served", [])
    if served:
        lines.append(f"\n📍 Stops/Destinations: {', '.join(served)}")
    
    # Season
    if route.get("season"):
        lines.append(f"📅 Season: {route['season']}")
    
    # Tips
    tips = route.get("tips", [])
    if tips:
        lines.append(f"\n💡 TIPS:")
        for tip in tips:
            lines.append(f"   • {tip}")
    
    return "\n".join(lines)
