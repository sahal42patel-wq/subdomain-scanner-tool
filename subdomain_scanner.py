import requests 
import sys 

def scan_subdomains(domain, wordlist):
    """
    Scans a domain for active subdomains using a wordlist.
    """
    print(f"\n--- Starting Scan on: {domain} ---\n")
    
    try:
        with open(wordlist, 'r') as file:
            # Read all lines from the file
            content = file.read()
            # Split the content into a list of subdomains
            subdomains = content.splitlines()

        for sub in subdomains:
            # Construct the full URL (e.g., http://admin.google.com)
            url = f"http://{sub}.{domain}"
            
            try:
                # Send a request to the URL
                requests.get(url, timeout=2)
                # If no error occurs, the subdomain exists!
                print(f"[+] Discovered: {url}")
                
            except requests.ConnectionError:
                # If connection fails, the subdomain likely doesn't exist
                pass
            except KeyboardInterrupt:
                print("\n[!] Scan interrupted by user.")
                sys.exit()

    except FileNotFoundError:
        print(f"Error: Wordlist file '{wordlist}' not found.")

if __name__ == "__main__":
    # Check if the user provided enough arguments
    if len(sys.argv) != 3:
        print("Usage: python subdomain_scanner.py <domain> <wordlist_file>")
        print("Example: python subdomain_scanner.py google.com subdomains.txt")
        sys.exit()

    target_domain = sys.argv[1]
    wordlist_file = sys.argv[2]
    
    scan_subdomains(target_domain, wordlist_file)