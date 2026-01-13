#!/usr/bin/env python3
"""
Service Health Check Script
Verifies all Phase 2 services are running correctly
"""

import sys
import time
import socket
import subprocess
from typing import List, Tuple


def check_port(host: str, port: int, service: str) -> Tuple[bool, str]:
    """Check if a port is open"""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(2)
        result = sock.connect_ex((host, port))
        sock.close()
        if result == 0:
            return True, f"✅ {service} is running on {host}:{port}"
        else:
            return False, f"❌ {service} is NOT running on {host}:{port}"
    except Exception as e:
        return False, f"❌ {service} check failed: {str(e)}"


def check_docker_container(container_name: str) -> Tuple[bool, str]:
    """Check if Docker container is running"""
    try:
        result = subprocess.run(
            ["docker", "inspect", "-f", "{{.State.Running}}", container_name],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0 and result.stdout.strip() == "true":
            return True, f"✅ Container '{container_name}' is running"
        else:
            return False, f"❌ Container '{container_name}' is NOT running"
    except subprocess.TimeoutExpired:
        return False, f"❌ Timeout checking container '{container_name}'"
    except FileNotFoundError:
        return False, "❌ Docker command not found"
    except Exception as e:
        return False, f"❌ Error checking container '{container_name}': {str(e)}"


def main():
    print("=" * 60)
    print("🔍 ERP AI System - Service Health Check")
    print("=" * 60)
    print()
    
    all_healthy = True
    
    # Check Docker containers
    print("📦 Checking Docker Containers...")
    containers = [
        "erp_mosquitto",
        "erp_mysql",
        "erp_timescaledb",
        "erp_nodered",
        "erp_grafana"
    ]
    
    for container in containers:
        success, message = check_docker_container(container)
        print(f"  {message}")
        if not success:
            all_healthy = False
    
    print()
    
    # Check service ports
    print("🔌 Checking Service Ports...")
    services = [
        ("localhost", 1883, "Mosquitto MQTT"),
        ("localhost", 9001, "Mosquitto WebSocket"),
        ("localhost", 3306, "MySQL"),
        ("localhost", 5433, "TimescaleDB"),
        ("localhost", 1880, "Node-RED"),
        ("localhost", 3000, "Grafana"),
    ]
    
    for host, port, service in services:
        success, message = check_port(host, port, service)
        print(f"  {message}")
        if not success:
            all_healthy = False
    
    print()
    
    # Check FastAPI (optional, might not be running)
    print("🚀 Checking FastAPI Backend...")
    success, message = check_port("localhost", 8000, "FastAPI")
    print(f"  {message}")
    if not success:
        print("  ℹ️  Note: FastAPI needs to be started manually")
    
    print()
    print("=" * 60)
    
    if all_healthy:
        print("✅ All critical services are healthy!")
        print()
        print("🎯 Quick Access:")
        print("  - API Docs: http://localhost:8000/api/docs")
        print("  - Grafana: http://localhost:3000 (admin/admin)")
        print("  - Node-RED: http://localhost:1880")
        print()
        return 0
    else:
        print("⚠️  Some services are not running!")
        print()
        print("🔧 Troubleshooting:")
        print("  1. Start services: cd docker && docker-compose up -d")
        print("  2. Check logs: docker-compose logs -f")
        print("  3. Restart services: docker-compose restart")
        print()
        return 1


if __name__ == "__main__":
    sys.exit(main())
