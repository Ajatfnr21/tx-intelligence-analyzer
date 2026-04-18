"""
Transaction Intelligence Analyzer - Real-time blockchain transaction analysis
"""
import asyncio
import json
import aiohttp
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict
from enum import Enum
import time

class RiskLevel(Enum):
    CRITICAL = "critical"  # Flash loan attack, exploit
    HIGH = "high"          # Suspicious patterns
    MEDIUM = "medium"      # Unusual but not malicious
    LOW = "low"            # Normal with flags
    SAFE = "safe"          # Normal transaction

@dataclass
class TransactionAnalysis:
    tx_hash: str
    risk_level: RiskLevel
    risk_score: float  # 0-100
    indicators: List[str]
    detected_patterns: List[str]
    value_eth: float
    gas_used: int
    timestamp: float

def calculate_risk_score(tx_data: Dict[str, Any]) -> tuple:
    """Calculate risk score based on transaction characteristics"""
    score = 0.0
    indicators = []
    patterns = []
    
    # High value transactions (> 100 ETH)
    value_eth = int(tx_data.get("value", "0"), 16) / 1e18
    if value_eth > 100:
        score += 30
        indicators.append(f"High value: {value_eth:.2f} ETH")
        patterns.append("high_value")
    elif value_eth > 10:
        score += 10
        indicators.append(f"Elevated value: {value_eth:.2f} ETH")
    
    # Unusual gas usage
    gas_price = int(tx_data.get("gasPrice", "0"), 16) / 1e9  # Gwei
    if gas_price > 500:
        score += 15
        indicators.append(f"High gas price: {gas_price:.2f} Gwei")
        patterns.append("high_gas")
    
    # Contract interaction
    if tx_data.get("to") and len(tx_data.get("input", "0x")) > 10:
        score += 5
        patterns.append("contract_interaction")
        
        # Flash loan indicators
        input_data = tx_data.get("input", "").lower()
        flash_loan_signatures = [
            "0xab9c4b5d",  # flashLoan
            "0xflash",      # common flash patterns
        ]
        if any(sig in input_data for sig in flash_loan_signatures):
            score += 50
            indicators.append("Potential flash loan pattern")
            patterns.append("flash_loan")
    
    # Determine risk level
    if score >= 70:
        level = RiskLevel.CRITICAL
    elif score >= 50:
        level = RiskLevel.HIGH
    elif score >= 30:
        level = RiskLevel.MEDIUM
    elif score >= 10:
        level = RiskLevel.LOW
    else:
        level = RiskLevel.SAFE
    
    return level, min(score, 100), indicators, patterns, value_eth

class TxAnalyzer:
    """Main transaction analyzer"""
    
    def __init__(self, rpc_url: str = "https://eth.llamarpc.com"):
        self.rpc_url = rpc_url
        self.session: Optional[aiohttp.ClientSession] = None
    
    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self
    
    async def __aexit__(self, *args):
        if self.session:
            await self.session.close()
    
    async def get_transaction(self, tx_hash: str) -> Optional[Dict]:
        """Fetch transaction data from RPC"""
        if not self.session:
            self.session = aiohttp.ClientSession()
        
        payload = {
            "jsonrpc": "2.0",
            "method": "eth_getTransactionByHash",
            "params": [tx_hash],
            "id": 1
        }
        
        try:
            async with self.session.post(self.rpc_url, json=payload) as resp:
                data = await resp.json()
                return data.get("result")
        except Exception as e:
            print(f"Error fetching tx {tx_hash}: {e}")
            return None
    
    async def analyze(self, tx_hash: str) -> TransactionAnalysis:
        """Analyze a single transaction"""
        tx_data = await self.get_transaction(tx_hash)
        
        if not tx_data:
            return TransactionAnalysis(
                tx_hash=tx_hash,
                risk_level=RiskLevel.HIGH,
                risk_score=100,
                indicators=["Transaction not found or pending"],
                detected_patterns=["unknown"],
                value_eth=0,
                gas_used=0,
                timestamp=time.time()
            )
        
        level, score, indicators, patterns, value = calculate_risk_score(tx_data)
        
        return TransactionAnalysis(
            tx_hash=tx_hash,
            risk_level=level,
            risk_score=score,
            indicators=indicators,
            detected_patterns=patterns,
            value_eth=value,
            gas_used=int(tx_data.get("gas", "0"), 16),
            timestamp=time.time()
        )
    
    def format_report(self, analysis: TransactionAnalysis) -> str:
        """Format analysis as readable report"""
        risk_emoji = {
            RiskLevel.CRITICAL: "🚨",
            RiskLevel.HIGH: "⚠️",
            RiskLevel.MEDIUM: "⚡",
            RiskLevel.LOW: "ℹ️",
            RiskLevel.SAFE: "✅"
        }
        
        report = f"""
Transaction Analysis Report
{'=' * 60}
Hash: {analysis.tx_hash}
Risk Level: {risk_emoji[analysis.risk_level]} {analysis.risk_level.value.upper()}
Risk Score: {analysis.risk_score:.1f}/100

Value: {analysis.value_eth:.4f} ETH
Gas Used: {analysis.gas_used:,}

Indicators:
{chr(10).join(f"  • {ind}" for ind in analysis.indicators) if analysis.indicators else "  • None detected"}

Detected Patterns:
{chr(10).join(f"  • {pat}" for pat in analysis.detected_patterns) if analysis.detected_patterns else "  • None"}
{'=' * 60}
"""
        return report
