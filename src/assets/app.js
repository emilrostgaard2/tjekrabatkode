(function(){
  "use strict";
  var S={get:function(k){try{return sessionStorage.getItem(k)}catch(e){return null}},set:function(k,v){try{sessionStorage.setItem(k,v)}catch(e){}}};
  function $(s,r){return (r||document).querySelector(s)}
  function $$(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))}
  function esc(s){return String(s).replace(/[&<>"']/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;","'":"&#39;"}[c]})}

  /* ---------- Menu ---------- */
  var mb=$(".menu-btn");if(mb){mb.addEventListener("click",function(){var n=$(".nav");var on=n.classList.toggle("on");mb.setAttribute("aria-expanded",on)})}

  /* ---------- Expiry (virker også hvis sitet ikke er bygget igen) ---------- */
  var today=new Date();today.setHours(0,0,0,0);
  $$("[data-exp]").forEach(function(el){
    var d=new Date(el.getAttribute("data-exp")+"T00:00:00");var days=Math.round((d-today)/864e5);
    if(days<0){el.classList.add("hidden-exp");return}
    var t=el.querySelector(".exp-tag");if(!t)return;
    if(days===0){t.textContent="Udløber i dag";t.className="tag urg exp-tag"}
    else if(days===1){t.textContent="Udløber i morgen";t.className="tag urg exp-tag"}
    else if(days<=7){t.textContent="Udløber om "+days+" dage";t.className="tag urg exp-tag"}
  });

  /* ---------- Copy ---------- */
  function copy(txt){
    if(navigator.clipboard&&window.isSecureContext){return navigator.clipboard.writeText(txt).then(function(){return true},function(){return legacy(txt)})}
    return Promise.resolve(legacy(txt));
  }
  function legacy(txt){var ta=document.createElement("textarea");ta.value=txt;ta.setAttribute("readonly","");ta.style.position="fixed";ta.style.opacity="0";document.body.appendChild(ta);ta.select();var ok=false;try{ok=document.execCommand("copy")}catch(e){}document.body.removeChild(ta);return ok}
  var toastEl;function toast(m){if(!toastEl){toastEl=document.createElement("div");toastEl.className="toast";toastEl.setAttribute("role","status");document.body.appendChild(toastEl)}toastEl.textContent=m;toastEl.classList.add("on");clearTimeout(toastEl._t);toastEl._t=setTimeout(function(){toastEl.classList.remove("on")},2200)}

  /* ---------- Modal ---------- */
  var modal=$("#codeModal"),lastFocus=null;
  function openModal(d){
    if(!modal)return;
    var mm=$(".m-mono",modal);if(d.logo){mm.innerHTML='<img src="'+esc(d.logo)+'" alt="" width="128" height="128">';mm.className="mono lg m-mono logo-img";mm.style.background=""}else{mm.textContent=d.ini;mm.className="mono lg m-mono";mm.style.background=d.color}
    $(".m-title",modal).textContent=d.title;
    $(".m-store",modal).textContent=d.store;
    $(".m-code",modal).textContent=d.code;
    var go=$(".m-go",modal);go.href=d.href;go.textContent="Gå til "+d.store+" →";
    var tr=$(".m-terms",modal);if(d.terms){tr.textContent=d.terms;tr.style.display=""}else{tr.style.display="none"}
    $(".copied",modal).textContent=d.copied?"✓ Koden er kopieret – indsæt den i kurven hos "+d.store:"Tryk Kopiér, og indsæt koden i kurven hos "+d.store;
    lastFocus=document.activeElement;modal.classList.add("on");modal.setAttribute("aria-hidden","false");document.body.style.overflow="hidden";
    setTimeout(function(){$(".m-copy",modal).focus()},30);
  }
  function closeModal(){if(!modal)return;modal.classList.remove("on");modal.setAttribute("aria-hidden","true");document.body.style.overflow="";if(lastFocus)lastFocus.focus()}
  if(modal){
    modal.addEventListener("click",function(e){if(e.target===modal||e.target.closest(".x"))closeModal()});
    document.addEventListener("keydown",function(e){if(e.key==="Escape")closeModal()});
    $(".m-copy",modal).addEventListener("click",function(){var c=$(".m-code",modal).textContent;copy(c).then(function(ok){$(".copied",modal).textContent=ok?"✓ Kopieret igen":"Markér koden og kopiér manuelt"})});
  }

  /* ---------- Reveal: åbner butikken i ny fane (default link-adfærd) + kopierer + viser kode ---------- */
  function markShown(el,code){
    el.classList.add("shown");el.classList.remove("peel");
    el.innerHTML='<span>'+esc(code)+'</span><span class="cp">Kopiér</span>';
  }
  function dataOf(el){return{id:el.getAttribute("data-id"),code:el.getAttribute("data-code"),store:el.getAttribute("data-store"),title:el.getAttribute("data-title"),terms:el.getAttribute("data-terms")||"",ini:el.getAttribute("data-ini"),logo:el.getAttribute("data-logo")||"",color:el.getAttribute("data-color"),href:el.getAttribute("href")}}
  $$("a.rev[data-code]").forEach(function(el){
    var d=dataOf(el);
    if(S.get("rv_"+d.id))markShown(el,d.code);
    el.addEventListener("click",function(e){
      if(el.classList.contains("shown")){e.preventDefault();copy(d.code).then(function(){toast("Koden "+d.code+" er kopieret")});return}
      // Almindeligt venstreklik: vores side med koden åbner i en ny fane (som får fokus),
      // og butikken indlæses i denne fane bagved. Brugeren bliver hos os og ser koden med det samme.
      if(e.button!==0||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;
      e.preventDefault();
      S.set("rv_"+d.id,"1");
      var here=location.pathname+"?kode="+encodeURIComponent(d.id)+"&k=1#"+d.id;
      var w=null;try{w=window.open(here,"_blank")}catch(x){}
      copy(d.code).then(function(ok){
        if(w){location.href=d.href}                       // butikken i fanen bagved -> cookie sættes
        else{d.copied=ok;openModal(d);markShown(el,d.code)}  // pop op-blokering: vis koden her, "Gå til butik" åbner linket
      });
    });
  });

  /* ?kode=ID viser koden (bruges af klikket ovenfor og af delbare links) */
  var m=location.search.match(/[?&]kode=([\w-]+)/);
  if(m){var el=$('a.rev[data-id="'+m[1]+'"]');if(el){var d=dataOf(el);d.copied=/[?&]k=1/.test(location.search);openModal(d);markShown(el,d.code);
    try{history.replaceState(null,"",location.pathname+location.hash)}catch(x){}}}

  /* ---------- Søgning ---------- */
  function initSearch(box){
    var input=$("input",box),list=$(".sugg",box),idx=-1,items=[];
    if(!input||!window.BRK_STORES)return;
    function norm(s){return s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g,"").replace(/æ/g,"ae").replace(/ø/g,"o").replace(/å/g,"a")}
    function render(){
      var q=norm(input.value.trim());if(!q){list.classList.remove("on");list.innerHTML="";return}
      items=window.BRK_STORES.filter(function(s){return norm(s[0]).indexOf(q)>-1||norm(s[3]).indexOf(q)>-1}).sort(function(a,b){return norm(a[0]).indexOf(q)-norm(b[0]).indexOf(q)}).slice(0,8);
      idx=-1;
      list.innerHTML=items.length?items.map(function(s){return'<li><a href="/rabatkode/'+s[1]+'/">'+esc(s[0])+(s[2]?'<small>'+esc(s[2])+'</small>':'<span style="color:#6b7785;font-size:.8rem">Se tilbud</span>')+'</a></li>'}).join(""):'<li style="padding:10px;color:#6b7785">Ingen butikker fundet – <a href="/butikker/">se alle butikker</a></li>';
      list.classList.add("on");
    }
    input.addEventListener("input",render);
    input.addEventListener("focus",render);
    input.addEventListener("keydown",function(e){
      var as=$$("a",list);
      if(e.key==="ArrowDown"){idx=Math.min(idx+1,as.length-1);e.preventDefault()}
      else if(e.key==="ArrowUp"){idx=Math.max(idx-1,0);e.preventDefault()}
      else if(e.key==="Enter"){var t=as[idx>-1?idx:0];if(t){location.href=t.href;e.preventDefault()}return}
      else return;
      as.forEach(function(a,i){a.classList.toggle("act",i===idx)});
    });
    document.addEventListener("click",function(e){if(!box.contains(e.target))list.classList.remove("on")});
  }
  $$(".search").forEach(initSearch);

  /* ---------- A-Å filter ---------- */
  var f=$("#storeFilter");
  if(f){f.addEventListener("input",function(){var q=f.value.toLowerCase();$$(".az-list li").forEach(function(li){li.style.display=li.textContent.toLowerCase().indexOf(q)>-1?"":"none"});$$(".az-group").forEach(function(g){g.style.display=$$("li",g).some(function(li){return li.style.display!=="none"})?"":"none"})})}
})();
