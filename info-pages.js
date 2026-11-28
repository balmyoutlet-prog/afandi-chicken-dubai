/* Language toggle for the About / Contact / policy pages. Shares the homepage preference key. */
(function(){
  'use strict';
  var KEY='affandi-lang-v2';
  var root=document.documentElement;
  function save(v){try{localStorage.setItem(KEY,v);localStorage.setItem('affandi-language-seen-v2','1')}catch(_){}}
  function apply(lang){
    root.lang=lang;
    root.dir=lang==='ar'?'rtl':'ltr';
    var btn=document.getElementById('languageSwitch');
    if(btn){btn.textContent=lang==='ar'?'EN':'ع';btn.setAttribute('aria-label',lang==='ar'?'Switch to English':'التبديل إلى العربية')}
    var title=root.getAttribute('data-title-'+lang);
    if(title)document.title=title;
  }
  apply(root.lang==='en'?'en':'ar');
  var btn=document.getElementById('languageSwitch');
  if(btn)btn.addEventListener('click',function(){var next=root.lang==='ar'?'en':'ar';save(next);apply(next)});
  var y=document.getElementById('footerYear');
  if(y)y.textContent=String(new Date().getFullYear());
})();
