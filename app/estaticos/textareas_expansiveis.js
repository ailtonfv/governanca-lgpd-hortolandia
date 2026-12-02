/* Apenas apresentação: não altera valores nem dispara eventos de edição. */
(() => {
 const ajustar=t=>{if(t.offsetParent===null)return;t.style.boxSizing='border-box';t.style.maxHeight='none';t.style.height='auto';t.style.height=Math.max(48,t.scrollHeight+4)+'px';t.style.overflowY='hidden';};
 const todas=()=>document.querySelectorAll('textarea').forEach(ajustar);
 document.addEventListener('input',e=>{if(e.target.tagName==='TEXTAREA')ajustar(e.target);});
 document.addEventListener('change',()=>setTimeout(todas,0));
 document.addEventListener('reset',()=>setTimeout(todas,0));
 document.addEventListener('toggle',todas,true);
 window.addEventListener('resize',todas);
 if(document.readyState==='complete')todas();else document.addEventListener('DOMContentLoaded',todas,{once:true});
})();
