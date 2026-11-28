(()=>{const $=id=>document.getElementById(id),num=id=>{const v=$(id).value;return v===''?null:Number(v)};
$('tabela').addEventListener('change',()=>{const v=$('tabela').value;if(!v)return;const [a,b,c]=v.split('|');$('p_in').value=a;$('p_out').value=b;$('p_cache').value=c||''});
$('tabela_p').addEventListener('change',()=>{const v=$('tabela_p').value;if(!v)return;const [a,b]=v.split('|');$('pp_in').value=a;$('pp_out').value=b});
function custoChamada(tin,tout,pin,pout,pref,pcache){const rep=tin*pref,novo=tin-rep;return (novo*pin+rep*(pcache??pin)+tout*pout)/1e6}
function fmt(v,d){return v===null||!Number.isFinite(v)?'N/D':v.toLocaleString('pt-BR',{minimumFractionDigits:d,maximumFractionDigits:d})}
function calcular(){const pin=num('p_in'),pout=num('p_out'),tin=num('t_in'),tout=num('t_out'),k=num('k')||1,lat=num('lat'),app=num('app')||0,vol=num('vol'),cot=num('cot');
if([pin,pout,tin,tout,vol].some(v=>v===null)){$('status').textContent='Faltam preço, tokens ou volume.';return}
const serie=$('modo').value==='serie',h=(num('cache_resp')||0)/100,pref=(num('prefixo')||0)/100,g=(num('cascata')||0)/100,pc=num('p_cache');
const base=custoChamada(tin,tout,pin,pout,0,null)*k,latBase=lat===null?null:(serie?k*lat:lat)+app;
const ppin=num('pp_in'),ppout=num('pp_out'),cascata=ppin!==null&&ppout!==null;
let ot,l=lat;
if(cascata){const tpin=num('tp_in')??tin,tpout=num('tp_out')??tout,latp=num('lat_p');
ot=custoChamada(tpin,tpout,ppin,ppout,pref,null)+g*custoChamada(tin,tout,pin,pout,pref,pc);l=(latp===null||lat===null)?null:latp+g*lat}
else ot=custoChamada(tin,tout,pin,pout,pref,pc);
ot=ot*k*(1-h);const latOt=l===null?null:((serie?k*l:l)+app)*(1-h);
const linha=(n,c,l)=>`<tr><th scope="row">${n}</th><td>${fmt(c,6)}</td><td>${fmt(c*vol,2)}</td><td>${cot?fmt(c*vol*cot,2):'N/D'}</td><td>${fmt(l,2)}</td></tr>`;
$('resultado').innerHTML='<table><thead><tr><th>Cenário</th><th>USD por requisição</th><th>USD por mês</th><th>R$ por mês</th><th>Latência média de ponta a ponta (s)</th></tr></thead><tbody>'+linha('Atual',base,latBase)+linha('Com as otimizações',ot,latOt)+'</tbody></table>';
$('status').textContent='Cálculo feito. Copie a tabela e a conta para o documento do trio.'}
$('calcular').addEventListener('click',calcular);$('imprimir').addEventListener('click',()=>window.print());})();
