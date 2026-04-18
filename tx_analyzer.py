#!/usr/bin/env python3
"""Transaction Intelligence Analyzer CLI"""
import asyncio
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from tx_intelligence_analyzer.analyzer import TxAnalyzer, asdict, json

async def analyze_single(tx_hash: str, rpc: str = None):
    """Analyze single transaction"""
    async with TxAnalyzer(rpc) as analyzer:
        result = await analyzer.analyze(tx_hash)
        print(analyzer.format_report(result))
        
        # Also output JSON for programmatic use
        print("\nJSON Output:")
        print(json.dumps(asdict(result), indent=2, default=str))

async def monitor_mempool(rpc: str = None):
    """Monitor pending transactions (simulation)"""
    print("Monitoring mempool for high-risk transactions...")
    print("Press Ctrl+C to stop\n")
    
    # Sample transactions for demo
    sample_txs = [
        "0x1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef",
        "0xabcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890",
    ]
    
    async with TxAnalyzer(rpc) as analyzer:
        for tx_hash in sample_txs:
            try:
                result = await analyzer.analyze(tx_hash)
                if result.risk_score > 30:
                    print(f"🚨 HIGH RISK: {tx_hash[:20]}... Score: {result.risk_score}")
                await asyncio.sleep(1)
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"Error: {e}")

def main():
    parser = argparse.ArgumentParser(description="Transaction Intelligence Analyzer")
    parser.add_argument("--tx", help="Transaction hash to analyze")
    parser.add_argument("--monitor", action="store_true", help="Monitor mempool")
    parser.add_argument("--rpc", default="https://eth.llamarpc.com", help="RPC endpoint")
    
    args = parser.parse_args()
    
    if args.monitor:
        asyncio.run(monitor_mempool(args.rpc))
    elif args.tx:
        asyncio.run(analyze_single(args.tx, args.rpc))
    else:
        # Demo with example data
        print("Demo mode - analyzing sample transactions...\n")
        demo_tx = "0x1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef"
        asyncio.run(analyze_single(demo_tx, args.rpc))

if __name__ == "__main__":
    main()
