// View-specific fields describe editable data without duplicating form code.
export const views = {
  guests:{title:'Guests',desc:'Manage invitations and guest preferences.',fields:[
    ['name','Name','text'],['email','Email','email',null,true],['phone','Phone','text',null,true],
    ['side','Family side','select',['bride','groom','both']],['meal','Meal preference','select',['vegetarian','vegan','non-vegetarian']]]},
  rsvps:{title:'RSVPs',desc:'Track responses and attendance.',fields:[
    ['guest_id','Guest','guest'],['status','Status','select',['pending','accepted','declined']],['note','Note','text',null,true]]},
  vendors:{title:'Vendors',desc:'Keep all wedding suppliers organised.',fields:[
    ['name','Vendor','text'],['category','Category','text'],['quote','Quote (₹)','number'],['contact','Contact','text',null,true],['status','Status','select',['shortlisted','booked','cancelled']]]},
  budget:{title:'Budget',desc:'Compare planned and actual wedding expenses.',fields:[
    ['item','Item','text'],['category','Category','text'],['planned','Planned (₹)','number'],['actual','Actual (₹)','number']]},
  seating:{title:'Seating',desc:'Assign accepted guests to tables (8 seats each).',fields:[
    ['guest_id','Guest','guest'],['table_number','Table number','integer']]},
  events:{title:'Events',desc:'Plan the schedule, venues and ceremonies.',fields:[
    ['title','Event','text'],['event_date','Date','date'],['event_time','Time','time'],['venue','Venue','text'],['status','Status','select',['planned','completed','cancelled']]]},
};
