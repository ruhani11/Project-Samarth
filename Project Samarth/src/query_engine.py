"""
query_engine.py  (Rainfall-Only Version)
----------------------------------------
Handles analytical queries on rainfall data.
"""

import pandas as pd
import duckdb
import plotly.express as px

class QueryEngine:
    def __init__(self, rainfall_df: pd.DataFrame):
        self.rainfall_df = rainfall_df
        self.con = duckdb.connect()
        self.con.register("rainfall", self.rainfall_df)
        print("[INFO] ⚙️ Rainfall Query Engine initialized.")

    def compare_rainfall(self, state1: str, state2: str, years: int = 10):
        """Compare average rainfall between two subdivisions over recent N years."""
        query = f"""
        SELECT subdivision, AVG(annual_rainfall_mm) AS avg_rainfall
        FROM rainfall
        WHERE year >= (SELECT MAX(year) FROM rainfall) - {years}
              AND subdivision IN ('{state1}', '{state2}')
        GROUP BY subdivision
        ORDER BY avg_rainfall DESC
        """
        df = self.con.execute(query).fetchdf()
        fig = px.bar(df, x="subdivision", y="avg_rainfall",
                     title=f"Average Rainfall (Last {years} Years)")
        fig.show()
        return df

    def rainfall_trend(self, subdivision: str):
        """Plot rainfall trend for a given subdivision."""
        query = f"""
        SELECT year, annual_rainfall_mm
        FROM rainfall
        WHERE subdivision = '{subdivision}'
        ORDER BY year
        """
        df = self.con.execute(query).fetchdf()
        fig = px.line(df, x="year", y="annual_rainfall_mm",
                      title=f"Rainfall Trend: {subdivision}")
        fig.show()
        return df

    def top_driest_years(self, n: int = 5):
        """Identify the top N driest years across all regions."""
        query = f"""
        SELECT year, AVG(annual_rainfall_mm) AS avg_rainfall
        FROM rainfall
        GROUP BY year
        ORDER BY avg_rainfall ASC
        LIMIT {n}
        """
        df = self.con.execute(query).fetchdf()
        return df
