import pytest
import requests


class TestRouting:
    def test_calculate_route(self, api_client):
        """Test Route calculation between two valid coordinates"""

    payload = {
        "origin": {"lat": 37.74990, "long": 122.98870},
        "destination": {"lat": 34.59999, "long": 118.99999},
        "mode": "driving"
    }

    response = api_client.post("/route", json_data=payload)
    assert response.status_code == 200
    route = response.json()
    assert "distance_km" in route
    assert "distance_min" in route
    assert ["distance_km"] > 0
    assert len(route["waypoint"]) > 0

    def test_route_with_invalid_coords(self,api_client):
        """Test Routing with out of range coordinates"""

        payload = {
            "origin": {"lat": 37.74990, "long": -122.98870},
            "destination": {"lat": 34.59999, "long": 118.99999},
            "mode": "driving"
        }


        response = api_client.post("/route",json_data=payload)

        assert response.status_code == 400
        assert "Invalid coordiantes" in response.json()["error"]