#!/usr/bin/env python3
"""
Script to manage optimization jobs
"""

import sys
import os
from datetime import datetime, timedelta

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from kmrl.core.database import SessionLocal
from kmrl.models.database_setup import Job

def check_stuck_jobs():
    """Check for jobs that have been running too long"""
    db = SessionLocal()
    try:
        # Find jobs running for more than 30 minutes
        cutoff_time = datetime.utcnow() - timedelta(minutes=30)
        stuck_jobs = db.query(Job).filter(
            Job.status == 'running',
            Job.created_at < cutoff_time
        ).all()
        
        if stuck_jobs:
            print("⚠️  Found potentially stuck jobs:")
            print("=" * 60)
            for job in stuck_jobs:
                duration = datetime.utcnow() - job.created_at
                print(f"Job ID: {job.job_id}")
                print(f"Running for: {duration}")
                print(f"Created: {job.created_at}")
                print("-" * 40)
        else:
            print("✅ No stuck jobs found")
            
    except Exception as e:
        print(f"❌ Error checking stuck jobs: {e}")
    finally:
        db.close()

def cancel_job(job_id):
    """Cancel a running job"""
    db = SessionLocal()
    try:
        job = db.query(Job).filter(Job.job_id == job_id).first()
        if job and job.status == 'running':
            job.status = 'cancelled'
            job.result = '{"error": "Job cancelled by user"}'
            db.commit()
            print(f"✅ Job {job_id} cancelled successfully")
        else:
            print(f"❌ Job {job_id} not found or not running")
    except Exception as e:
        print(f"❌ Error cancelling job: {e}")
        db.rollback()
    finally:
        db.close()

def start_new_optimization():
    """Start a new optimization job with sample data"""
    import requests
    
    # Sample optimization request
    data = {
        "date": "2025-09-13",
        "required_inducted": 5
    }
    
    try:
        response = requests.post('http://127.0.0.1:5000/start-true-optimize', json=data)
        if response.status_code == 202:
            result = response.json()
            print(f"✅ New optimization job started: {result['job_id']}")
            return result['job_id']
        else:
            print(f"❌ Failed to start optimization: {response.text}")
    except Exception as e:
        print(f"❌ Error starting optimization: {e}")
    
    return None

if __name__ == '__main__':
    print("🔧 Job Management Tool")
    print("=" * 30)
    
    # Check for stuck jobs
    check_stuck_jobs()
    print()
    
    # Ask user what they want to do
    print("Options:")
    print("1. Cancel stuck job: 3d691a10-84ec-4c46-8c77-56b0e8386d12")
    print("2. Start a new optimization job")
    print("3. Just show status")
    
    choice = input("\nEnter your choice (1-3): ").strip()
    
    if choice == "1":
        cancel_job("3d691a10-84ec-4c46-8c77-56b0e8386d12")
    elif choice == "2":
        start_new_optimization()
    elif choice == "3":
        print("Current job status shown above.")
    else:
        print("Invalid choice.")
