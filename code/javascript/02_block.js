/**
 * 02 - 区块结构与简单区块链
 * 运行方式: node 02_block.js
 */

const crypto = require('crypto');

class Block {
    constructor(index, previousHash, transactions, nonce = 0) {
        this.index = index;
        this.previousHash = previousHash;
        this.timestamp = Date.now();
        this.transactions = transactions;
        this.nonce = nonce;
        this.hash = this.calculateHash();
    }

    calculateHash() {
        const blockString = JSON.stringify({
            index: this.index,
            previousHash: this.previousHash,
            timestamp: this.timestamp,
            transactions: this.transactions,
            nonce: this.nonce
        });
        return crypto.createHash('sha256').update(blockString).digest('hex');
    }

    mineBlock(difficulty = 4) {
        const target = '0'.repeat(difficulty);
        console.log(`\n正在挖矿区块 ${this.index}...`);
        while (!this.hash.startsWith(target)) {
            this.nonce++;
            this.hash = this.calculateHash();
        }
        console.log(`区块 ${this.index} 挖矿成功！Nonce: ${this.nonce}`);
    }

    toString() {
        return `Block(index=${this.index}, hash=${this.hash.slice(0, 16)}..., nonce=${this.nonce})`;
    }
}

class Blockchain {
    constructor(difficulty = 4) {
        this.chain = [this._createGenesisBlock()];
        this.difficulty = difficulty;
        this.pendingTransactions = [];
    }

    _createGenesisBlock() {
        return new Block(0, '0', ['Genesis Block']);
    }

    getLatestBlock() {
        return this.chain[this.chain.length - 1];
    }

    addTransaction(sender, receiver, amount) {
        this.pendingTransactions.push({ sender, receiver, amount });
    }

    minePendingTransactions(minerAddress) {
        this.pendingTransactions.push({
            sender: 'network',
            receiver: minerAddress,
            amount: 1.0 // 挖矿奖励
        });

        const newBlock = new Block(
            this.chain.length,
            this.getLatestBlock().hash,
            this.pendingTransactions
        );
        newBlock.mineBlock(this.difficulty);
        this.chain.push(newBlock);
        this.pendingTransactions = [];
    }

    isChainValid() {
        for (let i = 1; i < this.chain.length; i++) {
            const current = this.chain[i];
            const previous = this.chain[i - 1];

            if (current.hash !== current.calculateHash()) {
                console.log(`区块 ${i} 的哈希被篡改！`);
                return false;
            }

            if (current.previousHash !== previous.hash) {
                console.log(`区块 ${i} 的前置哈希链接断开！`);
                return false;
            }
        }
        return true;
    }

    printChain() {
        console.log('\n' + '='.repeat(60));
        console.log('当前区块链状态');
        console.log('='.repeat(60));
        for (const block of this.chain) {
            console.log(`\n区块 #${block.index}`);
            console.log(`  哈希:        ${block.hash}`);
            console.log(`  前置哈希:    ${block.previousHash}`);
            console.log(`  时间戳:      ${new Date(block.timestamp).toLocaleString()}`);
            console.log(`  Nonce:       ${block.nonce}`);
            console.log(`  交易数:      ${block.transactions.length}`);
            for (const tx of block.transactions) {
                console.log(`    - ${JSON.stringify(tx)}`);
            }
        }
    }
}

// 演示
const myChain = new Blockchain(3);

console.log('添加交易...');
myChain.addTransaction('Alice', 'Bob', 5.0);
myChain.addTransaction('Bob', 'Charlie', 2.5);
myChain.minePendingTransactions('MinerTom');

myChain.addTransaction('Charlie', 'Alice', 1.0);
myChain.minePendingTransactions('MinerTom');

myChain.printChain();
console.log(`\n区块链有效: ${myChain.isChainValid()}`);

console.log('\n--- 篡改测试 ---');
console.log('篡改区块 1 的交易金额...');
myChain.chain[1].transactions[0].amount = 100.0;
console.log(`区块链有效: ${myChain.isChainValid()}`);
