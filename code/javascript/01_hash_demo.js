/**
 * 01 - 哈希函数演示
 * 运行方式: node 01_hash_demo.js
 */

const crypto = require('crypto');

function sha256Demo() {
    console.log('='.repeat(50));
    console.log('SHA-256 哈希演示');
    console.log('='.repeat(50));

    // 1. 确定性：相同输入，相同输出
    const msg = 'Hello, Blockchain!';
    const h1 = crypto.createHash('sha256').update(msg).digest('hex');
    const h2 = crypto.createHash('sha256').update(msg).digest('hex');
    console.log(`\n输入: '${msg}'`);
    console.log(`哈希1: ${h1}`);
    console.log(`哈希2: ${h2}`);
    console.log(`确定性验证: ${h1 === h2 ? '通过' : '失败'}`);

    // 2. 雪崩效应：微小变化导致巨大差异
    const msgChanged = 'Hello, blockchain!'; // B 变小写
    const h3 = crypto.createHash('sha256').update(msgChanged).digest('hex');
    console.log(`\n输入（微小变化）: '${msgChanged}'`);
    console.log(`哈希3: ${h3}`);
    console.log(`前几位差异: ${h1.slice(0, 4) !== h3.slice(0, 4) ? '是' : '否'}`);

    // 3. 长度固定
    const short = 'A';
    const longText = 'A'.repeat(1000000);
    console.log(`\n短输入长度: ${short.length} 字符 -> 哈希长度: ${crypto.createHash('sha256').update(short).digest('hex').length} 字符`);
    console.log(`长输入长度: ${longText.length} 字符 -> 哈希长度: ${crypto.createHash('sha256').update(longText).digest('hex').length} 字符`);
}

function miningDemo() {
    console.log('\n' + '='.repeat(50));
    console.log('简易挖矿演示（寻找前4位为0的哈希）');
    console.log('='.repeat(50));

    const base = 'Hello, Blockchain!';
    let nonce = 0;
    const target = '0'.repeat(4); // 难度：前4位为0

    while (true) {
        const text = `${base}${nonce}`;
        const result = crypto.createHash('sha256').update(text).digest('hex');
        if (result.startsWith(target)) {
            console.log(`\n找到解！`);
            console.log(`Nonce: ${nonce}`);
            console.log(`输入: '${text}'`);
            console.log(`哈希: ${result}`);
            console.log(`尝试次数: ${nonce + 1}`);
            break;
        }
        nonce++;
        if (nonce % 50000 === 0) {
            console.log(`已尝试 ${nonce} 次...`);
        }
    }
}

sha256Demo();
miningDemo();
