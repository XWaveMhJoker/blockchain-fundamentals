#!/usr/bin/env python3
"""
02 - 区块结构与简单区块链
运行方式: python 02_block.py
"""

import hashlib
import json
import time


class Block:
    """表示区块链中的一个区块。"""

    def __init__(self, index: int, previous_hash: str, transactions: list, nonce: int = 0):
        self.index = index
        self.previous_hash = previous_hash
        self.timestamp = time.time()
        self.transactions = transactions
        self.nonce = nonce
        self.hash = self.calculate_hash()

    def calculate_hash(self) -> str:
        """计算区块的 SHA-256 哈希。"""
        block_string = json.dumps({
            "index": self.index,
            "previous_hash": self.previous_hash,
            "timestamp": self.timestamp,
            "transactions": self.transactions,
            "nonce": self.nonce
        }, sort_keys=True)
        return hashlib.sha256(block_string.encode()).hexdigest()

    def mine_block(self, difficulty: int = 4):
        """通过调整 nonce 进行挖矿。"""
        target = "0" * difficulty
        print(f"\n正在挖矿区块 {self.index}...")
        while not self.hash.startswith(target):
            self.nonce += 1
            self.hash = self.calculate_hash()
        print(f"区块 {self.index} 挖矿成功！Nonce: {self.nonce}")

    def __repr__(self):
        return f"Block(index={self.index}, hash={self.hash[:16]}..., nonce={self.nonce})"


class Blockchain:
    """简单的区块链实现。"""

    def __init__(self, difficulty: int = 4):
        self.chain = [self._create_genesis_block()]
        self.difficulty = difficulty
        self.pending_transactions = []

    def _create_genesis_block(self) -> Block:
        """创建创世区块（第一个区块）。"""
        return Block(0, "0", ["Genesis Block"])

    def get_latest_block(self) -> Block:
        return self.chain[-1]

    def add_transaction(self, sender: str, receiver: str, amount: float):
        """添加待处理交易。"""
        self.pending_transactions.append({
            "sender": sender,
            "receiver": receiver,
            "amount": amount
        })

    def mine_pending_transactions(self, miner_address: str):
        """将待处理交易打包成新区块并挖矿。"""
        # 给矿工的奖励交易
        self.pending_transactions.append({
            "sender": "network",
            "receiver": miner_address,
            "amount": 1.0  # 挖矿奖励
        })

        new_block = Block(
            index=len(self.chain),
            previous_hash=self.get_latest_block().hash,
            transactions=self.pending_transactions
        )
        new_block.mine_block(self.difficulty)
        self.chain.append(new_block)
        self.pending_transactions = []

    def is_chain_valid(self) -> bool:
        """验证区块链的完整性。"""
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]

            # 检查当前区块哈希是否正确
            if current.hash != current.calculate_hash():
                print(f"区块 {i} 的哈希被篡改！")
                return False

            # 检查链式链接是否断开
            if current.previous_hash != previous.hash:
                print(f"区块 {i} 的前置哈希链接断开！")
                return False

        return True

    def print_chain(self):
        """打印整条链。"""
        print("\n" + "=" * 60)
        print("当前区块链状态")
        print("=" * 60)
        for block in self.chain:
            print(f"\n区块 #{block.index}")
            print(f"  哈希:        {block.hash}")
            print(f"  前置哈希:    {block.previous_hash}")
            print(f"  时间戳:      {time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(block.timestamp))}")
            print(f"  Nonce:       {block.nonce}")
            print(f"  交易数:      {len(block.transactions)}")
            for tx in block.transactions:
                print(f"    - {tx}")


if __name__ == "__main__":
    # 创建区块链
    my_chain = Blockchain(difficulty=3)

    # 添加一些交易
    print("添加交易...")
    my_chain.add_transaction("Alice", "Bob", 5.0)
    my_chain.add_transaction("Bob", "Charlie", 2.5)

    # 矿工挖矿
    my_chain.mine_pending_transactions("MinerTom")

    # 更多交易
    my_chain.add_transaction("Charlie", "Alice", 1.0)
    my_chain.mine_pending_transactions("MinerTom")

    # 打印区块链
    my_chain.print_chain()

    # 验证链
    print(f"\n区块链有效: {my_chain.is_chain_valid()}")

    # 尝试篡改数据并验证
    print("\n--- 篡改测试 ---")
    print("篡改区块 1 的交易金额...")
    my_chain.chain[1].transactions[0]["amount"] = 100.0
    print(f"区块链有效: {my_chain.is_chain_valid()}")
