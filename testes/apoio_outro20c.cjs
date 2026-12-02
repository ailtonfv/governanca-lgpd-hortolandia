const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const nenhum={name:'grupo',type:'checkbox',tagName:'INPUT',value:'Nenhuma identificada',checked:true},outro={name:'lista',type:'checkbox',tagName:'INPUT',value:'Outra situação',checked:false};
const form={querySelectorAll(){return [nenhum,outro];}};
function wrap(name){const input={required:false};return {dataset:{outroOrigem:name},hidden:false,childNodes:[{textContent:'Complemento'}],closest(){return form;},querySelector(){return input;},hasAttribute(){return true;},input};}
const grupo=wrap('grupo'),lista=wrap('lista'),eventos={};
const document={querySelectorAll(){return [grupo,lista];},addEventListener(k,f){eventos[k]=f;}};
vm.runInNewContext(fs.readFileSync('app/estaticos/outro.js','utf8'),{document,setTimeout:f=>f()});
assert.equal(grupo.hidden,true);assert.equal(lista.hidden,true);
const change=()=>eventos.change({target:{type:'select'}});
nenhum.checked=false;change();assert.equal(grupo.hidden,true);
outro.checked=true;change();assert.equal(lista.hidden,false);assert.equal(lista.input.required,true);
outro.checked=false;change();assert.equal(lista.hidden,true);assert.equal(lista.input.required,false);
console.log('Complemento oculto sem alternativa Outro, e abre/fecha ao marcar/desmarcar.');
