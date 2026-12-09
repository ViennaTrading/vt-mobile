import asyncio,json
from playwright.async_api import async_playwright
MOCK='''
window.__sent=[];
window.WebSocket=function(url){var me=this;me.url=url;me.readyState=0;me.infra=0;
  setTimeout(function(){me.readyState=1;me.onopen&&me.onopen()},10);
  me.send=function(buf){var R=window.__R,m=R.decode(new Uint8Array(buf));window.__sent.push(m.template_id);var id=m.user_msg;
    function rep(o,more){o.user_msg=id;if(!more)o.rp_code=["0"];else o.rq_handler_rp_code=["0"];var b=R.encodeForce(o);setTimeout(function(){me.onmessage&&me.onmessage({data:b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength)})},5)}
    var t=m.template_id;
    if(t===10){me.infra=m.infra_type;if(m.password!=="pw")return rep({template_id:11,rp_code:null},0),(window.__bad=1);rep({template_id:11,fcm_id:"FCM",ib_id:"IB",heartbeat_interval:30})}
    else if(t===16)rep({template_id:17,system_name:["Apex","Rithmic Test"]});
    else if(t===300)rep({template_id:301,fcm_id:"FCM",ib_id:"IB",user_type:3});
    else if(t===302){rep({template_id:303,account_id:"A1",account_name:"NEXT-50K-1"},1);rep({template_id:303,account_id:"A2",account_name:"NEXT-50K-2"})}
    else if(t===113)rep({template_id:114,trading_symbol:m.symbol==="CL"?"CLF7":m.symbol+"H7",trading_exchange:m.exchange});
    else if(t===100){rep({template_id:101});setTimeout(function(){var s=m.symbol;[{template_id:150,symbol:s,trade_price:100.25,trade_size:1,aggressor:1},{template_id:151,symbol:s,bid_price:100,ask_price:100.5}].forEach(function(o){var b=R.encodeForce(o);me.onmessage({data:b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength)})})},20)}
    else if(t===400)rep({template_id:401});
    else if(t===402){rep({template_id:450,account_id:"A1",symbol:"NQH7",exchange:"CME",net_quantity:2,avg_open_fill_price:21000.5},1);rep({template_id:403})}
    else if(t===310){rep({template_id:311,exchange:'CME',trade_route:'RT-CME',is_default:true},1);rep({template_id:311,exchange:'NYMEX',trade_route:'RT-NY',is_default:true})}
    else if(t===312||t===330||t===314||t===316){window.__ord=window.__ord||[];window.__ord.push(JSON.stringify(m));rep({template_id:313,basket_id:'B9'})}
    else if(t===308)rep({template_id:309});
    else if(t===320){rep({template_id:321},0)}
  };me.close=function(){me.readyState=3;me.onclose&&me.onclose()}}
'''
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':390,'height':844})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and errs.append(m.text))
    await pg.goto('file:///home/claude/kallax/vt-mobile/test.html')
    await pg.evaluate("()=>{window.__R.encodeForce=function(o){return window.__R.encode(o,true)}}")
    await pg.evaluate("()=>{"+MOCK+"}")
    await pg.wait_for_timeout(500)
    # open login via settings account card
    await pg.click('#gear');await pg.wait_for_timeout(200)
    r=await pg.evaluate("document.querySelector('#settings').innerHTML.indexOf('data-ac')")
    print('ac btn at',r)
    await pg.evaluate("(function(){var b=document.querySelector('#settings [data-ac]');b.click()})()")
    await pg.wait_for_timeout(300)
    # is account connected (autoLogin)? may need disconnect first
    html=await pg.evaluate("document.querySelector('#lgc').innerHTML.length")
    print('login html',html)
    if html<50:
      await pg.evaluate("document.querySelector('#settings [data-ac]').click()");await pg.wait_for_timeout(200)
      await pg.evaluate("document.querySelector('#settings [data-ac]').click()");await pg.wait_for_timeout(300)
    print(await pg.evaluate("document.querySelector('#lgc h3')&&document.querySelector('#lgc h3').textContent"))
    await pg.evaluate("document.querySelector('[data-lgf=Rithmic]').click()")
    await pg.select_option('#lggw','Frankfurt');await pg.fill('#lgsys','Apex');await pg.fill('#lgu','tester');await pg.fill('#lgp','pw')
    await pg.click('#lgok');await pg.wait_for_timeout(1500)
    print('err:',await pg.evaluate("document.querySelector('#lgerr')&&document.querySelector('#lgerr').textContent"))
    print('state',await pg.evaluate("JSON.stringify({s:__R.state().state,acc:__R.state().accounts,q:__R.state().quotes,pos:__R.state().positions,e:__R.state().error,te:__R.state().tickError,pe:__R.state().pnlError})"))
    print('sent',await pg.evaluate("window.__sent.join(',')"))
    await pg.evaluate("document.getElementById('setClose').click()");await pg.evaluate("document.querySelectorAll('#tabs button')[3].click()");await pg.wait_for_timeout(2500)
    print(await pg.evaluate("(document.querySelector('#acc .card h3')||{}).textContent"))
    print(await pg.evaluate("[].map.call(document.querySelectorAll('#acc .rule'),function(x){return x.textContent}).slice(0,6).join(' | ')"))
    await pg.wait_for_timeout(1500);await pg.screenshot(path='/tmp/acc.png')

    await pg.evaluate("()=>{var q=__R.state().quotes;q.NQ.last=21000;q.NQ.at=Date.now();__R.state().orders.push({f:{110300:'B1',154008:'A1',110100:'NQH7',110101:'CME',112003:2,112008:4,112004:2,149247:20900}})}")
    async def call(js):
      return await pg.evaluate("async()=>{try{var r=await "+js+";return JSON.stringify(r)}catch(e){return 'ERR '+e.message}}")
    O="__R.ORD."
    print('dry limit',await call(O+"limit({account:'A1',market:'NQ',side:'buy',qty:1,price:20990,sl:20,tp:40})"))
    print('too far',await call(O+"limit({account:'A1',market:'NQ',side:'buy',qty:1,price:19000})"))
    print('marketable',await call(O+"limit({account:'A1',market:'NQ',side:'buy',qty:1,price:21010})"))
    print('qty',await call(O+"market({account:'A1',market:'NQ',side:'buy',qty:25})"))
    print('grid',await call(O+"limit({account:'A1',market:'NQ',side:'buy',qty:1,price:20990.1})"))
    print('wrong acct',await call(O+"market({account:'ZZ',market:'NQ',side:'buy',qty:1})"))
    print('dry be',await call(O+"breakEven({account:'A1',market:'NQ',ticks:0})"))
    print('dry close',await call(O+"closeAll({account:'A1'})"))
    print('dry cancel',await call(O+"cancel({account:'A1',basket:'B1'})"))
    print('live limit',await call(O+"limit({account:'A1',market:'NQ',side:'buy',qty:1,price:20990,sl:20,tp:40,live:true})"))
    print('gap',await call(O+"limit({account:'A1',market:'NQ',side:'buy',qty:1,price:20990,live:true})"))
    print('live move',await call(O+"move({account:'A1',basket:'B1',price:20950,live:true})"))
    print('live cancel',await call(O+"cancel({account:'A1',basket:'B1',live:true})"))
    print('wire',await pg.evaluate("window.__ord.join(' ## ')"))
    # UI: dry-run via button
    await pg.evaluate("document.getElementById('setClose').click()");await pg.evaluate("document.querySelectorAll('#tabs button')[3].click()");await pg.wait_for_timeout(1500)
    await pg.evaluate("document.querySelector('[data-ro^=\"msell\"]').click()");await pg.wait_for_timeout(500)
    print('toast',await pg.evaluate("document.getElementById('toast').textContent"))
    await pg.screenshot(path='/tmp/acc2.png',full_page=False)
    print('pw leaked',await pg.evaluate("localStorage.getItem('vtm-settings').indexOf('\"pw\"')"))
    try:
      await pg.evaluate("__R.encode({template_id:312})")
    except Exception as e: print('gate ok')
    print('ERR',errs)
    await b.close()
asyncio.run(main())
