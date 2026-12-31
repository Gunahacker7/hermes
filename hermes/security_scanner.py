#!/usr/bin/env python3
"""
Jarvis Custom Web Security & Pentest Auditor
Performs safe, authorized reconnaissance, header analysis, SSL check, and endpoint discovery.
"""

import sys
import ssl
import socket
import urllib.request
import urllib.error
from urllib.parse import urlparse

def audit_url(target_url):
    print(f"[*] Starting Security Audit for: {target_url}\n")
    parsed = urlparse(target_url)
    domain = parsed.netloc or parsed.path

    # 1. SSL / TLS Certificate Check
    if parsed.scheme == "https":
        print("[+] Checking SSL/TLS Certificate...")
        try:
            context = ssl.create_default_context()
            with socket.create_connection((domain, 443), timeout=5) as sock:
                with context.wrap_socket(sock, server_hostname=domain) as ssock:
                    cert = ssock.getpeercert()
                    print(f"    - Issuer: {dict(x[0] for x in cert.get('issuer', []))}")
                    print(f"    - Expires: {cert.get('notAfter')}")
                    print("    [PASS] SSL Certificate is valid.")
        except Exception as e:
            print(f"    [FAIL] SSL Check Error: {e}")
    else:
        print("    [WARNING] URL is not using HTTPS!")

    # 2. HTTP Security Headers Check
    print("\n[+] Checking HTTP Security Headers...")
    try:
        req = urllib.request.Request(target_url, headers={'User-Agent': 'JarvisSecAuditor/1.0'})
        with urllib.request.urlopen(req, timeout=5) as response:
            headers = response.headers
            print(f"    - Status Code: {response.status}")
            
            security_headers = [
                'Strict-Transport-Security',
                'Content-Security-Policy',
                'X-Frame-Options',
                'X-Content-Type-Options',
                'X-XSS-Protection'
            ]
            
            for header in security_headers:
                if header in headers:
                    print(f"    [PRESENT] {header}: {headers[header]}")
                else:
                    print(f"    [MISSING] {header}")
    except urllib.error.HTTPError as e:
        print(f"    [INFO] HTTP Error response: {e.code}")
    except Exception as e:
        print(f"    [FAIL] Could not fetch headers: {e}")

    # 3. Common Endpoint Reconnaissance
    print("\n[+] Scanning Common Sensitive Endpoints...")
    common_paths = ['/robots.txt', '/sitemap.xml', '/admin', '/login', '/api/docs', '/.git/HEAD']
    base_url = f"{parsed.scheme}://{domain}"
    
    for path in common_paths:
        test_url = base_url + path
        try:
            req = urllib.request.Request(test_url, headers={'User-Agent': 'JarvisSecAuditor/1.0'})
            with urllib.request.urlopen(req, timeout=3) as resp:
                print(f"    [FOUND] {path} (Status: {resp.status})")
        except urllib.error.HTTPError as e:
            if e.code == 403:
                print(f"    [FORBIDDEN] {path} (Protected)")
            # 404 means not found, ignore
        except Exception:
            pass

    print("\n[*] Security audit completed.")

if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "https://example.com"
    audit_url(target)
