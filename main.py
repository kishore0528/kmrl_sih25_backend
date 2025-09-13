#!/usr/bin/env python3
"""
KMRL Train Induction System - Main Entry Point

This is the main entry point for the KMRL Train Induction System.
It provides a command-line interface to run various components of the system.
"""

import sys
import os
import argparse
from pathlib import Path

# Add the src directory to the path
sys.path.insert(0, str(Path(__file__).parent / "src"))

def main():
    parser = argparse.ArgumentParser(description='KMRL Train Induction System')
    parser.add_argument('command', choices=['setup', 'api', 'generate-data', 'retrain'], 
                       help='Command to run')
    parser.add_argument('--host', default='0.0.0.0', help='Host for API server')
    parser.add_argument('--port', type=int, default=5000, help='Port for API server')
    parser.add_argument('--debug', action='store_true', help='Enable debug mode')
    
    args = parser.parse_args()
    
    if args.command == 'setup':
        from kmrl.main import initial_setup
        initial_setup()
    elif args.command == 'api':
        from kmrl.api.app import app
        app.run(host=args.host, port=args.port, debug=args.debug)
    elif args.command == 'generate-data':
        from kmrl.scripts.synthetic_data_generator import generate_synthetic_data
        generate_synthetic_data()
    elif args.command == 'retrain':
        from kmrl.scripts.retrain_model import run_retraining_pipeline
        run_retraining_pipeline()

if __name__ == '__main__':
    main()
