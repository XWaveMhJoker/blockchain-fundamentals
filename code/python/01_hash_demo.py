#!/usr/bin/env python3
"""
01 - 哈希函数演示
运行方式: python 01_hash_demo.py
"""

import hashlib


def sha256_demo():
    """演示 SHA-256 哈希的基本特性。"""
    print("=" * 50)
    print("SHA-256 哈希演示")
    print("=" * 50)

    # 1. 确定性：相同输入，相同输出
    msg = "Hello, Blockchain!"
    h1 = hashlib.sha256(msg.encode()).hexdigest()
    h2 = hashlib.sha256(msg.encode()).hexdigest()
    print(f"\n输入: '{msg}'")
    print(f"哈希1: {h1}")
    print(f"哈希2: {h2}")
    print(f"确定性验证: {'通过' if h1 == h2 else '失败'}")

    # 2. 雪崩效应：微小变化导致巨大差异
    msg_changed = "Hello, blockchain!"  # B 变小写
    h3 = hashlib.sha256(msg_changed.encode()).hexdigest()
    print(f"\n输入（微小变化）: '{msg_changed}'")
    print(f"哈希3: {h3}")
    print(f"前几位差异: {'是' if h1[:4] != h3[:4] else '否'}")

    # 3. 长度固定
    short = "A"
    long_text = "A" * 1000000
    print(f"\n短输入长度: {len(short)} 字符 -> 哈希长度: {len(hashlib.sha256(short.encode()).hexdigest())} 字符")
    print(f"长输入长度: {len(long_text)} 字符 -> 哈希长度: {len(hashlib.sha256(long_text.encode()).hexdigest())} 字符")


def mining_demo():
    """演示简易挖矿：寻找前4位为0的哈希。"""
    print("\n" + "=" * 50)
    print("简易挖矿演示（寻找前4位为0的哈希）")
    print("=" * 50)

    base = "Hello, Blockchain!"
    nonce = 0
    target = "0" * 4  # 难度：前4位为0

    while True:
        text = f"{base}{nonce}"
        result = hashlib.sha256(text.encode()).hexdigest()
        if result.startswith(target):
            print(f"\n找到解！")
            print(f"Nonce: {nonce}")
            print(f"输入: '{text}'")
            print(f"哈希: {result}")
            print(f"尝试次数: {nonce + 1}")
            break
        nonce += 1
        if nonce % 50000 == 0:
            print(f"已尝试 {nonce} 次...")


if __name__ == "__main__":
    sha256_demo()
    mining_demo()
