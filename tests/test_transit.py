"""Tests for Leh Transit."""

from transit.data_loader import load_routes, load_stands
from transit.routes import search_routes, search_destination, get_route_by_id
from transit.stands import search_stands


def test_routes_load():
    routes = load_routes()
    assert len(routes) > 0
    for route in routes:
        assert "id" in route
        assert "origin" in route
        assert "destination" in route


def test_stands_load():
    stands = load_stands()
    assert len(stands) > 0
    for stand in stands:
        assert "name" in stand
        assert "location" in stand


def test_search_routes():
    results = search_routes("Leh", "Nubra")
    assert len(results) > 0
    assert any("Nubra" in r["destination"] for r in results)


def test_search_destination():
    results = search_destination("Pangong")
    assert len(results) > 0


def test_get_route_by_id():
    route = get_route_by_id("leh-nubra")
    assert route is not None
    assert route["origin"] == "Leh"
    
    assert get_route_by_id("nonexistent") is None


def test_search_stands():
    results = search_stands("Nubra")
    assert len(results) > 0


def test_all_routes_have_tips():
    routes = load_routes()
    for route in routes:
        assert "tips" in route, f"Route {route['id']} missing tips"
        assert len(route["tips"]) > 0, f"Route {route['id']} has empty tips"
