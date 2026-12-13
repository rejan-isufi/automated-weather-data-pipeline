import unittest
from unittest.mock import patch
from sqlalchemy import create_engine, text
from app import extract, transform, load

class PipelineTest(unittest.TestCase):
    def test_extract(self):
        with patch("app.requests.get") as get:
            get.return_value.json.return_value = {"hourly": {"time": ["2025-01-01T00:00"]}}
            self.assertEqual(extract()["time"], ["2025-01-01T00:00"])
            get.return_value.raise_for_status.assert_called_once()

    def test_transform_and_upsert(self):
        payload = {"time": ["2025-01-01T00:00", "2025-01-01T01:00"],
                   "temperature_2m": [12.0, 13.0],
                   "relative_humidity_2m": [70.0, 120.0],
                   "wind_speed_10m": [5.0, 6.0]}
        df = transform(payload)
        self.assertEqual(len(df), 1)
        engine = create_engine("sqlite://")
        load(df, engine)
        df["temperature_c"] = 15.0
        load(df, engine)
        with engine.connect() as conn:
            self.assertEqual(conn.execute(text("SELECT COUNT(*) FROM forecasts")).scalar_one(), 1)
            self.assertEqual(conn.execute(text("SELECT temperature_c FROM forecasts")).scalar_one(), 15.0)

if __name__ == "__main__":
    unittest.main()
