(() => {
'use strict';
const base='https://cksuaxijtroccbknvimp.supabase.co';
const key='sb_publishable_bM0qk32xZVWCB6qsCcQ9yw_HIFHhAxS';
const $=id=>document.getElementById(id);
let token='', rows=[], loading=false, generation=0;
const date=v=>new Intl.DateTimeFormat('en-IN',{timeZone:'Asia/Kolkata',dateStyle:'medium',timeStyle:'short'}).format(new Date(v));
const day=v=>new Intl.DateTimeFormat('en-CA',{timeZone:'Asia/Kolkata'}).format(new Date(v));
function category(r){
 if(r.page==='/travel')return 'Travel';
 if(r.page==='/real-estate')return 'Real Estate';
 if(r.page==='/media-production')return 'Media Production';
 const type=r.details?.biz_type||'';
 if(/travel|tour/i.test(type))return 'Travel';
 if(/real estate/i.test(type))return 'Real Estate';
 if(/clinic|dental|hair|physio/i.test(type))return 'Clinics';
 return type&&type!=='Other'?type:'General';
}
function el(tag,text,cls){const n=document.createElement(tag);if(text!==undefined)n.textContent=text;if(cls)n.className=cls;return n;}
function clear(message=''){
 generation++;token='';rows=[];$('enquiries').replaceChildren();$('dashboard').hidden=true;$('account').hidden=true;$('login-panel').hidden=false;$('password').value='';$('login-message').textContent=message;
}
async function request(path,options={}){
 const r=await fetch(base+path,{...options,headers:{apikey:key,Authorization:'Bearer '+token,'Content-Type':'application/json',...options.headers},cache:'no-store'});
 if(r.status===401){clear('Your session has expired. Please sign in again.');throw new Error('Please sign in again.');}
 if(!r.ok)throw new Error('Unable to load enquiries. Please try again.');
 return r;
}
function render(){
 const selected=$('category').value, q=$('search').value.trim().toLowerCase();
 const filtered=rows.filter(r=>(!selected||category(r)===selected)&&[r.name,r.company,r.phone,r.message].join(' ').toLowerCase().includes(q));
 $('enquiries').replaceChildren();$('empty').hidden=filtered.length>0;
 for(const r of filtered){
  const card=el('details',undefined,'enquiry'), summary=el('summary');
  const person=el('div',undefined,'person');person.append(el('strong',r.name),el('small',r.company||'Company not supplied'));
  summary.append(person,el('span',category(r),'badge'),el('span',date(r.created_at),'date'));
  const body=el('div',undefined,'detail'),dl=el('dl');
  const pairs=[['Mobile',r.phone],['Category',category(r)],['Status',r.status],...Object.entries(r.details||{}).filter(([,v])=>v),...Object.entries(r.attribution||{}).filter(([,v])=>v)];
  const labels={biz_type:'Business type',ad_budget:'Ad budget',leads_day:'Daily leads',decision:'Decision maker',production_type:'Production format',timeline:'Timeline',prod_budget:'Production budget'};
  for(const [k,v] of pairs){const group=el('div');group.append(el('dt',labels[k]||k.replaceAll('_',' ')));const dd=el('dd');if(k==='Mobile'){const a=el('a',v);a.href='tel:'+String(v).replace(/[^0-9+]/g,'');dd.append(a);}else dd.textContent=v;group.append(dd);dl.append(group);}
  body.append(dl,el('h3','Message'),el('p',r.message,'message'));
  card.append(summary,body);$('enquiries').append(card);
 }
 $('load-message').textContent=filtered.length+' of '+rows.length+' enquiries';
}
async function load(){
 if(loading||!token)return;loading=true;$('refresh').disabled=true;const current=generation;
 $('load-message').textContent='Loading enquiries…';
 try{
  const all=[];let offset=0;
  for(;;){const r=await request('/rest/v1/enquiries?select=*&order=created_at.desc,id.desc&limit=500&offset='+offset);const batch=await r.json();if(current!==generation)return;all.push(...batch);if(batch.length<500)break;offset+=500;}
  rows=all;const selected=$('category').value;
  const names=[...new Set(['Travel','Real Estate','Media Production','Clinics','General',...rows.map(category)])];
  $('category').replaceChildren(new Option('All categories',''),...names.map(n=>new Option(n,n)));$('category').value=names.includes(selected)?selected:'';
  $('total').textContent=rows.length;$('today').textContent=rows.filter(r=>day(r.created_at)===day(Date.now())).length;$('categories').textContent=new Set(rows.map(category)).size;
  render();$('updated').textContent='Updated '+date(Date.now());
 }catch(e){if(current===generation)$('load-message').textContent=e.message;}
 finally{loading=false;$('refresh').disabled=false;}
}
$('login-form').addEventListener('submit',async event=>{
 event.preventDefault();$('sign-in').disabled=true;$('login-message').textContent='Signing in…';
 try{
  const r=await fetch(base+'/auth/v1/token?grant_type=password',{method:'POST',headers:{apikey:key,'Content-Type':'application/json'},body:JSON.stringify({email:$('email').value.trim(),password:$('password').value})});
  if(!r.ok)throw new Error('Sign-in failed. Check your email and password.');
  const session=await r.json();token=session.access_token;
  const access=await request('/rest/v1/dashboard_admins?select=user_id');
  if(!(await access.json()).length){clear();throw new Error('This account does not have dashboard access.');}
  $('password').value='';$('login-panel').hidden=true;$('dashboard').hidden=false;$('account').hidden=false;$('user-email').textContent=session.user.email;$('login-message').textContent='';
  await load();
 }catch(e){token='';$('login-message').textContent=e.message;}
 finally{$('sign-in').disabled=false;}
});
$('logout').addEventListener('click',()=>{const old=token;clear();fetch(base+'/auth/v1/logout',{method:'POST',headers:{apikey:key,Authorization:'Bearer '+old}}).catch(()=>{});});
$('refresh').addEventListener('click',load);$('category').addEventListener('change',render);$('search').addEventListener('input',render);
setInterval(()=>{if(!document.hidden)load();},60000);
})();
