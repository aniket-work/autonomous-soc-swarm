import random
import time
from typing import Generator, Dict, Any

class LogGenerator:
    def __init__(self):
        self.ips = ["192.168.1.5", "10.0.0.2", "172.16.0.22", "192.168.1.100", "10.0.0.55"]
        self.users = ["alice", "bob", "admin", "service_account"]
        self.event_types = ["login_success", "failed_login", "file_access", "api_call", "firewall_drop", "port_scan", "impossible_travel"]

    def generate_stream(self, count: int = 50) -> Generator[Dict[str, Any], None, None]:
        for _ in range(count):
            event_type = random.choice(self.event_types)
            # Add some malicious bias
            if random.random() < 0.2:
                event_type = random.choice(["port_scan", "impossible_travel", "failed_login"])
                
            log = {
                "timestamp": time.time(),
                "source_ip": random.choice(self.ips),
                "user": random.choice(self.users),
                "event_type": event_type,
                "is_known_malicious": random.random() < 0.05
            }
            yield log
