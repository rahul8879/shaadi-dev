import {request} from './api.js';
export const money = value => new Intl.NumberFormat('en-IN',{style:'currency',currency:'INR',maximumFractionDigits:0}).format(value);
export function el(tag,text,cls){const node=document.createElement(tag);if(text!==undefined)node.textContent=text;if(cls)node.className=cls;return node;}
export async function dashboard(container){
  const data=await request('dashboard');
  const metrics=el('div',undefined,'metrics');
  for(const [title,value,hint] of [
    ['Total guests',data.guest_count,data.rsvp.pending+' responses pending'],
    ['Confirmed',data.rsvp.accepted,data.seated+' guests seated'],
    ['Budget spent',money(data.budget.actual),'of '+money(data.budget.planned)],
    ['Booked vendors',data.vendors_booked,'Confirmed suppliers']
  ]){const card=el('div',undefined,'card');card.append(el('small',title),el('div',value,'value'),el('p',hint,'hint'));metrics.append(card);}
  const grid=el('div',undefined,'dashboard-grid');
  function panel(title){const p=el('div',undefined,'panel');p.append(el('h2',title));grid.append(p);return p;}
  function line(p,label,value){const row=el('div',undefined,'line');row.append(el('span',label),el('strong',value));p.append(row);}
  function bar(p,pct){const b=el('div',undefined,'bar');const s=el('span');s.style.width=Math.min(100,Math.max(0,pct))+'%';b.append(s);p.append(b);}
  const r=panel('Invitation responses');bar(r,100*data.rsvp.accepted/Math.max(1,data.guest_count));for(const k of ['accepted','pending','declined'])line(r,k[0].toUpperCase()+k.slice(1),data.rsvp[k]);
  const b=panel('Budget overview');bar(b,100*data.budget.actual/Math.max(1,data.budget.planned));line(b,'Planned',money(data.budget.planned));line(b,'Actual',money(data.budget.actual));line(b,'Remaining',money(data.budget.remaining));
  const events=panel('Planned events');for(const e of data.upcoming_events)line(events,e.title,e.event_date+' · '+e.event_time.slice(0,5));
  if(!data.upcoming_events.length)events.append(el('p','No planned events'));
  const s=panel('Seating progress');line(s,'Assigned',data.seated);line(s,'Confirmed but not assigned',Math.max(0,data.rsvp.accepted-data.seated));
  container.replaceChildren(metrics,grid);
}
