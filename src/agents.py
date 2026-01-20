import random
import time
from typing import Dict, List, Any

class BaseAgent:
    def __init__(self, name: str, role: str):
        self.name = name
        self.role = role

    def analyze(self, log: Dict[str, Any]) -> Dict[str, Any]:
        """Base analysis method"""
        return {"agent": self.name, "verdict": "neutral", "confidence": 0.0, "reason": "No logic implemented"}

class NetworkAgent(BaseAgent):
    def analyze(self, log: Dict[str, Any]) -> Dict[str, Any]:
        # Simulate Network Analysis
        time.sleep(0.1)  # Simulate processing
        ip = log.get("source_ip", "0.0.0.0")
        
        # Simple heuristics for simulation
        if log.get("event_type") == "firewall_drop":
            return {
                "agent": self.name,
                "verdict": "suspicious",
                "confidence": 0.85,
                "reason": f"High volume of dropped packets from {ip}"
            }
        elif log.get("event_type") == "port_scan":
            return {
                "agent": self.name,
                "verdict": "malicious",
                "confidence": 0.95,
                "reason": f"Port scan detected from {ip}"
            }
        return {"agent": self.name, "verdict": "safe", "confidence": 0.9, "reason": "Normal traffic pattern"}

class IdentityAgent(BaseAgent):
    def analyze(self, log: Dict[str, Any]) -> Dict[str, Any]:
        time.sleep(0.1)
        user = log.get("user", "unknown")
        
        if log.get("event_type") == "failed_login":
            return {
                "agent": self.name,
                "verdict": "suspicious",
                "confidence": 0.75,
                "reason": f"Multiple failed logins for {user}"
            }
        elif log.get("event_type") == "impossible_travel":
             return {
                "agent": self.name,
                "verdict": "malicious",
                "confidence": 0.99,
                "reason": f"Impossible travel detected for {user}"
            }
        return {"agent": self.name, "verdict": "safe", "confidence": 0.8, "reason": "Valid credentials"}

class ThreatIntelAgent(BaseAgent):
    def analyze(self, log: Dict[str, Any]) -> Dict[str, Any]:
        time.sleep(0.1)
        ip = log.get("source_ip", "")
        
        # Mock Threat Intel DB
        malicious_ips = ["192.168.1.100", "10.0.0.55"] 
        
        if ip in malicious_ips or log.get("is_known_malicious"):
             return {
                "agent": self.name,
                "verdict": "malicious",
                "confidence": 0.99,
                "reason": f"IP {ip} found in global blocklist"
            }
        
        return {"agent": self.name, "verdict": "neutral", "confidence": 0.5, "reason": "No threat intel matches"}

class CoordinatorAgent(BaseAgent):
    def aggregage_votes(self, votes: List[Dict[str, Any]]) -> Dict[str, Any]:
        score = 0
        reasons = []
        
        for vote in votes:
            if vote["verdict"] == "malicious":
                score += 2
            elif vote["verdict"] == "suspicious":
                score += 1
            reasons.append(f"{vote['agent']}: {vote['reason']}")
            
        final_verdict = "SAFE"
        action = "MONITOR"
        
        if score >= 3:
            final_verdict = "CRITICAL"
            action = "BLOCK_IP_AND_DISABLE_USER"
        elif score >= 1:
            final_verdict = "WARNING"
            action = "FLAG_FOR_REVIEW"
            
        return {
            "final_verdict": final_verdict,
            "action": action,
            "details": reasons,
            "score": score
        }
