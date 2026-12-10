# -*- coding: utf-8 -*-
"""页面美化（2026-12-09，impeccable）：build_site / build_board_site 生成页面时注入的额外样式和脚本。

去掉这个文件里的内容就回到旧样式。"""

EXTRA_CSS = r"""
/* ===== 2026-12-09 美化（impeccable），主站和两个子站共用 ===== */
:root{--sans:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif}
::selection{background:rgba(59,130,246,.35)}
.wrap{padding-top:14px}
.nav{gap:6px;margin-bottom:18px}
.nav a{padding:5px 13px;font-size:13px}
.nav a.on{background:rgba(59,130,246,.14);border-color:rgba(59,130,246,.55)}
h1{font-size:21px;letter-spacing:.3px}
.updated{font-family:var(--sans);font-variant-numeric:tabular-nums;font-size:12.5px}
/* 指数行：大数字 + 涨跌，下一行小字 */
.idx{font-family:var(--sans);margin:12px 0 18px;display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 10px}
.idx .ix-n{font-size:13px;color:var(--sub);width:100%}
.idx .ix-v{font-size:30px;font-weight:650;color:var(--txt);font-variant-numeric:tabular-nums;letter-spacing:-.3px}
.idx .ix-r{font-size:16px;font-weight:600;font-variant-numeric:tabular-nums}
.idx .ix-m{font-size:12px;color:var(--sub);width:100%}
/* 卡片 */
.card{padding:16px 16px 14px;border-radius:16px}
.card h2{font-size:15px;color:var(--txt);letter-spacing:0;margin:0 0 10px;display:flex;justify-content:space-between;align-items:center}
.card h2 .cnt{font-size:12px;font-weight:500;color:var(--sub)}
.status{font-size:24px}
.on-red .dot,.on-amber .dot,.on-blue .dot{box-shadow:none}
.on-green .dot{box-shadow:0 0 0 4px rgba(34,197,94,.16)}
.on-red .dot{box-shadow:0 0 0 4px rgba(239,68,68,.2)}
.on-neutral .dot{box-shadow:0 0 0 4px rgba(139,149,165,.14)}
/* 四条件进度 */
.segs{display:grid;grid-template-columns:repeat(4,1fr);gap:4px;margin:12px 0 2px}
.segs i{height:5px;border-radius:3px;background:var(--panel2)}
.segs i.y{background:var(--green)}
.cond{margin-top:10px}
.cond li{padding:8px 0;align-items:center;color:var(--sub)}
.cond li.y{color:var(--txt)}
.ck{flex:none;width:18px;height:18px;border-radius:50%;display:grid;place-items:center;border:1.5px solid #3a4250}
.ck svg{width:11px;height:11px;fill:none;stroke:currentColor;stroke-width:3;stroke-linecap:round;stroke-linejoin:round}
.cond li.y .ck{background:var(--green);border-color:var(--green);color:#0e1116}
/* 筑底：阈值刻度 */
.aux{gap:6px}
.auxpill{border-radius:7px}
.bars{gap:14px}
.bar-row .lab{font-size:12.5px}
.track{position:relative;height:8px;overflow:visible}
.fill{position:relative;z-index:1}
.thr{position:absolute;top:-3px;bottom:-3px;width:2px;border-radius:1px;background:#c8ced8;z-index:2}
.thr-l{font-size:11px;color:var(--sub);margin-top:4px;display:flex;justify-content:space-between}
/* 区块标题 */
.section h3{font-size:15px;color:var(--txt);letter-spacing:0}
.section h3 .hint{color:var(--sub)}
.rt h4{color:var(--txt);font-size:14px}
/* 表格 */
.scroll{border-radius:14px}
th{background:var(--panel);font-size:12px}
td{font-variant-numeric:tabular-nums}
tbody tr:nth-child(even) td{background:rgba(255,255,255,.015)}
tbody tr:hover td{background:rgba(59,130,246,.08)}
.bar-row .lab b,.rt .big b,.rt .meta b,.method code{font-family:var(--sans);font-variant-numeric:tabular-nums}
.rt .big b{font-weight:650}
.cur{font-family:var(--sans);font-variant-numeric:tabular-nums}
.typ .tname{font-size:12.5px}
.card h2{gap:10px;align-items:flex-start}
.card h2 .cnt{white-space:nowrap;flex:none;padding-top:2px}
"""

EXTRA_JS = r"""
/* 2026-12-09 美化（impeccable），主站和两个子站共用：在原页面渲染完之后调整 */
(function(){
  var q=function(s,r){return (r||document).querySelector(s)}, qa=function(s,r){return [].slice.call((r||document).querySelectorAll(s))};
  var a0=q('.nav a'); if(a0) a0.textContent=a0.textContent.replace(/^[^\u4e00-\u9fa5A-Za-z]+\s*/,'');
  var ix=q('#idxline'), b=ix&&q('b',ix);
  if(b){
    var name=(b.previousSibling&&b.previousSibling.textContent||'').trim(), ret=q('.pos,.neg',ix), txt=ix.textContent, k=txt.lastIndexOf('·');
    ix.innerHTML='<span class="ix-n">'+name+' · '+DATA.latest_date+'</span><span class="ix-v">'+b.textContent+'</span>'+
      (ret?'<span class="ix-r '+ret.className+'">'+ret.textContent+'</span>':'')+(k>=0?'<span class="ix-m">'+txt.slice(k+1).trim()+'</span>':'');
  }
  var tick='<svg viewBox="0 0 12 12"><path d="M2.5 6.2l2.3 2.3 4.7-5"/></svg>';
  qa('ul.cond').forEach(function(ul){
    var n=0, segs='', lis=qa('li',ul);
    lis.forEach(function(li){
      var mk=q('.mk',li); if(!mk) return;
      var y=mk.classList.contains('yes'); if(y) n++;
      segs+='<i class="'+(y?'y':'')+'"></i>';
      li.classList.add(y?'y':'n');
      mk.outerHTML='<span class="ck">'+(y?tick:'')+'</span>';
    });
    var card=ul.parentNode;
    if(card.classList.contains('card') && lis.length){
      var h=q('h2',card); if(h) h.innerHTML=h.textContent+'<span class="cnt">满足 '+n+' / '+lis.length+'</span>';
      ul.insertAdjacentHTML('beforebegin','<div class="segs" style="grid-template-columns:repeat('+lis.length+',1fr)">'+segs+'</div>');
    }
  });
  qa('.bar-row').forEach(function(row){
    var lab=q('.lab span',row), m=lab&&/阈值≥(\d+)%/.exec(lab.textContent); if(!m) return;
    lab.textContent=lab.textContent.replace(/（[^）]*阈值≥\d+%）/,'');
    var t=+m[1];
    q('.track',row).insertAdjacentHTML('beforeend','<i class="thr" style="left:calc('+t+'% - 1px)"></i>');
    row.insertAdjacentHTML('beforeend','<div class="thr-l"><span></span><span style="margin-right:calc('+(100-t)+'% - 2.2em)">阈值 '+t+'%</span></div>');
  });
})();
"""


def apply(html):
    """把额外样式放到 </style> 前、脚本放到 </body> 前。"""
    html = html.replace("</style>", EXTRA_CSS + "</style>", 1)
    i = html.rfind("</body>")
    html = html[:i] + "<script>" + EXTRA_JS + "</script>\n" + html[i:]
    import ui_review  # 2026-12-09 第二次美化（复盘风格 + 信号回看），见 ui_review.py
    return ui_review.apply(html)
