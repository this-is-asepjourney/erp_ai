#!/usr/bin/env python3
"""
Import Grafana Dashboards
Import dashboard JSON files to Grafana
"""

import requests
import json
import os
import sys


class GrafanaDashboardImporter:
    """Import dashboards to Grafana"""
    
    def __init__(self, grafana_url='http://localhost:3000', username='admin', password='admin'):
        self.grafana_url = grafana_url.rstrip('/')
        self.auth = (username, password)
        self.dashboards_dir = '../grafana/dashboards'
    
    def test_connection(self):
        """Test Grafana connection"""
        try:
            response = requests.get(
                f"{self.grafana_url}/api/health",
                auth=self.auth,
                timeout=5
            )
            return response.status_code == 200
        except Exception as e:
            print(f"❌ Cannot connect to Grafana: {e}")
            return False
    
    def import_dashboard(self, dashboard_file):
        """Import a single dashboard"""
        try:
            with open(dashboard_file, 'r') as f:
                dashboard_json = json.load(f)
            
            # Prepare payload
            payload = {
                "dashboard": dashboard_json.get('dashboard', dashboard_json),
                "overwrite": True,
                "message": "Imported via script"
            }
            
            # Import dashboard
            response = requests.post(
                f"{self.grafana_url}/api/dashboards/db",
                json=payload,
                auth=self.auth,
                headers={'Content-Type': 'application/json'}
            )
            
            if response.status_code in [200, 201]:
                data = response.json()
                dashboard_name = os.path.basename(dashboard_file)
                print(f"✅ Imported: {dashboard_name}")
                print(f"   URL: {self.grafana_url}{data.get('url', '')}")
                return True
            else:
                print(f"❌ Failed to import {dashboard_file}: {response.text}")
                return False
                
        except Exception as e:
            print(f"❌ Error importing {dashboard_file}: {e}")
            return False
    
    def import_all(self):
        """Import all dashboards from directory"""
        if not self.test_connection():
            print("❌ Cannot connect to Grafana. Make sure Grafana is running.")
            return False
        
        print(f"\n📊 Importing dashboards from {self.dashboards_dir}...")
        
        # Get all JSON files
        dashboard_files = [
            os.path.join(self.dashboards_dir, f)
            for f in os.listdir(self.dashboards_dir)
            if f.endswith('.json') and f != '.gitkeep'
        ]
        
        if not dashboard_files:
            print("⚠️  No dashboard files found")
            return False
        
        success_count = 0
        for dashboard_file in dashboard_files:
            if self.import_dashboard(dashboard_file):
                success_count += 1
        
        print(f"\n✅ Imported {success_count}/{len(dashboard_files)} dashboards")
        
        if success_count > 0:
            print(f"\n📊 View dashboards at: {self.grafana_url}/dashboards")
        
        return success_count == len(dashboard_files)


def main():
    """Main entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Import Grafana dashboards')
    parser.add_argument('--url', default='http://localhost:3000', help='Grafana URL')
    parser.add_argument('--username', default='admin', help='Grafana username')
    parser.add_argument('--password', default='admin', help='Grafana password')
    
    args = parser.parse_args()
    
    print("="*60)
    print("📊 Grafana Dashboard Importer")
    print("="*60)
    
    importer = GrafanaDashboardImporter(
        grafana_url=args.url,
        username=args.username,
        password=args.password
    )
    
    success = importer.import_all()
    
    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()
