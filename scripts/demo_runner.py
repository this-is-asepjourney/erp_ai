#!/usr/bin/env python3
"""
Demo Runner
Run complete demo scenario for ERP AI System
"""

import subprocess
import time
import sys
import os


class DemoRunner:
    """Run demo scenarios"""
    
    def __init__(self):
        self.scripts_dir = os.path.dirname(os.path.abspath(__file__))
    
    def run_script(self, script_name, args=[]):
        """Run a Python script"""
        script_path = os.path.join(self.scripts_dir, script_name)
        cmd = [sys.executable, script_path] + args
        
        try:
            print(f"\n🚀 Running: {script_name}")
            result = subprocess.run(cmd, check=True)
            return result.returncode == 0
        except subprocess.CalledProcessError as e:
            print(f"❌ Error running {script_name}: {e}")
            return False
        except FileNotFoundError:
            print(f"❌ Script not found: {script_path}")
            return False
    
    def check_services(self):
        """Check if services are running"""
        print("\n🔍 Checking services...")
        return self.run_script('check_services.py')
    
    def scenario_normal_operations(self):
        """Scenario 1: Normal Operations"""
        print("\n" + "="*60)
        print("📊 SCENARIO 1: Normal Operations")
        print("="*60)
        print("\nSimulating normal business day with:")
        print("  - Regular sensor readings")
        print("  - Typical order volume")
        print("  - Standard inventory movements")
        print()
        
        # Generate ERP data
        print("\n1️⃣ Generating ERP transactions...")
        self.run_script('generate_erp_data.py', ['--count', '15'])
        
        # Generate IoT data (30 seconds)
        print("\n2️⃣ Generating IoT sensor data for 30 seconds...")
        self.run_script('generate_iot_data.py', [
            '--interval', '3',
            '--duration', '30'
        ])
        
        print("\n✅ Scenario 1 complete!")
        print("\n📊 Check results:")
        print("  - API: http://localhost:8000/api/docs")
        print("  - Grafana: http://localhost:3000")
    
    def scenario_high_temperature(self):
        """Scenario 2: High Temperature Alert"""
        print("\n" + "="*60)
        print("🌡️  SCENARIO 2: High Temperature Alert")
        print("="*60)
        print("\nSimulating high temperature condition:")
        print("  - Temperature exceeding normal range")
        print("  - Potential impact on production")
        print()
        
        print("ℹ️  Note: This scenario requires custom sensor data")
        print("    You can manually publish high-temp data via MQTT")
        print("\n    Example:")
        print('    mosquitto_pub -h localhost -t "iot/sensors/sensor_001" \\')
        print('      -m \'{"value": 35.5, "unit": "°C", "location": "warehouse_1"}\'')
    
    def scenario_low_inventory(self):
        """Scenario 3: Low Inventory Alert"""
        print("\n" + "="*60)
        print("📦 SCENARIO 3: Low Inventory Alert")
        print("="*60)
        print("\nSimulating low inventory situation:")
        print("  - Creating high-volume orders")
        print("  - Depleting inventory")
        print()
        
        # Generate many orders
        print("\n1️⃣ Generating high-volume orders...")
        self.run_script('generate_erp_data.py', ['--count', '50'])
        
        print("\n✅ Scenario 3 complete!")
        print("\n📊 Check inventory levels:")
        print("  - API: http://localhost:8000/api/erp/inventory")
    
    def run_continuous_demo(self, duration=300):
        """Run continuous demo"""
        print("\n" + "="*60)
        print("🔄 CONTINUOUS DEMO MODE")
        print("="*60)
        print(f"\nRunning continuous demo for {duration} seconds")
        print("  - IoT data every 5 seconds")
        print("  - ERP transactions every 30 seconds")
        print("\nPress Ctrl+C to stop\n")
        
        try:
            # Start IoT data generator in background
            iot_process = subprocess.Popen([
                sys.executable,
                os.path.join(self.scripts_dir, 'generate_iot_data.py'),
                '--interval', '5',
                '--duration', str(duration)
            ])
            
            # Generate ERP data periodically
            start_time = time.time()
            erp_interval = 30
            last_erp_time = 0
            
            while (time.time() - start_time) < duration:
                current_time = time.time() - start_time
                
                if current_time - last_erp_time >= erp_interval:
                    print(f"\n⏰ {int(current_time)}s - Generating ERP data...")
                    self.run_script('generate_erp_data.py', ['--count', '5'])
                    last_erp_time = current_time
                
                time.sleep(1)
            
            # Wait for IoT process to finish
            iot_process.wait()
            
            print("\n✅ Continuous demo complete!")
            
        except KeyboardInterrupt:
            print("\n\n⏹️  Demo stopped by user")
            if iot_process:
                iot_process.terminate()


def main():
    """Main entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Run ERP AI demo scenarios')
    parser.add_argument('--scenario', type=int, choices=[1, 2, 3], 
                       help='Run specific scenario (1: Normal, 2: High Temp, 3: Low Inventory)')
    parser.add_argument('--continuous', action='store_true', 
                       help='Run continuous demo')
    parser.add_argument('--duration', type=int, default=300,
                       help='Duration for continuous demo (seconds)')
    parser.add_argument('--check', action='store_true',
                       help='Check services only')
    
    args = parser.parse_args()
    
    runner = DemoRunner()
    
    if args.check:
        runner.check_services()
    elif args.continuous:
        runner.run_continuous_demo(duration=args.duration)
    elif args.scenario == 1:
        runner.scenario_normal_operations()
    elif args.scenario == 2:
        runner.scenario_high_temperature()
    elif args.scenario == 3:
        runner.scenario_low_inventory()
    else:
        # Show menu
        print("\n" + "="*60)
        print("🎬 ERP AI SYSTEM - DEMO SCENARIOS")
        print("="*60)
        print("\nAvailable scenarios:")
        print("  1. Normal Operations")
        print("  2. High Temperature Alert")
        print("  3. Low Inventory Alert")
        print("  4. Continuous Demo (5 minutes)")
        print("  5. Check Services")
        print("  0. Exit")
        print()
        
        choice = input("Select scenario (0-5): ").strip()
        
        if choice == '1':
            runner.scenario_normal_operations()
        elif choice == '2':
            runner.scenario_high_temperature()
        elif choice == '3':
            runner.scenario_low_inventory()
        elif choice == '4':
            runner.run_continuous_demo(duration=300)
        elif choice == '5':
            runner.check_services()
        elif choice == '0':
            print("👋 Goodbye!")
        else:
            print("❌ Invalid choice")


if __name__ == '__main__':
    main()
