#!/usr/bin/env python3
"""
Travel Options CLI Tool

A CLI tool that suggests travel destinations based on budget, date, and preferences.
For MVP, uses mock data. Future versions can integrate flight APIs (Skyscanner, Kiwi).

Usage:
  python3 travel_options.py --date 2026-12-25 --budget 500 --currency USD
"""

import argparse
import json
import random
from datetime import datetime

# Mock data: Destinations with estimated flight costs (USD)
MOCK_DESTINATIONS = [
    {"name": "Bangkok, Thailand", "cost": 450, "continent": "Asia", "climate": "Tropical"},
    {"name": "Lisbon, Portugal", "cost": 350, "continent": "Europe", "climate": "Mediterranean"},
    {"name": "Mexico City, Mexico", "cost": 250, "continent": "North America", "climate": "Temperate"},
    {"name": "Cape Town, South Africa", "cost": 600, "continent": "Africa", "climate": "Mediterranean"},
    {"name": "Tokyo, Japan", "cost": 700, "continent": "Asia", "climate": "Temperate"},
    {"name": "Buenos Aires, Argentina", "cost": 400, "continent": "South America", "climate": "Temperate"},
    {"name": "Istanbul, Turkey", "cost": 300, "continent": "Europe", "climate": "Mediterranean"},
    {"name": "Sydney, Australia", "cost": 800, "continent": "Oceania", "climate": "Temperate"},
]


def get_affordable_destinations(budget: float, currency: str = "USD") -> list:
    """Filter destinations by budget."""
    return [d for d in MOCK_DESTINATIONS if d["cost"] <= budget]


def format_output(destinations: list) -> str:
    """Format destinations as a user-friendly table."""
    if not destinations:
        return "No destinations found within your budget."
    
    header = f"{'Destination':<25} | {'Cost (USD)':<10} | {'Continent':<15} | {'Climate':<15}"
    separator = "-" * len(header)
    rows = [
        f"{d['name']:<25} | {d['cost']:<10} | {d['continent']:<15} | {d['climate']:<15}"
        for d in destinations
    ]
    return "\n".join([header, separator] + rows)


def main():
    parser = argparse.ArgumentParser(description="Find travel destinations within your budget.")
    parser.add_argument("--date", type=str, required=True, help="Travel date (YYYY-MM-DD)")
    parser.add_argument("--budget", type=float, required=True, help="Maximum budget for flights")
    parser.add_argument("--currency", type=str, default="USD", help="Currency (default: USD)")
    args = parser.parse_args()
    
    # Validate date
    try:
        datetime.strptime(args.date, "%Y-%m-%d")
    except ValueError:
        print("Error: Invalid date format. Use YYYY-MM-DD.")
        return
    
    # Get affordable destinations
    destinations = get_affordable_destinations(args.budget, args.currency)
    print(format_output(destinations))


if __name__ == "__main__":
    main()