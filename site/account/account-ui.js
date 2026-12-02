/* AI Step Guide accounts UI: sign-in modal, nav button, /account page, bookmark/favorite/checklist wiring. Needs config.js, disposable.js, i18n.js, account.js first. */
(function(){
"use strict";
var AV=window.AV,t=window.AV_t,CFG=AV.cfg,L=CFG.limits||{};
var lang=(document.documentElement.lang||"en").toLowerCase().split("-")[0];
var pre=(location.pathname.match(/^\/(ar|de|es|fr|hi|id|it|ja|ko|pt|ru|th|tr|vi)(\/|$)/)||[])[1];pre=pre?"/"+pre:"";
var privacyUrl=document.documentElement.getAttribute("data-av-privacy")||pre+"/privacy/",cookieUrl=document.documentElement.getAttribute("data-av-cookies")||pre+"/cookie-policy/",accountUrl=document.documentElement.getAttribute("data-av-account")||pre+"/account/";
function h(tag,a,kids){var e=document.createElement(tag);if(a)for(var k in a){var v=a[k];if(v==null||v===false)continue;if(k==="text")e.textContent=v;else if(k.slice(0,2)==="on")e.addEventListener(k.slice(2),v);else e.setAttribute(k,v===true?"":v)}
  (kids||[]).forEach(function(c){if(c!=null)e.appendChild(typeof c==="string"?document.createTextNode(c):c)});return e}
function msg(code){return t("e_"+code)===("e_"+code)?t("e_generic"):t("e_"+code)}
function uid(p){return p+Math.random().toString(36).slice(2,8)}
/* ---------- modal ---------- */
var modal=null,lastFocus=null;
function closeModal(){if(!modal)return;modal.remove();modal=null;document.documentElement.classList.remove("av-lock");if(lastFocus&&lastFocus.focus)lastFocus.focus()}
function trap(e){if(e.key==="Escape"){closeModal();return}if(e.key!=="Tab"||!modal)return;var f=modal.querySelectorAll('a[href],button:not([disabled]),input:not([disabled]),select,textarea');if(!f.length)return;var a=f[0],z=f[f.length-1];if(e.shiftKey&&document.activeElement===a){e.preventDefault();z.focus()}else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus()}}
function openModal(opt){
  opt=opt||{};if(!AV.auth.enabled()){alert(t("e_off"));return}
  closeModal();lastFocus=document.activeElement;
  var tid=uid("avt"),sid=uid("avs"),consent=h("input",{type:"checkbox",id:uid("avc"),required:true}),email=h("input",{type:"email",id:uid("ave"),autocomplete:"email",inputmode:"email",placeholder:"name@example.com",maxlength:254,required:true}),
  err=h("p",{class:"av-err",role:"alert","aria-live":"assertive"}),body=h("div"),
  cl=h("label",{class:"av-check","for":consent.id},[consent,h("span")]);
  var tpl=t("m_consent",{privacy:privacyUrl}).split(/<a href="[^"]*">|<\/a>/);/* safe split: [before, link text, after] */
  cl.lastChild.appendChild(document.createTextNode(tpl[0]));cl.lastChild.appendChild(h("a",{href:privacyUrl,target:"_blank",rel:"noopener",text:tpl[1]||t("p_privacy")}));cl.lastChild.appendChild(document.createTextNode(tpl[2]||""));
  function setErr(c){err.textContent=c?msg(c):""}
  function needConsent(){if(consent.checked){setErr();return false}err.textContent=t("m_need_consent");consent.focus();return true}
  var gBtn=h("button",{type:"button",class:"btn primary av-wide",onclick:function(){if(needConsent())return;gBtn.disabled=true;AV.auth.google().then(function(){closeModal();if(opt.done)opt.done()}).catch(function(e){setErr(e.avCode)}).then(function(){gBtn.disabled=false})}},[gIcon(),t("m_google")]);
  var send=h("button",{type:"submit",class:"btn av-wide",text:t("m_send")});
  var form=h("form",{novalidate:true,onsubmit:function(e){e.preventDefault();if(needConsent())return;send.disabled=true;send.textContent=t("m_sending");
    AV.auth.sendLink(email.value,opt.pending).then(function(){AV.store.setConsent();sent(email.value)}).catch(function(x){setErr(x.avCode);send.disabled=false;send.textContent=t("m_send")})}},
    [h("label",{"for":email.id,text:t("m_email")}),email,send]);
  function sent(addr){body.replaceChildren(h("div",{class:"av-sent"},[h("h3",{text:t("m_sent_t"),tabindex:"-1"}),h("p",{text:t("m_sent",{email:addr})}),
    h("button",{type:"button",class:"btn sm",text:t("m_wrong"),onclick:function(){build()}})]));var hh=body.querySelector("h3");if(hh)hh.focus()}
  function build(){body.replaceChildren(h("p",{class:"av-sub",text:t("m_sub")}),cl,gBtn,h("p",{class:"av-or",text:t("m_or")}),form,err,h("p",{class:"av-fine",text:t("m_nopass")}))}
  build();
  var box=h("div",{class:"av-box",role:"dialog","aria-modal":"true","aria-labelledby":tid},[h("button",{type:"button",class:"av-x","aria-label":t("m_close"),text:"×",onclick:closeModal}),h("h2",{id:tid,text:t("m_title")}),body]);
  modal=h("div",{class:"av-ov",onmousedown:function(e){if(e.target===modal)closeModal()},onkeydown:trap},[box]);
  document.body.appendChild(modal);document.documentElement.classList.add("av-lock");
  if(CFG.turnstileSiteKey)loadTurnstile(form,send);
  (gBtn).focus()}
function gIcon(){var s=document.createElementNS("http://www.w3.org/2000/svg","svg");s.setAttribute("viewBox","0 0 24 24");s.setAttribute("width","18");s.setAttribute("height","18");s.setAttribute("aria-hidden","true");s.innerHTML='<path fill="#04121a" d="M12 10.2v3.9h5.5c-.2 1.3-1.6 3.8-5.5 3.8a6.2 6.2 0 010-12.4c2 0 3.3.9 4 1.6l2.7-2.6A9.9 9.9 0 0012 2a10 10 0 100 20c5.8 0 9.6-4 9.6-9.8 0-.7-.1-1.2-.2-1.9z"/>';return s}
function loadTurnstile(form,btn){/* optional soft bot gate for the email-link form (client side; real enforcement = App Check, see docs/ACCOUNTS.md) */
  var box=h("div",{class:"cf-turnstile"});form.insertBefore(box,btn);btn.disabled=true;var s=document.createElement("script");s.src="https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit";s.async=true;
  s.onload=function(){window.turnstile.render(box,{sitekey:CFG.turnstileSiteKey,callback:function(){btn.disabled=false},"expired-callback":function(){btn.disabled=true}})};document.head.appendChild(s)}
/* ---------- nav slot ---------- */
function mountNav(){var slots=document.querySelectorAll("[data-av-nav]");if(!slots.length||!AV.auth.enabled())return;
  function paint(){var u=AV.auth.user();slots.forEach(function(s){s.replaceChildren();
    if(u)s.appendChild(h("a",{class:"av-nav",href:accountUrl,"aria-label":t("nav_account")},[h("span",{class:"av-ava","aria-hidden":"true",text:(u.displayName||u.email||"?").trim().charAt(0).toUpperCase()}),h("span",{class:"av-navt",text:t("nav_account")})]));
    else s.appendChild(h("button",{type:"button",class:"av-nav",onclick:function(){openModal()}},[h("span",{class:"av-navt",text:t("nav_signin")})]))})}
  paint();AV.on("auth",paint)}
/* ---------- auto wiring for content pages ---------- */
function wire(){
  function sync(){document.querySelectorAll("[data-av-save]").forEach(function(b){var on=AV.store.isSaved(b.getAttribute("data-av-save"));b.setAttribute("aria-pressed",on);b.textContent=on?t("b_saved"):t("b_save");b.classList.toggle("on",on)});
    document.querySelectorAll("[data-av-fav]").forEach(function(b){var on=AV.store.isFav(b.getAttribute("data-av-fav"));b.setAttribute("aria-pressed",on);b.textContent=on?t("b_faved"):t("b_fav");b.classList.toggle("on",on)});
    document.querySelectorAll("[data-av-progress]").forEach(function(box){var id=box.getAttribute("data-av-progress"),s=AV.store.getProgress(id).split(",");box.querySelectorAll('input[type=checkbox][data-av-i]').forEach(function(c){c.checked=s.indexOf(c.getAttribute("data-av-i"))>-1})})}
  document.addEventListener("click",function(e){var b=e.target.closest&&e.target.closest("[data-av-save],[data-av-fav]");if(!b)return;e.preventDefault();
    if(b.hasAttribute("data-av-save")){var k=b.getAttribute("data-av-save");AV.store.toggleSaved(k,{ti:(b.getAttribute("data-av-title")||document.title).slice(0,120),u:(b.getAttribute("data-av-url")||location.pathname).slice(0,200)})}else AV.store.toggleFav(b.getAttribute("data-av-fav"));sync()});
  document.addEventListener("change",function(e){var c=e.target;if(!c.matches||!c.matches("input[data-av-i]"))return;var box=c.closest("[data-av-progress]");if(!box)return;var on=[];box.querySelectorAll("input[data-av-i]").forEach(function(x){if(x.checked)on.push(x.getAttribute("data-av-i"))});AV.store.setProgress(box.getAttribute("data-av-progress"),on.join(","))});
  AV.on("change",sync);sync()}
/* ---------- /account page ---------- */
function mountPage(){var root=document.getElementById("av-account-page");if(!root)return;
  var flash=null;function note(text,kind){flash={t:text,k:kind||"ok"};render()}
  AV.on("merged",function(d){note(t("p_merge",{n:d.n}))});AV.on("status",function(d){if(d.s==="offline")note(t("p_offline"),"warn");else if(d.s==="limit")note(t("p_limit"),"warn")});AV.on("limit",function(){note(t("p_limit"),"warn")});
  AV.on("auth",render);AV.on("change",function(){if(!editing)render()});
  var editing=false,delOpen=false,delBusy=false,pendingDelete=false;
  function render(){var u=AV.auth.user(),p=AV.store.prefs();root.replaceChildren();
    root.appendChild(h("h1",{text:t("p_title")}));root.appendChild(h("p",{class:"sub",text:t("p_sub")}));
    if(flash){root.appendChild(h("p",{class:"av-flash "+flash.k,role:"status",text:flash.t}))}
    if(!u){root.appendChild(card(t("p_signedout_t"),[h("p",{text:t("p_signedout")}),h("button",{type:"button",class:"btn primary",text:t("nav_signin"),onclick:function(){openModal()}}),h("p",{class:"av-fine",text:t("p_local_note")})]))}
    else{
      var nm=h("input",{type:"text",id:"av-name",maxlength:80,value:p.name||u.displayName||"",autocomplete:"name"}),av=h("input",{type:"checkbox",id:"av-avatar",checked:!!p.avatar}),okb=h("span",{class:"av-fine",role:"status"});
      var pic=p.avatar&&u.photoURL?h("img",{class:"av-pic",src:u.photoURL,alt:"",width:56,height:56,referrerpolicy:"no-referrer"}):h("span",{class:"av-ava big","aria-hidden":"true",text:(nm.value||u.email||"?").charAt(0).toUpperCase()});
      root.appendChild(card(t("p_profile"),[h("div",{class:"av-row"},[pic,h("div",null,[h("p",{class:"av-k",text:t("p_email")}),h("p",{class:"av-v",text:u.email||""})])]),
        h("label",{"for":"av-name",text:t("p_name")}),nm,h("p",{class:"av-fine",text:t("p_name_help")}),
        u.photoURL?h("label",{class:"av-check","for":"av-avatar"},[av,h("span",{text:t("p_avatar")})]):null,
        h("button",{type:"button",class:"btn sm",text:t("p_save"),onclick:function(){AV.auth.saveProfile(nm.value,av.checked).then(function(){okb.textContent=t("p_saved");setTimeout(render,600)})}}),okb]));
      root.appendChild(card(t("p_prefs"),[h("label",{"for":"av-lang",text:t("p_lang")}),langSel(p),
        h("label",{class:"av-check"},[chk(!!p.news,function(v){AV.store.setPref("news",v)}),h("span",null,[t("p_news"),h("small",{class:"av-fine",text:t("p_news_help")})])]),
        h("label",{class:"av-check"},[chk(p.sync!==false,function(v){AV.store.setPref("sync",v)}),h("span",null,[t("p_sync"),h("small",{class:"av-fine",text:t("p_sync_help")})])])]));
      var ms=AV.auth.methods();
      root.appendChild(card(t("p_methods"),[h("ul",{class:"av-list"},[li(t("p_m_google"),ms.indexOf("google.com")>-1),li(t("p_m_email"),ms.indexOf("emailLink")>-1||ms.indexOf("password")>-1)])]));
      root.appendChild(card(t("p_session"),[h("button",{type:"button",class:"btn sm",text:t("p_signout_all"),onclick:function(){AV.auth.signOut().then(function(){flash=null;render()})}}),h("p",{class:"av-fine",text:t("p_signout_all_help")})]))}
    /* saved items + prompt library work signed in or out */
    root.appendChild(itemsCard());root.appendChild(promptsCard());
    var c=AV.store.counts(),used=AV.store.bytes(),max=L.docBudgetBytes||200000;
    var meter=h("div",{class:"av-meter",role:"progressbar","aria-valuemin":0,"aria-valuemax":max,"aria-valuenow":used,"aria-label":t("p_meter")},[h("i")]);meter.firstChild.style.width=Math.min(100,Math.round(used/max*100))+"%";
    var data=[h("p",{class:"av-k",text:t("p_meter")}),meter,h("p",{class:"av-fine",text:t("p_meter_of",{used:AV.fmtBytes(used),max:AV.fmtBytes(max)})}),h("p",{class:"av-fine",text:t("p_counts",{saved:c.saved,fav:c.fav,prompts:c.prompts,presets:c.presets,progress:c.progress})}),
      h("button",{type:"button",class:"btn sm",text:t("p_export"),onclick:doExport}),h("p",{class:"av-fine",text:t("p_export_help")})];
    root.appendChild(card(t("p_data"),data));
    if(u){root.appendChild(card(t("p_delete"),delOpen?delForm():[h("p",{text:t("p_delete_help")}),h("button",{type:"button",class:"btn sm danger",text:t("p_delete"),onclick:function(){delOpen=true;render()}})],"danger"))}
    var cs=AV.store.consentAt();
    root.appendChild(h("p",{class:"av-fine av-legal"},[cs?t("p_consent_at",{date:new Date(cs).toLocaleDateString(document.documentElement.lang||"en")})+" · ":"",h("a",{href:privacyUrl,text:t("p_privacy")})," · ",h("a",{href:cookieUrl,text:t("p_cookies")})]))}
  function card(title,kids,cls){var id=uid("avh");return h("section",{class:"av-card "+(cls||""),"aria-labelledby":id},[h("h2",{id:id,text:title})].concat(kids))}
  function li(n,on){return h("li",null,[h("span",{text:n}),h("span",{class:"av-pill "+(on?"on":""),text:on?t("p_m_on"):t("p_m_off")})])}
  function chk(v,fn){return h("input",{type:"checkbox",checked:!!v,onchange:function(e){fn(e.target.checked)}})}
  function langSel(p){var o=[["en","English"],["vi","Tiếng Việt"],["pt","Português"],["de","Deutsch"],["fr","Français"],["es","Español"],["id","Bahasa Indonesia"],["hi","हिन्दी"],["ja","日本語"],["ko","한국어"],["ru","Русский"],["tr","Türkçe"],["it","Italiano"],["ar","العربية"],["th","ไทย"]];
    var cur=p.lang||lang;return h("select",{id:"av-lang",onchange:function(e){AV.store.setPref("lang",e.target.value)}},o.map(function(x){return h("option",{value:x[0],selected:x[0]===cur,text:x[1]})}))}
  function itemsCard(){var m=AV.store.list("saved"),ks=Object.keys(m).sort(function(a,b){return m[b].t-m[a].t});
    return card(t("p_items"),[ks.length?h("ul",{class:"av-list"},ks.map(function(k){var v=m[k].v&&typeof m[k].v==="object"?m[k].v:{};var url=/^\/[^\/]/.test(v.u||"")?v.u:null;return h("li",null,[url?h("a",{href:url,text:v.ti||k}):h("span",{text:v.ti||k}),h("button",{type:"button",class:"btn sm",text:t("p_remove"),"aria-label":t("p_remove")+": "+(v.ti||k),onclick:function(){AV.store.toggleSaved(k)}})])})):h("p",{class:"av-fine",text:t("p_items_empty")})])}
  function promptsCard(){var list=AV.store.listPrompts();var ti=h("input",{type:"text",id:"av-pt",maxlength:120}),bd=h("textarea",{id:"av-pb",rows:5,maxlength:L.maxPromptChars||4000}),eid=null;
    function startEdit(p){editing=true;eid=p.id;ti.value=p.title;bd.value=p.body;bd.focus()}
    var save=h("button",{type:"button",class:"btn sm primary",text:t("p_lib_save"),onclick:function(){if(AV.store.savePrompt(eid,ti.value,bd.value)){editing=false;render()}}});
    var kids=[h("label",{"for":"av-pt",text:t("p_lib_title")}),ti,h("label",{"for":"av-pb",text:t("p_lib_body")}),bd,save];
    kids.push(list.length?h("ul",{class:"av-list av-prompts"},list.map(function(p){return h("li",null,[h("div",null,[h("strong",{text:p.title}),h("p",{class:"av-fine av-clip",text:p.body})]),h("div",{class:"av-act"},[
      h("button",{type:"button",class:"btn sm",text:t("p_lib_copy"),onclick:function(e){var b=e.target;(navigator.clipboard?navigator.clipboard.writeText(p.body):Promise.reject()).then(function(){b.textContent=t("p_lib_copied")}).catch(function(){})}}),
      h("button",{type:"button",class:"btn sm",text:t("p_lib_edit"),onclick:function(){startEdit(p)}}),
      h("button",{type:"button",class:"btn sm",text:t("p_lib_del"),onclick:function(){AV.store.deletePrompt(p.id)}})])])})):h("p",{class:"av-fine",text:t("p_lib_empty")}));
    if(list.length)kids.push(h("button",{type:"button",class:"btn sm",text:t("p_lib_export"),onclick:function(){download("prompts.json",JSON.stringify(list.map(function(p){return {title:p.title,prompt:p.body}}),null,2))}}));
    return card(t("p_lib"),kids)}
  function download(name,text){var a=h("a",{href:URL.createObjectURL(new Blob([text],{type:"application/json"})),download:name});document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove()},500)}
  function doExport(){AV.auth.exportAll().then(function(o){download("aistepguide-my-data-"+new Date().toISOString().slice(0,10)+".json",JSON.stringify(o,null,2))}).catch(function(){note(msg("generic"),"err")})}
  function delForm(){var inp=h("input",{type:"text",id:"av-del",autocomplete:"off"}),go=h("button",{type:"button",class:"btn sm danger",text:t("p_delete_go"),disabled:true,onclick:run}),e=h("p",{class:"av-err",role:"alert"});
    inp.addEventListener("input",function(){go.disabled=inp.value.trim().toUpperCase()!==t("p_delete_word")});
    function run(){go.disabled=true;go.textContent=t("p_deleting");
      AV.auth.reauth().then(function(){return AV.auth.deleteAccount()}).then(function(){flash={t:t("p_deleted"),k:"ok"};delOpen=false;render()}).catch(function(x){
        if(x.avCode==="needlink"){var u=AV.auth.user();AV.auth.sendLink(u.email,"delete").then(function(){e.textContent=t("m_sent",{email:u.email})}).catch(function(y){e.textContent=msg(y.avCode)})}else e.textContent=msg(x.avCode);go.disabled=false;go.textContent=t("p_delete_go")})}
    return [h("p",{text:t("p_reauth")}),h("label",{"for":"av-del",text:t("p_delete_confirm")}),inp,go,h("button",{type:"button",class:"btn sm",text:t("p_cancel"),onclick:function(){delOpen=false;render()}}),e]}
  /* returning from an email link (sign-in or re-auth for deletion) */
  (/[?&]oobCode=/.test(location.search)?AV.auth.ready():AV.auth.init()).then(function(){return AV.auth.isLink()}).then(function(isLink){
    if(!isLink)return;var em=AV.auth.pendingEmail(),act="";try{act=localStorage.getItem("av_pending_action")||""}catch(e){}
    function finish(addr){var p=act==="delete"?AV.auth.reauthWithLink(addr).then(function(){return AV.auth.deleteAccount()}).then(function(){flash={t:t("p_deleted"),k:"ok"}}):AV.auth.completeLink(addr);
      try{localStorage.removeItem("av_pending_action")}catch(e){}return p.then(function(){history.replaceState(null,"",location.pathname);render()}).catch(function(x){note(msg(x.avCode||"expired"),"err")})}
    if(em)return finish(em);
    var inp=h("input",{type:"email",id:"av-ce",autocomplete:"email",required:true}),box=h("div",{class:"av-card"},[h("p",{text:t("m_confirm_email")}),inp,h("button",{type:"button",class:"btn primary",text:t("m_confirm_btn"),onclick:function(){finish(inp.value.trim().toLowerCase())}})]);
    root.prepend(box)}).catch(function(){}).then(render)}
/* ---------- boot ---------- */
function boot(){AV.auth.init().catch(function(){});mountNav();wire();mountPage()}
window.AVUI={openModal:openModal,closeModal:closeModal,t:t};
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",boot);else boot();
})();
