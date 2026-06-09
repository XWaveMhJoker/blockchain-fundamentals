# Blockchain Fundamentals（区块链基础）

一个用于学习和实践区块链核心概念的本地仓库。

## 目录结构

```
blockchain-fundamentals/
├── README.md                 # 本文件
├── concepts/                 # 核心概念笔记
│   ├── 01-cryptography.md   # 密码学基础（哈希、非对称加密）
│   ├── 02-block-structure.md # 区块结构
│   ├── 03-consensus.md      # 共识机制（PoW、PoS 等）
│   └── 04-p2p-network.md    # P2P 网络基础
├── code/                     # 可运行的示例代码
│   ├── python/              # Python 实现
│   └── javascript/          # JavaScript 实现
└── exercises/               # 练习题与挑战
```

## 快速开始

### 环境要求
- Python 3.8+ 或 Node.js 16+
- 基本的密码学库（随示例安装）

### 运行第一个示例：计算 SHA-256 哈希

```bash
# Python
python code/python/01_hash_demo.py

# JavaScript
node code/javascript/01_hash_demo.js
```

## 学习路线

1. **密码学基础** — 理解哈希函数、数字签名
2. **区块与链** — 亲手构建一个最小化的区块链
3. **共识机制** — 实现简易的 PoW 挖矿算法
4. **P2P 网络** — 多节点广播与同步
5. **智能合约入门** — 了解合约的执行环境

## 推荐资源

- [Bitcoin Whitepaper](https://bitcoin.org/bitcoin.pdf)
- [Ethereum Yellow Paper](https://ethereum.github.io/yellowpaper/paper.pdf)

---

> 本仓库为个人学习用途，代码力求简洁易懂，非生产级实现。
