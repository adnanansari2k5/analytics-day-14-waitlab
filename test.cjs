const fs=require('fs'),assert=require('assert/strict');
const nodes={range:{value:8},arrival:{value:3}},document={getElementById:id=>nodes[id]??={}};
const js=fs.readFileSync('WaitLab.html','utf8').split('<script>')[1].split('</script>')[0];
eval(js+`
const csv=fs.readFileSync('results.csv','utf8').trim().split(/\\r?\\n/).slice(1);
assert.equal(csv.length,10);
csv.forEach((line,k)=>{
 const [s,l,m,p]=line.split(',').map(Number);
 for(let t=0;t<60;t++){
 const x=model(k,t);
 assert.equal(x.mean,m);assert.equal(Math.round(x.tail*100),p);
 assert.equal(x.next,[0,s,20,20+s,40,40+s,60].find(v=>v>=t));
 }
});
el('even').onclick();assert.equal(el('mean').textContent,'5.00 min');
el('bunch').onclick();assert.equal(el('tail').textContent,'40%');
console.log('600 timetable checks and both presets passed');
`)
