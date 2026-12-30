import {request} from './api.js';
import {views} from './config.js';
import {dashboard,el,money} from './dashboard.js';
const content=document.querySelector('#content'), dialog=document.querySelector('#editor'), form=document.querySelector('#record-form');
let view='dashboard', editing=null, messageTimer;
const message=document.querySelector('#message');
function notify(text,error=false){clearTimeout(messageTimer);message.textContent=text;message.hidden=false;message.className=error?'error':'';messageTimer=setTimeout(()=>message.hidden=true,4500);}
async function show(next){
  view=next;
  document.querySelectorAll('nav button').forEach(b=>b.classList.toggle('active',b.dataset.view===next));
  document.querySelector('#page-title').textContent=views[next]?.title||'Overview';
  document.querySelector('#page-desc').textContent=views[next]?.desc||'Everything in one place, for your big day.';
  content.replaceChildren(el('p','Loading…'));
  try{if(next==='dashboard'){await dashboard(content);return;}
    const [rows,guests]=await Promise.all([request(next), ['rsvps','seating'].includes(next)?request('guests'):Promise.resolve([])]);
    if(view!==next)return;
    const toolbar=el('div',undefined,'toolbar');toolbar.append(el('p',rows.length+' records'));const add=el('button','+ Add record','primary');add.onclick=()=>openEditor(null,guests);toolbar.append(add);
    const wrap=el('div',undefined,'table-wrap'),table=el('table'),head=el('thead'),hr=el('tr');
    for(const [,label] of views[next].fields)hr.append(el('th',label));hr.append(el('th','Actions'));head.append(hr);table.append(head);
    const tbody=el('tbody');
    for(const row of rows){const tr=el('tr');
      for(const [key,,type] of views[next].fields){let value=row[key];if(type==='guest')value=guests.find(g=>g.id===value)?.name||value;if(type==='number')value=money(value);if(type==='time')value=String(value).slice(0,5);const td=el('td');if(key==='status')td.append(el('span',value,'status '+value));else td.textContent=(value===null||value===undefined||value==='')?'—':value;tr.append(td);}
      const actions=el('td',undefined,'actions'), edit=el('button','Edit'),del=el('button','Delete','danger');
      edit.onclick=()=>openEditor(row,guests);del.onclick=async()=>{if(!confirm('Delete this record?'))return;try{await request(next+'/'+row.id,{method:'DELETE'});notify('Record deleted');show(next);}catch(e){notify(e.message,true);}};
      actions.append(edit,del);tr.append(actions);tbody.append(tr);
    }
    table.append(tbody);wrap.append(table);if(!rows.length)wrap.append(el('p','No records yet. Add one to get started.','empty'));content.replaceChildren(toolbar,wrap);
  }catch(e){content.replaceChildren(el('p',e.message));notify(e.message,true);}
}
function openEditor(row,guests){
  editing=row;document.querySelector('#form-title').textContent=(row?'Edit ':'Add ')+views[view].title;
  const fields=document.querySelector('#fields');fields.replaceChildren();document.querySelector('#form-error').textContent='';
  for(const [name,label,type,options,optional] of views[view].fields){const field=el('label',label,'field');let input;
    if(type==='select'||type==='guest'){input=el('select');for(const item of(type==='guest'?guests.map(g=>[g.id,g.name]):options.map(o=>[o,o]))){const opt=el('option',item[1]);opt.value=item[0];input.append(opt);}}
    else{input=el('input');input.type=type==='integer'?'number':type;if(type==='number'||type==='integer'){input.min=type==='integer'?1:0;input.step=type==='integer'?1:'0.01';if(name==='table_number')input.max=12;}}
    input.name=name;input.required=!optional;if(row)input.value=type==='time'?String(row[name]).slice(0,5):row[name];field.append(input);fields.append(field);
  }dialog.showModal();
}
form.onsubmit=async e=>{e.preventDefault();const payload=Object.fromEntries(new FormData(form));for(const [name,,type] of views[view].fields)if(['number','integer','guest'].includes(type))payload[name]=Number(payload[name]);
  try{await request(view+(editing?'/'+editing.id:''),{method:editing?'PUT':'POST',body:JSON.stringify(payload)});dialog.close();notify('Record saved');show(view);}catch(e){document.querySelector('#form-error').textContent=e.message;}
};
document.querySelector('#close').onclick=document.querySelector('#cancel').onclick=()=>dialog.close();
document.querySelectorAll('nav button').forEach(b=>b.onclick=()=>show(b.dataset.view));
show('dashboard');
