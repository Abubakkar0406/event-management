#!/usr/bin/env python3
"""
Simple test script for the Event Management API
"""
import urllib.request
import json
import sys

def test_api():
    base_url = "http://127.0.0.1:8000/api"

    print("🧪 Testing Event Management API")
    print("=" * 40)

    # Test 1: GET /api/events/
    print("\n1. Testing GET /api/events/")
    try:
        with urllib.request.urlopen(f"{base_url}/events/") as response:
            data = json.loads(response.read().decode())
            print(f"   ✅ Status: {response.status}")
            print(f"   📊 Events found: {len(data)}")
            if data:
                event = data[0]
                print(f"   📅 First event: {event.get('title', 'N/A')}")
                print(f"   🏢 Venue: {event.get('venue', 'N/A')}")
                print(f"   📆 Date: {event.get('date', 'N/A')}")
                print(f"   ⏰ Time: {event.get('time', 'N/A')}")
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return False

    # Test 2: GET /api/events/{id}/
    if data:
        event_id = data[0]['id']
        print(f"\n2. Testing GET /api/events/{event_id}/")
        try:
            with urllib.request.urlopen(f"{base_url}/events/{event_id}/") as response:
                event_data = json.loads(response.read().decode())
                print(f"   ✅ Status: {response.status}")
                print(f"   📅 Event: {event_data.get('title', 'N/A')}")
        except Exception as e:
            print(f"   ❌ Error: {e}")
            return False

    print("\n🎉 All API tests passed!")
    return True

if __name__ == "__main__":
    success = test_api()
    sys.exit(0 if success else 1)