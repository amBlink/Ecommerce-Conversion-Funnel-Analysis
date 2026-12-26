const labels=['Visits','Product views','Add to cart','Checkout','Purchase'];
function summarize(rows,device='All',channel='All'){const selected=rows.filter(r=>(device==='All'||r[1]===device)&&(channel==='All'||r[2]===channel));return labels.map((_,i)=>selected.reduce((n,r)=>n+r[i+3],0));}
function rate(a,b){return b? (100*a/b).toFixed(1)+'%':'N/A';}
function render(){const t=summarize(sessions,document.getElementById('device').value,document.getElementById('channel').value);document.getElementById('kpis').innerHTML=[['Sessions',t[0]],['Purchases',t[4]],['Conversion',rate(t[4],t[0])],['Checkout completion',rate(t[4],t[3])]].map(([l,v])=>`<div class="kpi">${l}<strong>${v}</strong></div>`).join('');document.getElementById('funnel').innerHTML=labels.map((l,i)=>`<div class="stage"><span>${l} · ${t[i]} · ${rate(t[i],i?t[i-1]:t[0])} step rate</span><div class="track"><div class="bar" style="width:${t[0]?100*t[i]/t[0]:0}%"></div></div></div>`).join('');}
if(typeof document!=='undefined'){for(const id of ['device','channel'])document.getElementById(id).addEventListener('change',render);render();}
if(typeof module!=='undefined')module.exports={summarize,rate};
