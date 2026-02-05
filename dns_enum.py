import dns.resolver
import sys
import json
import argparse
from datetime import datetime

def resolve_dns(domain, record_type):
    """Resolve DNS records for a given domain and record type"""
    try:
        answer = dns.resolver.resolve(domain, record_type)
        records = [server.to_text() for server in answer]
        return records
    except dns.resolver.NoAnswer:
        return []
    except dns.resolver.NXDOMAIN:
        return ["Domain does not exist"]
    except dns.resolver.Timeout:
        return ["Query timed out"]
    except Exception as e:
        return [f"Error: {str(e)}"]

def print_results(domain, results):
    """Print DNS results in readable format"""
    print(f"\n{'='*50}")
    print(f"DNS Records for: {domain}")
    print(f"Scan Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*50}")
    
    for record_type, records in results.items():
        if records and not any("Error" in r or "timed out" in r.lower() or "does not exist" in r.lower() for r in records):
            print(f"\n{record_type} Records:")
            print("-" * 30)
            for record in records:
                print(f"  {record}")

def save_to_json(domain, results, filename):
    """Save DNS results to JSON file"""
    output = {
        "domain": domain,
        "scan_time": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        "records": results
    }
    
    with open(filename, 'w') as f:
        json.dump(output, f, indent=4)
    
    print(f"\nResults saved to: {filename}")

def main():
    # Parse command line arguments
    parser = argparse.ArgumentParser(
        description='DNS Enumeration Tool',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''Examples:
  python dns_enum.py -d example.com
  python dns_enum.py -d example.com -t A,MX,NS
  python dns_enum.py -d example.com -o results.json
  python dns_enum.py -d example.com -t A,AAAA,MX -o output.json'''
    )
    
    parser.add_argument('-d', '--domain', required=True, help='Domain to query')
    parser.add_argument('-t', '--types', default='A,AAAA,NS,CNAME,MX,PTR,TXT',
                       help='Comma-separated record types (default: all)')
    parser.add_argument('-o', '--output', help='Output JSON file')
    
    args = parser.parse_args()
    
    # Process record types
    all_record_types = ["A", "AAAA", "NS", "CNAME", "MX", "PTR", "TXT", "SOA", "SRV", "CAA"]
    requested_types = [rt.strip().upper() for rt in args.types.split(',')]
    
    # Validate record types
    record_types = []
    for rt in requested_types:
        if rt in all_record_types:
            record_types.append(rt)
        else:
            print(f"Warning: '{rt}' is not a valid record type. Skipping...")
    
    if not record_types:
        print("Error: No valid record types specified!")
        return
    
    domain = args.domain
    results = {}
    
    print(f"Enumerating DNS records for: {domain}")
    print(f"Record types: {', '.join(record_types)}")
    
    # Query DNS records
    for record_type in record_types:
        records = resolve_dns(domain, record_type)
        results[record_type] = records
    
    # Print results
    print_results(domain, results)
    
    # Save to JSON if requested
    if args.output:
        save_to_json(domain, results, args.output)
    
    # Summary
    found_count = sum(1 for records in results.values() 
                     if records and not any("Error" in r or "timed out" in r.lower() or "does not exist" in r.lower() for r in records))
    print(f"\n{'='*50}")
    print(f"Summary: Found {found_count} out of {len(record_types)} record types")
    print(f"{'='*50}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n[!] Scan interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n[!] Error: {e}")
        sys.exit(1)