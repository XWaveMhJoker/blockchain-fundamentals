# 02 - 区块结构

区块是区块链的基本数据单元。理解区块的结构，就理解了"链"是如何形成的。

---

## 1. 区块的组成部分

### 区块头（Block Header）

| 字段 | 说明 |
|------|------|
| `previousHash` | 前一区块的哈希，形成链条 |
| `timestamp` | 区块创建时间 |
| `merkleRoot` | 所有交易哈希组成的 Merkle 树根 |
| `nonce` | 挖矿时调整的随机数（PoW） |
| `difficulty` | 当前挖矿难度目标 |

### 区块体（Block Body）

| 字段 | 说明 |
|------|------|
| `transactions` | 包含的交易列表 |

---

## 2. 链式结构

```
Block N      Block N+1      Block N+2
┌────────┐   ┌────────┐    ┌────────┐
│prevHash│◄──│prevHash│◄───│prevHash│
│ = hash │   │ = hash │    │ = hash │
│Block   │   │Block   │    │Block   │
│  N-1   │   │   N    │    │  N+1   │
└────────┘   └────────┘    └────────┘
```

**核心思想**：篡改任何一个区块的数据，都会导致其哈希变化，从而破坏与后续区块的链接。这使得历史记录不可篡改。

---

## 3. Merkle 树

### 作用
高效验证某笔交易是否包含在区块中，无需下载完整交易列表。

### 结构
```
           Merkle Root
          /           \
      Hash(A+B)     Hash(C+D)
      /       \     /       \
    Hash(A) Hash(B) Hash(C) Hash(D)
      |       |       |       |
      Tx A    Tx B    Tx C    Tx D
```

验证交易 A 只需：A 的原始数据 + Hash(B) + Hash(C+D)，即可重新计算 Merkle Root 并比对。

---

## 练习题

见 [exercises/02-block-structure.md](../exercises/02-block-structure.md)
