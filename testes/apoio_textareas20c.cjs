const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const t={tagName:'TEXTAREA',value:'Texto de teste',offsetParent:{},scrollHeight:130,style:{}},hidden={offsetParent:null,style:{}};
const eventos={},document={readyState:'complete',querySelectorAll(){return [t,hidden];},addEventListener(k,f){eventos[k]=f;}};
const window={addEventListener(){}};
vm.runInNewContext(fs.readFileSync('app/estaticos/textareas_expansiveis.js','utf8'),{document,window,setTimeout:f=>f()});
assert.equal(t.style.height,'134px');assert.equal(t.style.overflowY,'hidden');assert.deepEqual(hidden.style,{});
t.scrollHeight=260;eventos.input({target:t});assert.equal(t.style.height,'264px');assert.equal(t.value,'Texto de teste');
