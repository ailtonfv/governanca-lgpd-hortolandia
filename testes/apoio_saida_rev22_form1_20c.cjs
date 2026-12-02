const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const alvo=()=>({eventos:{},addEventListener(k,f){this.eventos[k]=f;}});
const form=alvo(),window=alvo(),document=alvo(),botao={hidden:false};
const campo={name:'r:5.1',type:'checkbox',checked:false,value:'Outro'};
const texto={name:'r:14.2.2',type:'textarea',value:'Texto salvo'},token={name:'comando',type:'hidden',value:'um'};
form.elements=[campo,texto,token];document.readyState='loading';
document.getElementById=id=>id==='respostas-bloco'?form:botao;
vm.runInNewContext(fs.readFileSync('app/estaticos/saida_rev22_form1.js','utf8'),{document,window,setTimeout:f=>f()});
// Inicialização anterior ao estado inicial não deve disparar aviso.
campo.checked=true;document.eventos.DOMContentLoaded();
const sair=()=>{let aviso=false;window.eventos.beforeunload({preventDefault(){aviso=true;}});return aviso;};
assert.equal(sair(),false); // abrir, rolar e sair
form.eventos.change();assert.equal(sair(),false); // evento sem mudança
texto.value='Alterado';form.eventos.input();assert.equal(sair(),true);assert.equal(botao.hidden,true);
texto.value='Texto salvo';form.eventos.input();assert.equal(sair(),false);assert.equal(botao.hidden,false);
token.value='dois';assert.equal(sair(),false);
campo.checked=false;form.eventos.change();assert.equal(sair(),true);
form.eventos.submit();assert.equal(sair(),false);
console.log('Saída: estado inicial, evento sem mudança, edição, reversão e envio conferidos.');
