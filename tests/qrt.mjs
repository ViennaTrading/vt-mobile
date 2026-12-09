import {qrMatrix} from './qr.mjs';import fs from 'fs';
const out=[];for(const n of [10,60,120,200,260,330,500]){const t=("https://claude.ai/artifact/KFgiogG5GhkPSvDToWPZrT#rith="+"Ab-_9".repeat(200)).slice(0,n+0);out.push({t,m:qrMatrix(t,n>130?'L':'M')})}
fs.writeFileSync('qrt.json',JSON.stringify(out));
