#!/usr/bin/env python3
import argparse
import requests
import json
import time
from typing import List, Dict, Any, Optional
import sys

class ReconTool:
    def __init__(self):
        self.base_url = "https://api.intigriti.com"
        
    def search_programs(self, query: str) -> List[Dict[str, Any]]:
        """Search for bug bounty programs"""
        url = f"{self.base_url}/programs"
        params = {"search": query}
        try:
            response = requests.get(url, params=params)
            response.raise_for_status()
            return response.json().get('data', [])
        except Exception as e:
            print(f"Error searching programs: {e}")
            return []
    
    def get_program_details(self, program_id: str) -> Dict[str, Any]:
        """Get detailed information about a specific program"""
        url = f"{self.base_url}/programs/{program_id}"
        try:
            response = requests.get(url)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Error getting program details: {e}")
            return {}
    
    def list_open_bounties(self) -> List[Dict[str, Any]]:
        """List all open bounties across programs"""
        url = f"{self.base_url}/bounties"
        try:
            response = requests.get(url)
            response.raise_for_status()
            return response.json().get('data', [])
        except Exception as e:
            print(f"Error listing bounties: {e}")
            return []
    
    def get_bounty_details(self, bounty_id: str) -> Dict[str, Any]:
        """Get detailed information about a specific bounty"""
        url = f"{self.base_url}/bounties/{bounty_id}"
        try:
            response = requests.get(url)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Error getting bounty details: {e}")
            return {}
    
    def submit_report(self, program_id: str, title: str, description: str, severity: str, 
                      attachments: Optional[List[str]] = None) -> Dict[str, Any]:
        """Submit a vulnerability report"""
        url = f"{self.base_url}/programs/{program_id}/reports"
        payload = {
            "title": title,
            "description": description,
            "severity": severity,
            "attachments": attachments or []
        }
        try:
            response = requests.post(url, json=payload)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Error submitting report: {e}")
            return {}
    
    def get_my_reports(self) -> List[Dict[str, Any]]:
        """Get all reports submitted by the user"""
        url = f"{self.base_url}/reports"
        try:
            response = requests.get(url)
            response.raise_for_status()
            return response.json().get('data', [])
        except Exception as e:
            print(f"Error getting reports: {e}")
            return []
    
    def get_report_status(self, report_id: str) -> Dict[str, Any]:
        """Get status of a specific report"""
        url = f"{self.base_url}/reports/{report_id}"
        try:
            response = requests.get(url)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Error getting report status: {e}")
            return {}

def main():
    parser = argparse.ArgumentParser(description='Intigriti Recon Tool')
    parser.add_argument('--search', type=str, help='Search for programs')
    parser.add_argument('--program', type=str, help='Get program details')
    parser.add_argument('--bounties', action='store_true', help='List open bounties')
    parser.add_argument('--bounty', type=str, help='Get bounty details')
    parser.add_argument('--submit', action='store_true', help='Submit a report')
    parser.add_argument('--reports', action='store_true', help='Get my reports')
    parser.add_argument('--status', type=str, help='Get report status')
    
    args = parser.parse_args()
    
    tool = ReconTool()
    
    if args.search:
        programs = tool.search_programs(args.search)
        if programs:
            print(f"Found {len(programs)} programs:")
            for program in programs:
                print(f"- {program.get('name')} (ID: {program.get('id')})")
        else:
            print("No programs found.")
    
    elif args.program:
        program = tool.get_program_details(args.program)
        if program:
            print(f"Program: {program.get('name')}")
            print(f"Scope: {program.get('scope')}")
            print(f"Reward Range: {program.get('min_bounty')} - {program.get('max_bounty')}")
        else:
            print("Program not found.")
    
    elif args.bounties:
        bounties = tool.list_open_bounties()
        if bounties:
            print(f"Found {len(bounties)} open bounties:")
            for bounty in bounties:
                print(f"- {bounty.get('title')} ({bounty.get('reward')} points)")
        else:
            print("No open bounties found.")
    
    elif args.bounty:
        bounty = tool.get_bounty_details(args.bounty)
        if bounty:
            print(f"Bounty: {bounty.get('title')}")
            print(f"Reward: {bounty.get('reward')} points")
            print(f"Description: {bounty.get('description')}")
        else:
            print("Bounty not found.")
    
    elif args.submit:
        print("Submit functionality not yet implemented.")
    
    elif args.reports:
        reports = tool.get_my_reports()
        if reports:
            print(f"Found {len(reports)} reports:")
            for report in reports:
                print(f"- {report.get('title')} (Status: {report.get('status')})")
        else:
            print("No reports found.")
    
    elif args.status:
        report = tool.get_report_status(args.status)
        if report:
            print(f"Report: {report.get('title')}")
            print(f"Status: {report.get('status')}")
            print(f"Created: {report.get('created_at')}")
        else:
            print("Report not found.")
    
    else:
        parser.print_help()

if __name__ == "__main__":
    main()