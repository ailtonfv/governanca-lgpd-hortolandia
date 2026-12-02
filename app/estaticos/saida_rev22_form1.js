/* Compara respostas, não eventos de inicialização, rolagem ou comandos. */
(() => {
 function iniciar() {
  const form=document.getElementById('respostas-bloco'); if(!form)return;
  const estado=()=>JSON.stringify([...form.elements]
   .filter(x=>x.name&&!['hidden','submit','button','reset'].includes(x.type))
   .map(x=>[x.name,x.type,['checkbox','radio'].includes(x.type)?x.checked:x.value]));
  const salvo=estado(); let enviando=false;
  const atualizar=()=>{const b=document.getElementById('apresentacao-apa');if(b)b.hidden=estado()!==salvo;};
  form.addEventListener('input',atualizar);form.addEventListener('change',atualizar);
  form.addEventListener('reset',()=>setTimeout(atualizar,0));
  form.addEventListener('submit',()=>{enviando=true;});
  window.addEventListener('beforeunload',event=>{
   if(!enviando&&estado()!==salvo){event.preventDefault();event.returnValue='';}
  });
 }
 if(document.readyState==='complete')iniciar();else document.addEventListener('DOMContentLoaded',iniciar,{once:true});
})();
