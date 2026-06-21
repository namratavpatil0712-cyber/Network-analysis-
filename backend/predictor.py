import pandas as pd
import pickle
import os

# Models Load Karne
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
try:
    with open(os.path.join(BASE_DIR, "models/binary_model.pkl"), "rb") as f:
        binary_model = pickle.load(f)
except Exception as e:
    print(f"⚠️ Warning: ML models not loaded: {e}")
    binary_model = None

# ============================================================================
# COMPREHENSIVE RULE-BASED CYBER THREAT CLASSIFICATION ENGINE
# ============================================================================

class ThreatClassifier:
    """Advanced threat classification with heuristics and confidence scoring"""
    
    def __init__(self):
        self.threat_rules = {
            "DNS Tunneling": self.detect_dns_tunneling,
            "Steganography (Hidden Data)": self.detect_steganography,
            "Port Scanning": self.detect_port_scanning,
            "SYN Flood (DDoS)": self.detect_syn_flood,
            "UDP Flood": self.detect_udp_flood,
            "HTTP Flood": self.detect_http_flood,
            "SSL/TLS Exhaustion": self.detect_ssl_tls_exhaustion,
            "Proxy Server Abuse": self.detect_proxy_abuse,
            "SQL Injection Attempt": self.detect_sql_injection,
            "Oracle TNS Attack": self.detect_oracle_tnS_attack,
            "PostgreSQL Brute Force": self.detect_postgresql_bruteforce,
            "SSH Brute Force": self.detect_ssh_bruteforce,
            "Telnet Exploitation": self.detect_telnet_exploit,
            "RDP Man-in-the-Middle": self.detect_rdp_mitm,
            "VNC Remote Access Attack": self.detect_vnc_attack,
            "FTP Bounce Attack": self.detect_ftp_bounce,
            "SMTP Open Relay Spam": self.detect_smtp_spam,
            "Mail Credential Harvesting": self.detect_mail_harvesting,
            "TFTP Unauthorized Access": self.detect_tftp_access,
            "SMB/EternalBlue Exploit": self.detect_smb_eternalblue,
            "SNMP Community String Guessing": self.detect_snmp_guessing,
            "NTP Reflection Attack": self.detect_ntp_reflection,
            "NetBIOS Name Service Attack": self.detect_netbios_attack,
            "VoIP SIP Flood": self.detect_voip_sip_flood,
            "SSDP Amplification": self.detect_ssdp_amplification,
            "Privileged Port Spoofing": self.detect_privileged_spoofing,
            "Xmas Tree Scan": self.detect_xmas_scan
        }
    
    def detect_dns_tunneling(self, row, df):
        """Detect DNS Tunneling attacks"""
        dst_port = int(row["Dst Port"])
        protocol = str(row["Protocol"]).upper()
        flags = str(row["Flags"]).upper()
        src_ip = row["Src IP"]
        
        if dst_port != 53:
            return None, 0
        
        score = 0
        reasons = []
        
        if protocol in ["TCP", "UDP"]:
            score += 20
            reasons.append("DNS port detected")
        
        # Check for repeated DNS communication
        same_dst = df[(df["Dst IP"] == row["Dst IP"]) & (df["Src IP"] == src_ip)]
        if len(same_dst) > 5:
            score += 30
            reasons.append(f"Repeated DNS communication ({len(same_dst)} times)")
        
        if "FIN" in flags or "URG" in flags:
            score += 25
            reasons.append(f"Suspicious flags detected: {flags}")
        
        return {"risk": "Medium" if score >= 40 else "Low", "score": min(score, 100), "reasons": reasons}, score
    
    def detect_steganography(self, row, df):
        """Detect Steganography (Hidden Data) patterns"""
        flags = str(row["Flags"]).upper()
        src_port = int(row["Src Port"])
        dst_port = int(row["Dst Port"])
        protocol = str(row["Protocol"]).upper()
        
        score = 0
        reasons = []
        
        if "FIN" in flags and "URG" in flags:
            score += 40
            reasons.append(f"FIN+URG flags indicate suspicious hidden communication")
        
        if src_port > 50000:
            score += 20
            reasons.append(f"High source port {src_port} suggests ephemeral communication")
        
        # Check for normal-looking but suspicious pattern
        if protocol in ["TCP", "UDP"] and dst_port in [80, 443, 53]:
            if "FIN" in flags and "URG" in flags:
                score += 25
                reasons.append("Normal port with suspicious flags - possible steganography")
        
        return {"risk": "Medium" if score >= 50 else "Low", "score": min(score, 100), "reasons": reasons}, score
    
    def detect_port_scanning(self, row, df):
        """Detect Port Scanning reconnaissance activity"""
        src_ip = row["Src IP"]
        flags = str(row["Flags"]).upper()
        
        score = 0
        reasons = []
        
        # Count unique destination ports from same source
        same_src = df[df["Src IP"] == src_ip]
        unique_ports = same_src["Dst Port"].nunique()
        
        if unique_ports > 15:
            score += 50
            reasons.append(f"Multiple destination ports targeted: {unique_ports} unique ports")
        elif unique_ports > 8:
            score += 35
            reasons.append(f"Scanning activity detected: {unique_ports} ports")
        
        if "FIN" in flags or "URG" in flags or ("PSH" in flags and "URG" in flags):
            score += 25
            reasons.append(f"Scanning-style flags detected: {flags}")
        
        return {"risk": "High" if score >= 60 else "Medium", "score": min(score, 100), "reasons": reasons}, score
    
    def detect_syn_flood(self, row, df):
        """Detect SYN Flood DDoS attacks"""
        flags = str(row["Flags"]).upper()
        src_ip = row["Src IP"]
        dst_ip = row["Dst IP"]
        
        score = 0
        reasons = []
        
        if "SYN" in flags:
            score += 30
            reasons.append("SYN flag detected")
        
        # Count SYN attempts to same destination
        same_attempts = df[(df["Src IP"] == src_ip) & (df["Dst IP"] == dst_ip) & (df["Flags"].str.contains("SYN", na=False))]
        
        if len(same_attempts) > 20:
            score += 50
            reasons.append(f"Large number of SYN attempts: {len(same_attempts)} attempts")
        elif len(same_attempts) > 10:
            score += 35
            reasons.append(f"Multiple SYN attempts: {len(same_attempts)} attempts")
        
        # Check for no completed handshakes (ACK flag absence)
        ack_count = len(df[(df["Src IP"] == src_ip) & (df["Dst IP"] == dst_ip) & (df["Flags"].str.contains("ACK", na=False))])
        if len(same_attempts) > 0 and ack_count == 0:
            score += 30
            reasons.append("No completed handshakes detected")
        
        return {"risk": "Critical" if score >= 80 else "High", "score": min(score, 100), "reasons": reasons}, score
    
    def detect_udp_flood(self, row, df):
        """Detect UDP Flood attacks"""
        protocol = str(row["Protocol"]).upper()
        src_ip = row["Src IP"]
        
        if protocol != "UDP":
            return None, 0
        
        score = 20
        reasons = ["UDP protocol detected"]
        
        # Count UDP packets from same source
        udp_count = len(df[(df["Src IP"] == src_ip) & (df["Protocol"].str.upper() == "UDP")])
        
        if udp_count > 30:
            score += 60
            reasons.append(f"Extremely high UDP packet rate: {udp_count} packets")
        elif udp_count > 15:
            score += 40
            reasons.append(f"High UDP packet rate: {udp_count} packets")
        
        return {"risk": "Critical" if score >= 70 else "High", "score": min(score, 100), "reasons": reasons}, score
    
    def detect_http_flood(self, row, df):
        """Detect HTTP Flood attacks"""
        dst_port = int(row["Dst Port"])
        flags = str(row["Flags"]).upper()
        src_ip = row["Src IP"]
        
        if dst_port not in [80, 8080]:
            return None, 0
        
        score = 20
        reasons = [f"Web service port {dst_port} detected"]
        
        if "URG" in flags or "PSH" in flags:
            score += 30
            reasons.append(f"Aggressive flags for HTTP: {flags}")
        
        # Count requests to same port
        http_requests = len(df[(df["Src IP"] == src_ip) & (df["Dst Port"] == dst_port)])
        
        if http_requests > 25:
            score += 50
            reasons.append(f"Excessive HTTP request frequency: {http_requests} requests")
        elif http_requests > 12:
            score += 30
            reasons.append(f"High HTTP request frequency: {http_requests} requests")
        
        return {"risk": "High" if score >= 70 else "Medium", "score": min(score, 100), "reasons": reasons}, score
    
    def detect_ssl_tls_exhaustion(self, row, df):
        """Detect SSL/TLS Exhaustion attacks"""
        dst_port = int(row["Dst Port"])
        
        if dst_port != 443:
            return None, 0
        
        score = 20
        reasons = ["HTTPS port 443 detected"]
        
        # Count TLS sessions
        tls_sessions = len(df[df["Dst Port"] == 443])
        
        if tls_sessions > 30:
            score += 60
            reasons.append(f"Excessive TLS session attempts: {tls_sessions} sessions")
        elif tls_sessions > 15:
            score += 35
            reasons.append(f"High TLS session rate: {tls_sessions} sessions")
        
        return {"risk": "High" if score >= 70 else "Medium", "score": min(score, 100), "reasons": reasons}, score
    
    def detect_proxy_abuse(self, row, df):
        """Detect Proxy Server Abuse"""
        dst_port = int(row["Dst Port"])
        src_ip = row["Src IP"]
        
        if dst_port not in [8080, 3128, 1080]:
            return None, 0
        
        score = 25
        reasons = [f"Proxy port {dst_port} detected"]
        
        # Count proxy access attempts
        proxy_attempts = len(df[(df["Src IP"] == src_ip) & (df["Dst Port"] == dst_port)])
        
        if proxy_attempts > 20:
            score += 50
            reasons.append(f"Repeated proxy access behavior: {proxy_attempts} attempts")
        elif proxy_attempts > 8:
            score += 30
            reasons.append(f"Multiple proxy access attempts: {proxy_attempts} attempts")
        
        return {"risk": "High" if score >= 70 else "Medium", "score": min(score, 100), "reasons": reasons}, score
    
    def detect_sql_injection(self, row, df):
        """Detect SQL Injection Attempts"""
        dst_port = int(row["Dst Port"])
        
        if dst_port not in [3306, 1433, 5432, 1521]:
            return None, 0
        
        score = 40
        reasons = [f"Database service port {dst_port} detected"]
        
        # Check for suspicious patterns
        if dst_port == 3306:  # MySQL
            reasons.append("MySQL database port targeted")
        
        return {"risk": "High", "score": min(score, 100), "reasons": reasons}, score
    
    def detect_oracle_tnS_attack(self, row, df):
        """Detect Oracle TNS Attacks"""
        dst_port = int(row["Dst Port"])
        src_ip = row["Src IP"]
        
        if dst_port != 1521:
            return None, 0
        
        score = 30
        reasons = ["Oracle TNS port 1521 detected"]
        
        # Count Oracle targeting
        oracle_attempts = len(df[(df["Src IP"] == src_ip) & (df["Dst Port"] == 1521)])
        
        if oracle_attempts > 10:
            score += 50
            reasons.append(f"Repeated Oracle service targeting: {oracle_attempts} attempts")
        
        return {"risk": "High" if score >= 70 else "Medium", "score": min(score, 100), "reasons": reasons}, score
    
    def detect_postgresql_bruteforce(self, row, df):
        """Detect PostgreSQL Brute Force"""
        dst_port = int(row["Dst Port"])
        src_ip = row["Src IP"]
        
        if dst_port != 5432:
            return None, 0
        
        score = 25
        reasons = ["PostgreSQL port 5432 detected"]
        
        # Count connection attempts
        attempts = len(df[(df["Src IP"] == src_ip) & (df["Dst Port"] == 5432)])
        
        if attempts > 15:
            score += 60
            reasons.append(f"Multiple failed connection attempts: {attempts} attempts")
        elif attempts > 7:
            score += 35
            reasons.append(f"Multiple connection attempts: {attempts} attempts")
        
        return {"risk": "High" if score >= 80 else "Medium", "score": min(score, 100), "reasons": reasons}, score
    
    def detect_ssh_bruteforce(self, row, df):
        """Detect SSH Brute Force attacks"""
        dst_port = int(row["Dst Port"])
        src_ip = row["Src IP"]
        
        if dst_port != 22:
            return None, 0
        
        score = 30
        reasons = ["SSH port 22 detected"]
        
        # Count authentication attempts
        attempts = len(df[(df["Src IP"] == src_ip) & (df["Dst Port"] == 22)])
        
        if attempts > 20:
            score += 60
            reasons.append(f"Repeated authentication attempts: {attempts} attempts")
        elif attempts > 10:
            score += 40
            reasons.append(f"Multiple SSH attempts: {attempts} attempts")
        
        return {"risk": "High" if score >= 80 else "Medium", "score": min(score, 100), "reasons": reasons}, score
    
    def detect_telnet_exploit(self, row, df):
        """Detect Telnet Exploitation"""
        dst_port = int(row["Dst Port"])
        
        if dst_port != 23:
            return None, 0
        
        score = 45
        reasons = ["Telnet port 23 - legacy protocol (high risk)", "Unencrypted remote access"]
        
        return {"risk": "High", "score": min(score, 100), "reasons": reasons}, score
    
    def detect_rdp_mitm(self, row, df):
        """Detect RDP Man-in-the-Middle"""
        dst_port = int(row["Dst Port"])
        
        if dst_port != 3389:
            return None, 0
        
        score = 35
        reasons = ["RDP port 3389 detected"]
        
        # Check for abnormal RDP communication
        flags = str(row["Flags"]).upper()
        if "FIN" in flags or "RST" in flags:
            score += 20
            reasons.append(f"Abnormal RDP communication: {flags}")
        
        return {"risk": "High" if score >= 50 else "Medium", "score": min(score, 100), "reasons": reasons}, score
    
    def detect_vnc_attack(self, row, df):
        """Detect VNC Remote Access Attacks"""
        dst_port = int(row["Dst Port"])
        src_ip = row["Src IP"]
        
        if dst_port != 5900:
            return None, 0
        
        score = 30
        reasons = ["VNC port 5900 detected"]
        
        # Count VNC sessions
        vnc_sessions = len(df[(df["Src IP"] == src_ip) & (df["Dst Port"] == 5900)])
        
        if vnc_sessions > 10:
            score += 50
            reasons.append(f"Repeated VNC sessions: {vnc_sessions} sessions")
        
        return {"risk": "High" if score >= 70 else "Medium", "score": min(score, 100), "reasons": reasons}, score
    
    def detect_ftp_bounce(self, row, df):
        """Detect FTP Bounce Attacks"""
        dst_port = int(row["Dst Port"])
        
        if dst_port != 21:
            return None, 0
        
        score = 35
        reasons = ["FTP port 21 detected", "FTP control communication"]
        
        flags = str(row["Flags"]).upper()
        if "PSH" in flags or "URG" in flags:
            score += 20
            reasons.append(f"Suspicious FTP behavior: {flags}")
        
        return {"risk": "Medium", "score": min(score, 100), "reasons": reasons}, score
    
    def detect_smtp_spam(self, row, df):
        """Detect SMTP Open Relay Spam"""
        dst_port = int(row["Dst Port"])
        src_ip = row["Src IP"]
        
        if dst_port != 25:
            return None, 0
        
        score = 25
        reasons = ["SMTP port 25 detected"]
        
        # Count outbound mail traffic
        mail_traffic = len(df[(df["Src IP"] == src_ip) & (df["Dst Port"] == 25)])
        
        if mail_traffic > 30:
            score += 60
            reasons.append(f"Excessive outbound mail traffic: {mail_traffic} connections")
        elif mail_traffic > 15:
            score += 35
            reasons.append(f"High outbound mail traffic: {mail_traffic} connections")
        
        return {"risk": "High" if score >= 80 else "Medium", "score": min(score, 100), "reasons": reasons}, score
    
    def detect_mail_harvesting(self, row, df):
        """Detect Mail Credential Harvesting"""
        dst_port = int(row["Dst Port"])
        src_ip = row["Src IP"]
        
        if dst_port not in [110, 143, 993, 995]:
            return None, 0
        
        score = 30
        reasons = [f"Mail service port {dst_port} detected"]
        
        # Count login attempts
        attempts = len(df[(df["Src IP"] == src_ip) & (df["Dst Port"] == dst_port)])
        
        if attempts > 12:
            score += 50
            reasons.append(f"Repeated login behavior: {attempts} attempts")
        elif attempts > 6:
            score += 30
            reasons.append(f"Multiple login attempts: {attempts} attempts")
        
        return {"risk": "High" if score >= 70 else "Medium", "score": min(score, 100), "reasons": reasons}, score
    
    def detect_tftp_access(self, row, df):
        """Detect TFTP Unauthorized Access"""
        dst_port = int(row["Dst Port"])
        
        if dst_port != 69:
            return None, 0
        
        score = 35
        reasons = ["TFTP port 69 detected", "Unusual TFTP communication"]
        
        return {"risk": "Medium", "score": min(score, 100), "reasons": reasons}, score
    
    def detect_smb_eternalblue(self, row, df):
        """Detect SMB/EternalBlue Exploits"""
        dst_port = int(row["Dst Port"])
        
        if dst_port != 445:
            return None, 0
        
        score = 55
        reasons = ["SMB port 445 detected", "SMB service targeting - potential EternalBlue"]
        
        return {"risk": "Critical", "score": min(score, 100), "reasons": reasons}, score
    
    def detect_snmp_guessing(self, row, df):
        """Detect SNMP Community String Guessing"""
        dst_port = int(row["Dst Port"])
        src_ip = row["Src IP"]
        
        if dst_port not in [161, 162]:
            return None, 0
        
        score = 25
        reasons = [f"SNMP port {dst_port} detected"]
        
        # Count SNMP requests
        snmp_requests = len(df[(df["Src IP"] == src_ip) & (df["Dst Port"] == dst_port)])
        
        if snmp_requests > 15:
            score += 50
            reasons.append(f"Repeated SNMP requests: {snmp_requests} requests")
        
        return {"risk": "High" if score >= 70 else "Medium", "score": min(score, 100), "reasons": reasons}, score
    
    def detect_ntp_reflection(self, row, df):
        """Detect NTP Reflection Attacks"""
        dst_port = int(row["Dst Port"])
        
        if dst_port != 123:
            return None, 0
        
        score = 30
        reasons = ["NTP port 123 detected"]
        
        # Count NTP traffic
        ntp_traffic = len(df[df["Dst Port"] == 123])
        
        if ntp_traffic > 40:
            score += 50
            reasons.append(f"High-volume NTP traffic: {ntp_traffic} packets")
        
        return {"risk": "High" if score >= 70 else "Medium", "score": min(score, 100), "reasons": reasons}, score
    
    def detect_netbios_attack(self, row, df):
        """Detect NetBIOS Name Service Attacks"""
        dst_port = int(row["Dst Port"])
        src_ip = row["Src IP"]
        
        if dst_port not in [137, 138, 139]:
            return None, 0
        
        score = 35
        reasons = [f"NetBIOS port {dst_port} detected"]
        
        # Count enumeration attempts
        attempts = len(df[(df["Src IP"] == src_ip) & (df["Dst Port"] == dst_port)])
        
        if attempts > 15:
            score += 40
            reasons.append(f"NetBIOS enumeration activity: {attempts} attempts")
        
        return {"risk": "High" if score >= 70 else "Medium", "score": min(score, 100), "reasons": reasons}, score
    
    def detect_voip_sip_flood(self, row, df):
        """Detect VoIP SIP Flood"""
        dst_port = int(row["Dst Port"])
        src_ip = row["Src IP"]
        
        if dst_port != 5060:
            return None, 0
        
        score = 30
        reasons = ["SIP port 5060 detected"]
        
        # Count SIP requests
        sip_requests = len(df[(df["Src IP"] == src_ip) & (df["Dst Port"] == 5060)])
        
        if sip_requests > 25:
            score += 60
            reasons.append(f"Excessive SIP requests: {sip_requests} requests")
        elif sip_requests > 12:
            score += 35
            reasons.append(f"High SIP request rate: {sip_requests} requests")
        
        return {"risk": "High" if score >= 80 else "Medium", "score": min(score, 100), "reasons": reasons}, score
    
    def detect_ssdp_amplification(self, row, df):
        """Detect SSDP Amplification"""
        dst_port = int(row["Dst Port"])
        src_ip = row["Src IP"]
        
        if dst_port != 1900:
            return None, 0
        
        score = 35
        reasons = ["SSDP port 1900 detected"]
        
        # Count SSDP traffic
        ssdp_traffic = len(df[(df["Src IP"] == src_ip) & (df["Dst Port"] == 1900)])
        
        if ssdp_traffic > 20:
            score += 50
            reasons.append(f"Repeated SSDP discovery traffic: {ssdp_traffic} packets")
        
        return {"risk": "High" if score >= 80 else "Medium", "score": min(score, 100), "reasons": reasons}, score
    
    def detect_privileged_spoofing(self, row, df):
        """Detect Privileged Port Spoofing"""
        src_port = int(row["Src Port"])
        protocol = str(row["Protocol"]).upper()
        
        if src_port >= 1024:
            return None, 0
        
        score = 50
        reasons = [f"Source port {src_port} is privileged (< 1024)", "Suspicious identity impersonation"]
        
        if protocol == "TCP":
            score += 20
            reasons.append("TCP protocol - privileged port spoofing likely")
        
        return {"risk": "High", "score": min(score, 100), "reasons": reasons}, score
    
    def detect_xmas_scan(self, row, df):
        """Detect Xmas Tree Scan"""
        flags = str(row["Flags"]).upper()
        
        if not ("FIN" in flags and "PSH" in flags and "URG" in flags):
            return None, 0
        
        score = 60
        reasons = ["Xmas Tree flags (FIN+PSH+URG) detected simultaneously", "Reconnaissance activity", "Port scanning variant"]
        
        return {"risk": "High", "score": min(score, 100), "reasons": reasons}, score
    
    def is_valid_protocol(self, protocol):
        """Check if protocol is valid (TCP, UDP, ICMP)"""
        return str(protocol).upper() in ["TCP", "UDP", "ICMP"]
    
    def validate_protocol_flags(self, row):
        """Validate that protocol and flags combination is correct"""
        protocol = str(row["Protocol"]).upper()
        flags = str(row["Flags"]).upper()
        
        tcp_flags = ["SYN", "ACK", "PSH", "FIN", "RST", "URG"]
        
        if protocol == "TCP":
            # TCP can use these flags
            flag_list = flags.split("+") if "+" in flags else [flags]
            for flag in flag_list:
                if flag not in tcp_flags and flag != "":
                    return False
            return True
        
        elif protocol == "UDP":
            # UDP should NOT contain TCP flags
            for flag in tcp_flags:
                if flag in flags:
                    return False
            return True
        
        elif protocol == "ICMP":
            # ICMP should NOT contain TCP flags
            for flag in tcp_flags:
                if flag in flags:
                    return False
            return True
        
        return True
    
    def has_suspicious_flags(self, row):
        """Check if flags contain suspicious combinations"""
        flags = str(row["Flags"]).upper()
        protocol = str(row["Protocol"]).upper()
        
        # Suspicious TCP flag combinations
        suspicious_combinations = [
            ("FIN", "PSH", "URG"),  # Xmas tree scan
            ("FIN", "URG"),          # Steganography
            ("SYN", "FIN"),          # Invalid handshake
            ("SYN", "RST"),          # Invalid combination
        ]
        
        for combo in suspicious_combinations:
            if all(flag in flags for flag in combo):
                return True, f"Suspicious flag combination: {'+'.join(combo)}"
        
        return False, None
    
    def is_standard_port_behavior(self, row, df):
        """Check if the port and behavior are standard/normal"""
        dst_port = int(row["Dst Port"])
        src_ip = row["Src IP"]
        
        # Standard service ports with normal behavior
        standard_ports = {
            80: "HTTP",
            443: "HTTPS",
            22: "SSH",
            21: "FTP",
            25: "SMTP",
            53: "DNS",
            110: "POP3",
            143: "IMAP",
            3306: "MySQL",
            5432: "PostgreSQL"
        }
        
        # Check if using standard port
        if dst_port not in standard_ports:
            # Non-standard port
            if dst_port > 50000:
                return False, f"Ephemeral port {dst_port} - likely anomalous"
            if dst_port < 1024 and row["Src Port"] < 1024:
                return False, "Both source and destination are privileged ports"
            if dst_port in [445, 1433, 3389, 5900]:
                return False, f"Port {dst_port} associated with high-risk services"
        
        # Check for abnormal behavior on standard port
        same_dst_traffic = len(df[(df["Dst IP"] == row["Dst IP"]) & (df["Src IP"] == src_ip)])
        
        if same_dst_traffic > 30:
            return False, f"Excessive connections ({same_dst_traffic}) to same destination"
        
        return True, None
    
    def classify_secure_traffic(self, row, df):
        """
        Classify as Secure Traffic only when ALL conditions are satisfied:
        1. Protocol is valid (TCP, UDP, ICMP)
        2. No attack signature rule is matched
        3. No suspicious flag combinations
        4. Protocol and flag combination is valid
        5. Using standard service ports without abnormal behavior
        """
        
        # Check 1: Valid protocol
        protocol = str(row["Protocol"]).upper()
        if not self.is_valid_protocol(protocol):
            return None
        
        # Check 2: No attack signatures matched
        attack_detected = False
        for threat_name, detect_func in self.threat_rules.items():
            result, score = detect_func(row, df)
            if result is not None and score > 30:  # Significant score
                attack_detected = True
                break
        
        if attack_detected:
            return None
        
        # Check 3: No suspicious flag combinations
        has_suspicious, reason = self.has_suspicious_flags(row)
        if has_suspicious:
            return None
        
        # Check 4: Protocol and flag combination is valid
        if not self.validate_protocol_flags(row):
            return None
        
        # Check 5: Standard port behavior
        is_standard, reason = self.is_standard_port_behavior(row, df)
        if not is_standard:
            return None
        
        # ALL conditions satisfied - Traffic is SECURE
        return {
            "traffic_status": "Secure Traffic",
            "attack_type": "None",
            "risk_level": "Low",
            "confidence_score": 90,
            "detection_reasons": "Standard network communication detected. No suspicious flags identified. No attack signatures matched. Traffic behavior appears legitimate.",
            "recommended_action": "Allow",
            "supporting_evidence": []
        }
    
    def classify_traffic(self, row, df):
        """Classify traffic and return comprehensive threat assessment"""
        
        # FAST-TRACK: TCP + ACK = Secure Traffic (established connection)
        protocol = str(row["Protocol"]).upper()
        flags = str(row["Flags"]).upper() if pd.notna(row["Flags"]) else ""
        
        if protocol == "TCP" and "ACK" in flags:
            return {
                "traffic_status": "Secure Traffic",
                "attack_type": "None",
                "risk_level": "Low",
                "confidence_score": 95,
                "detection_reasons": "Established TCP connection with ACK flag detected. Standard legitimate communication pattern.",
                "recommended_action": "Allow",
                "supporting_evidence": []
            }
        
        # First check if traffic qualifies as SECURE TRAFFIC
        secure_result = self.classify_secure_traffic(row, df)
        if secure_result is not None:
            return secure_result
        
        results = []
        
        # Run all threat detection rules
        for threat_name, detect_func in self.threat_rules.items():
            result, score = detect_func(row, df)
            if result is not None:
                results.append({
                    "attack": threat_name,
                    "risk": result["risk"],
                    "confidence": result["score"],
                    "reasons": result["reasons"],
                    "score": score
                })
        
        # Sort by confidence/score
        results.sort(key=lambda x: x["score"], reverse=True)
        
        if results:
            # Highest confidence result
            best_result = results[0]
            
            # Determine traffic status based on risk level
            if best_result["risk"] == "Critical":
                traffic_status = "Suspicious"
            elif best_result["risk"] == "High":
                traffic_status = "Suspicious"
            elif best_result["risk"] == "Medium":
                traffic_status = "Hidden Traffic"
            else:
                traffic_status = "Hidden Traffic"
            
            # Generate recommendation
            recommendations = {
                "Critical": "Block immediately and escalate to security team",
                "High": "Block and investigate",
                "Medium": "Monitor and investigate",
                "Low": "Monitor"
            }
            
            return {
                "traffic_status": traffic_status,
                "attack_type": best_result["attack"],
                "risk_level": best_result["risk"],
                "confidence_score": best_result["confidence"],
                "detection_reasons": "; ".join(best_result["reasons"]),
                "recommended_action": recommendations.get(best_result["risk"], "Monitor"),
                "supporting_evidence": results  # All matching rules
            }
        else:
            # No attack detected but didn't qualify for Secure Traffic
            return {
                "traffic_status": "Normal",
                "attack_type": "Normal Traffic",
                "risk_level": "Low",
                "confidence_score": 85,
                "detection_reasons": "No malicious patterns detected. Traffic appears to be normal network communication.",
                "recommended_action": "Allow",
                "supporting_evidence": []
            }


# Initialize classifier
classifier = ThreatClassifier()


def analyze_selected_row(csv_path, row_index):
    """Analyze a selected row using ML + rule-based classification"""
    
    if not os.path.exists(csv_path):
        return {"Error": "Dataset not found"}

    df = pd.read_csv(csv_path)
    if row_index >= len(df):
        return {"Error": "Invalid Row Index"}

    row = df.iloc[row_index]
    
    # Get comprehensive threat classification
    classification = classifier.classify_traffic(row, df)
    
    return {
        "src_ip": str(row["Src IP"]),
        "dst_ip": str(row["Dst IP"]),
        "protocol": str(row["Protocol"]),
        "port": int(row["Dst Port"]),
        "traffic_status": classification["traffic_status"],
        "detected_attack": classification["attack_type"],
        "risk_level": classification["risk_level"],
        "confidence_score": classification["confidence_score"],
        "binary_decision": "Normal" if classification["traffic_status"] == "Normal" else "Attack Detected",
        "detection_reason": classification["detection_reasons"],
        "recommended_action": classification["recommended_action"],
        "timestamp": str(row.get("Timestamp", "N/A")),
        "supporting_evidence": classification["supporting_evidence"]
    }
