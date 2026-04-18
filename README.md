# Transaction Intelligence Analyzer 📊

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)]()
[![License](https://img.shields.io/badge/License-MIT-green.svg)]()

**Real-time blockchain transaction analyzer with ML-powered risk scoring.**

## ✨ Features

- ⚡ **Real-time Monitoring** - Sub-second transaction analysis
- 🎯 **Risk Scoring** - ML-based risk assessment (0-100 scale)
- 🔍 **Anomaly Detection** - Unsupervised learning for unusual patterns
- 📈 **MEV Detection** - Sandwich attack, frontrunning identification
- 🚨 **Alert System** - Webhook/Telegram/Slack notifications
- 💾 **Fork Replay** - Foundry integration for transaction simulation

## 🚀 Quick Start

```bash
pip install -r requirements.txt
python tx_analyzer --chain ethereum --watch
```

## 📊 Risk Categories

| Category | Description | Example |
|----------|-------------|---------|
| Flash Loan | Borrow → Exploit → Repay in one tx | Cream Finance hack |
| Reentrancy | Recursive external calls | DAO hack |
| Price Oracle | Manipulated price feeds | Warp Finance |
| Access Control | Unauthorized privileged calls | - |
| Integer Overflow | Arithmetic bugs | - |

## 🏗️ Architecture

```
tx_analyzer/
├── monitor/
│   ├── websocket_listener.py
│   └── mempool_scanner.py
├── analyzer/
│   ├── risk_engine.py
│   └── anomaly_detector.py
├── replay/
│   └── foundry_harness.py
└── alerts/
    └── notifier.py
```

## 🎯 Use Cases

- **DeFi Protocols** - Real-time attack detection
- **Traders** - MEV protection analysis
- **Security Teams** - Incident response automation
- **Researchers** - Blockchain behavior analysis

## 📄 License

MIT License - see [LICENSE](LICENSE)
