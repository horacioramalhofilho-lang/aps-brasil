const assert=require('node:assert/strict');
const src=require('node:fs').readFileSync(__dirname+'/index.html','utf8').split('<script>')[1].split('</script>')[0];
new Function(src);
const {patterns,usReport}=new Function(src.slice(src.indexOf('const patterns='),src.indexOf('const uf='))+'return {patterns,usReport}')();
patterns.forEach((p,i)=>{
 const flags=p[1].map(()=>true);
 const render=()=>usReport(i,'direito','9.2',flags,false);
 assert(render().includes(p[2]));
 assert.equal(render().includes('9,2 mm'),p[5]);
 assert.equal(render().includes('direito.'),p[4]);
 if(p[4])assert.equal(usReport(i,'','',flags,false),'');
 assert(usReport(i,'esquerdo','',flags,true).includes('insuficientes'));
 flags[0]=false;
 assert(render().includes('insuficientes'));
 flags.fill(false);
 assert.equal(render(),'');
});
