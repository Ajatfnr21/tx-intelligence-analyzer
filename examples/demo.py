#!/usr/bin/env python3
"""Quick demo of transaction analysis"""
import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from tx_intelligence_analyzer.analyzer import TxAnalyzer, asdict

async def demo():
    print("=" * 70)
    print("Transaction Intelligence Analyzer - Demo")
    print("=" * 70)
    
    # Sample transaction hashes (real ones would be from blockchain)
    demo_txs = [
        "0x1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef",
        "0xabcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890",
    ]
    
    async with TxAnalyzer() as analyzer:
        for tx_hash in demo_txs:
            print(f"\nAnalyzing: {tx_hash[:30]}...")
            result = await analyzer.analyze(tx_hash)
            print(analyzer.format_report(result))
            print("-" * 70)

if __name__ == "__main__":
    asyncio.run(demo())
