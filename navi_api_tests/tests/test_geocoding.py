import pytest


class TestGeocoding:

    def test_geocoding_valid_address(self, api_client):
        """Test Forward geocoding with a valid address"""

        params = {"address": "1 Mark Street,Los Angeles,CA"}
        response = api_client.get("/geocode", params=params)

        assert response.status_code == 200
        data = response.json()
        assert "latitude" in data
        assert "longitude" in data
        assert data["latitude"] is not None
        assert data["longitude"] is not None

