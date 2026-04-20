"""
Leh Transit — CLI Entry Point
Usage:
  python main.py search "Leh" "Nubra"
  python main.py list-routes
  python main.py stands
  python main.py route leh-nubra
"""

import argparse
import sys

from transit.routes import (
    search_routes, search_destination, list_all_routes,
    get_route_by_id, format_route_short, format_route_full,
)
from transit.stands import list_stands, format_stands_list


def main():
    parser = argparse.ArgumentParser(
        description="🚌 Leh Transit — Bus & Shared Taxi Route Planner"
    )
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # search command
    search_parser = subparsers.add_parser("search", help="Search routes")
    search_parser.add_argument("origin", help="Origin (e.g., 'Leh')")
    search_parser.add_argument("destination", help="Destination (e.g., 'Nubra')")
    
    # list-routes command
    subparsers.add_parser("list-routes", help="List all available routes")
    
    # route command
    route_parser = subparsers.add_parser("route", help="Get detailed route info")
    route_parser.add_argument("route_id", help="Route ID (e.g., 'leh-nubra')")
    
    # stands command
    subparsers.add_parser("stands", help="List all taxi/bus stands")
    
    args = parser.parse_args()
    
    if args.command == "search":
        results = search_routes(args.origin, args.destination)
        if not results:
            # Try searching by destination only
            results = search_destination(args.destination)
        
        if results:
            print(f"\n🔍 Routes: {args.origin} → {args.destination}\n")
            for route in results:
                print(format_route_short(route))
                print()
        else:
            print(f"\n❌ No routes found for '{args.origin}' → '{args.destination}'")
            print("💡 Try: Leh → Nubra, Leh → Pangong, Leh → Kargil")
    
    elif args.command == "list-routes":
        routes = list_all_routes()
        print(f"\n📋 ALL AVAILABLE ROUTES ({len(routes)} routes)\n")
        for route in routes:
            print(format_route_short(route))
            print()
    
    elif args.command == "route":
        route = get_route_by_id(args.route_id)
        if route:
            print(format_route_full(route))
        else:
            print(f"\n❌ Route '{args.route_id}' not found")
            print("Available IDs:", ", ".join(r["id"] for r in list_all_routes()))
    
    elif args.command == "stands":
        stands = list_stands()
        print(format_stands_list(stands))
    
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
