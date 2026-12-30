const urls=["https://mahadish.in/marathi/statistical_info_registered_factories?color=green","https://beta.midcindia.org/en/focus-sectors/automobiles/","https://beta.midcindia.org/wp-content/uploads/2026/07/Maharashtra-Logistics-Policy-2024.pdf#page=44","https://coreehs.com/case-studies/upgrading-safety-induction-animation-for-a-global-engineering-leader-danfoss-india/","https://www.santanu.biz/service/industrial-sop-technical-training-video-production-services-h9lj2Hk6eLY","https://mcciapune.com/events/events-landing-page/","https://www.viasell.co.in/animation-services.html","https://www.hse.gov.uk/work-equipment-machinery/training-competence.htm","https://www.indiacode.nic.in/bitstream/123456789/22041/1/a2020-37.pdf#page=22","https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147","https://github.com/ggml-org/whisper.cpp","https://ai.google.dev/gemini-api/docs/structured-output","https://github.com/pydantic/pydantic","https://github.com/astral-sh/uv","https://ai.google.dev/gemini-api/terms","https://github.com/FreeCAD/FreeCAD","https://github.com/CadQuery/cadquery","https://cadquery.readthedocs.io/en/latest/importexport.html","https://github.com/Maathony/forma-rust-blender-","https://github.com/tangency-labs/solidcraft","https://github.com/colmap/colmap","https://github.com/isl-org/Open3D","https://github.com/opencv/opencv","https://polyhaven.com/","https://helpx.adobe.com/creative-cloud/faq/mixamo-faq.html","https://docs.sarvam.ai/api/api-guides-tutorials/text-to-speech/how-to/set-the-language","https://github.com/motion-canvas/motion-canvas","https://ffmpeg.org/ffmpeg-filters.html","https://github.com/FFmpeg/FFmpeg","https://kdenlive.org/download/","https://github.com/AcademySoftwareFoundation/OpenTimelineIO","https://docs.sarvam.ai/api/getting-started/pricing","https://docs.sarvam.ai/api/getting-started/commercial-licensing"], intros=["नमस्कार! तुमच्या कारखान्यात नवीन ऑपरेटरला व्हीएमसी किंवा सीएनसी मशीन समजावून सांगताना एखादी गोष्ट वारंवार सांगावी लागते का?\n\nतुमच्या मशीनसारखं दिसणारं 3D मॉडेल वापरून त्या एका विषयावर मराठीत ३० ते ४५ सेकंदांचा छोटा व्हिडिओ बनवण्याचा माझा विचार आहे. सोबत एक छोटा नमुना पाठवत आहे. त्यातलं पॅनेल काल्पनिक आहे.\n\nतुमच्या सुपरवायझरशी २० मिनिटं बोलता येईल का? आधी विषय, वेळ आणि खर्च ठरवू. सध्या कोणतेही फोटो किंवा कागदपत्रं पाठवण्याची गरज नाही.","Could we take one question your supervisor gets repeatedly from new CNC operators and turn it into a short Marathi 3D lesson? The attached sample uses a fictional panel. I’d like to spend 20 minutes with your supervisor to understand the problem and decide whether a photo, a short video or a 3D view would explain it best. We can agree the scope and cost before exchanging any files."];
'use strict';
const $=q=>document.querySelector(q), all=q=>Array.from(document.querySelectorAll(q))
const present=document.documentElement.classList.contains('present'), video=$('video')
const read=k=>{try{return localStorage.getItem('shop-'+k)}catch{return null}}
const save=(k,v)=>{try{localStorage.setItem('shop-'+k,v)}catch{}}
let timer
function notice(t){$('#status').textContent=t;$('#status').hidden=false;clearTimeout(timer);timer=setTimeout(()=>$('#status').hidden=true,3000)}
async function copy(t,msg='Copied'){try{await navigator.clipboard.writeText(t);notice(msg)}catch{prompt('Copy this text',t)}}
let mr=false
$('#theme').onclick=()=>save('theme',document.documentElement.classList.toggle('dark')?'dark':'light')
$('#share').onclick=async()=>{
 const url=new URL('./?show=1',location.href).href
 if(navigator.share){try{await navigator.share({title:'Marathi 3D training pilot',url});return}catch(e){if(e.name==='AbortError')return}}
 copy(url,'Factory view link copied')
}
$('#lang').onclick=()=>{
 mr=!mr;$('#demo').lang=mr?'mr':'en'
 all('[data-mr]').forEach(el=>{if(!el.dataset.en)el.dataset.en=el.innerHTML;el.innerHTML=mr?el.dataset.mr:el.dataset.en})
 $('#lang').textContent=mr?'English':'मराठी'
}
$('#reply').onclick=()=>copy(mr?'आमच्या मशीनचा प्रकार __ आहे. ऑपरेटरचा प्रश्न __ आहे. आपण __ वाजता बोलू शकतो का?':'Our machine is __. Operators often ask __. Could we discuss a Marathi pilot on __ at __?','Reply template copied')
const cues=[['00:00','या पॅनेलवर इमर्जन्सी स्टॉपचं बटण कुठे आहे?','Where is the emergency stop button on this panel?'],['00:06','हे लाल बटण दिसतंय?','Can you see this red button?'],['00:08','हे इमर्जन्सी स्टॉपचं बटण आहे.','This is the emergency stop button.'],['00:11','हा एक नमुना आहे.','This is a sample.']]
$('#transcript').innerHTML=cues.map(([t,m,e])=>'<div><b>'+t+'</b><span lang="mr">'+m+'</span><span lang="en">'+e+'</span></div>').join('')
const play=async t=>{
 video.controls=true;$('#play').hidden=true
 if(t!==undefined)video.currentTime=t
 try{await video.play()}catch{notice('Use the video controls or download the MP4.')}
}
video.controls=false;$('#play').hidden=false
$('#play').onclick=()=>play(0)
video.addEventListener('play',()=>{$('#play').hidden=true;video.controls=true})
video.addEventListener('ended',()=>{$('#play').hidden=false})
all('[data-seek]').forEach(b=>b.onclick=()=>{play(+b.dataset.seek);if(video.getBoundingClientRect().top<0)video.scrollIntoView({block:'center'})})
video.ontimeupdate=()=>all('[data-seek]').forEach((b,i)=>b.classList.toggle('active',!video.ended&&i===(video.currentTime<6.1?0:video.currentTime<11.35?1:2)))
const titles=['Maharashtra DISH district factory data','MIDC automotive industry','Maharashtra logistics policy, page 44','CORE EHS induction example','Santanu Productions SOP films','MCCIA events','ViaSell price listing','UK HSE training guidance','India OSHWC Code, section 6','US OSHA energy controls','whisper.cpp','Gemini structured output','Pydantic','uv package manager','Gemini data terms','FreeCAD','CadQuery','CadQuery file exchange','Forma in Rust','SolidCraft in Rust','COLMAP','Open3D','OpenCV','Poly Haven assets','Mixamo terms','Sarvam languages','Motion Canvas','FFmpeg filters','FFmpeg repository','Kdenlive','OpenTimelineIO','Sarvam prices','Sarvam commercial terms']
const link=(i,t=titles[i])=>'<a target="_blank" rel="noopener" href="'+urls[i]+'">'+t+' ↗</a>'
const intro=(n,title,p)=>'<div class="kicker">STUDIO PLAN &nbsp; / &nbsp; 0'+n+'</div><h2>'+title+'</h2><p class="intro">'+p+'</p>'
const box=(t,b)=>'<article class="box"><h3>'+t+'</h3>'+b+'</article>'
const rows=data=>data.map(([a,b])=>'<div class="row"><b>'+a+'</b><span>'+b+'</span></div>').join('')
const folds=data=>data.map(([a,b])=>'<details><summary>'+a+'</summary><p>'+b+'</p></details>').join('')
function switcher(id,labels,onChange,start=0){
 const node=$(id); node.innerHTML=labels.map(v=>'<button type="button">'+v+'</button>').join('')
 const bs=Array.from(node.children)
 function go(i){bs.forEach((b,n)=>{b.classList.toggle('active',i===n);b.setAttribute('aria-pressed',i===n)});onChange(i)}
 bs.forEach((b,i)=>b.onclick=()=>go(i));go(start)
}
$('#market').innerHTML=intro(1,'Where to start in Pune','Industrial training is the first project of an independent studio. Approach the factory with the best access to a machine, a supervisor and reliable references.')+
'<div class="metrics">'+[['6,404','Registered factories in Pune district'],['8,72,502','Workers in the district table'],['3','Proposed first conversations']].map(([a,b])=>'<article class="metric"><b>'+a+'</b><span>'+b+'</span></article>').join('')+'</div><p class="hint">The '+link(0)+' table has no clear district reference year. These totals include factories outside MIDCs and do not establish paying demand.</p>'+
'<div class="tabs" id="routes"></div><div id="route" class="call"></div>'+
'<div class="columns">'+box('Three reasons to call',rows([['Induction','One panel feature that new hires repeatedly ask about.'],['Refresher','A second viewpoint to test whether experienced workers still recognise it.'],['New line','Show an approved comparison of old and new equipment.']]))+
box('What buyers can choose','<p>A supervisor demonstration, a labelled phone photo or a custom training film. Compare them on clarity, update cost and time away from production.</p><p>'+link(3)+' and '+link(4)+' illustrate established alternatives. Their examples are supplier claims.</p>')+'</div>'+
folds([['How to test the market','Call three local contacts. Ask how the last machine change was explained, what it cost, who approved it and when the next one is due. Seek a paid follow-on. '+link(5)],['Why these industrial belts?',link(1)+' describes the automotive concentration around Pimpri-Chinchwad. '+link(2)+' names the surrounding industrial areas. These are starting points for visits.']])
switcher('#routes',['Bhosari / PCMC','Chakan / Talegaon','Ranjangaon / OEMs'],i=>{
 const [role,q]=[['Owner or shift supervisor','Which feature do new hires need explained every week? Ask for a 20-minute discussion before requesting photos.'],['Plant safety lead or production engineer','What upcoming line change or contractor intake has an owner, a budget and a date?'],['Machine builder or commissioning team','Could one model support several installations? Identify who owns the CAD and who can approve reuse.']][i]
 $('#route').innerHTML='<h3>'+role+'</h3><p>'+q+'</p>'
})
const steps=[
['Intake','Identify the exact machine','Record manufacturer, model suffix, controller, year, installed options and changes. Collect only permitted overview, eye-level, side and detail images. Ask for two known dimensions and one independent check.','Input register, source versions and permissions. No live emergency demonstration.',[10,22]],
['Evidence','Check photos against the plant','Look up the exact OEM manual and page. Extract observations with source IDs, confidence and timestamps. Flag missing or conflicting evidence for the machine specialist. Keep client files local unless explicitly authorised.','An approved evidence record. Paid services still require permission and a retention check.',[11,12,14]],
['Model','Build the editable assembly','Prioritise permitted OEM CAD. Otherwise rebuild measured shapes parametrically. Import named parts to Blender, verify scale, pivots and two views. Preserve artist overrides in separate collections.','CAD source, a GLB for transfer and a Blender master. Review a single frame before animation.',[15,16,17,18]],
['Script','Check the meaning in Marathi','Set one learning goal, audience and role. Link each shot and action to an approved source. Review terminology with a Marathi speaker and the site specialist. Record lines and measure each cue.','Versioned storyboard, narration, review evidence and a timed shot list.',[25,31,32]],
['Animate','Direct motion at full frame rate','Frame the exact feature, use restrained PBR surfaces and keep labels readable. For later human actions, use an approved rig with hand targets, planted feet and contact checks from two angles.','Watermarked preview for sign-off. The current sample uses a camera move only.',[23,24]],
['Composite','Overlay the marker and subtitles','Render changed shots locally. Keep captions separate from the clean pictures. Check marker position and Devanagari text on a phone. Inspect cue timing, audio levels, beginning and end.','Captioned MP4, SRT, clean still, checks and version record.',[26,27,28,29,30]],
['Approve','Review the exact release','A machine specialist, Marathi reviewer and client safety lead check the version before workplace use. Obtain separate written permission for public excerpts. An altered machine or procedure triggers re-review.','A controlled training asset. An emergency stop and maintenance isolation are separate topics. Never infer a procedure from photos.',[7,8,9]]]
$('#workflow').innerHTML=intro(2,'From machine references to a reviewed film','Explore the proposed production sequence. Codex can automate file handling and recurring edits. People verify the machine, the language and each action.')+
'<div class="tabs" id="stages"></div><article class="call" id="step"></article><div class="columns">'+
box('What ran on this workstation',rows([['Still','1,680 × 790 in 6.59 seconds at 40 samples. Blender 4.5.1 Cycles on an RTX 3060.'],['GLB','Four named parts stayed within 0.1 mm on a Blender round trip. Geometry only.'],['Film','72 frames of camera movement, a hold and a return at 24 fps. Marathi narration and animated overlays.']]))+
box('The visual standard','<p>Use the “70% realistic” target as an art direction. Model panel thickness, fasteners, bevels, seams and the actual legends. Separate steel, rubber and plastic by roughness and reflections.</p><p>Prefer broad lights and subtle noise. Review at phone size before adding surface detail or characters.</p><a href="station.png" target="_blank" rel="noopener">Inspect full-resolution still ↗</a>')+'</div>'+
folds([['CAD and Rust comparison','Benchmark '+link(16)+', '+link(18)+' and '+link(19)+' on the same plate, flange and hinge. Change hole spacing and compare artist time, memory, dimensions and cleanup. Forma exports faceted STEP. The Rust and CAD imports have yet to be tested here.'],['Photo reconstruction limits',link(20)+' and '+link(21)+' are options for camera and point-cloud references. Reflections, occlusion and repeating features need manual review. Rebuild moving parts separately.'],['Coding and hand editing','Use Python, '+link(13)+', SQLite and Git for templates and synthetic fixtures. Keep generated geometry, manual art, rigs and shots separate. Use a staging file for revisions. Keep confidential site evidence out of public repositories.'],['Skills to develop','Learn reference capture, drawing interpretation and CAD first. Then practise materials, lighting, Marathi direction and audio editing. Add character rigging and batch automation after testing reuse.']])
switcher('#stages',steps.map((a,i)=>(i+1)+' '+a[0]),i=>{
 const [name,h,info,out,refs]=steps[i];$('#step').innerHTML='<h3>'+h+'</h3><p>'+info+'</p><p><b>Review point</b> &nbsp; '+out+'</p><div class="hint">'+refs.map(n=>link(n)).join(' &nbsp; ')+'</div>'
})
const terms=[
['Preview',0,4,0,'Show the existing sample or a 10 to 15 second proof. Cap effort at four hours.'],
['Partner pilot',4000,12,1000,'Test ₹3,000 to ₹5,000 once. One panel, one language, one revision. Agree travel separately.'],
['First paid film',22500,16,2000,'Test ₹18,000 to ₹30,000 for 45 to 60 seconds with a limited asset build.'],
['Repeat lesson',11000,7,1200,'Test ₹8,000 to ₹15,000 if the approved model is reusable. Requote changed hardware.']]
const field=(n,l,v,max='',min=0)=>'<label>'+l+'<input type="number" id="'+n+'" min="'+min+'" '+(max!==''?'max="'+max+'"':'')+' step="any" value="'+v+'"></label>'
$('#quote').innerHTML=intro(3,'What should the next lesson cost?','Change the assumptions to see how a discounted pilot compares with a paid film. Prices are experiments in Indian rupees, before applicable taxes.')+
'<div class="tabs" id="presets"></div><div class="split"><article class="box"><h3 id="preset"></h3><p id="scope"></p><div class="fields">'+field('price','Quoted price (₹)',22500)+field('hours','Founder hours',16)+field('rate','Hourly target (₹)',1000)+field('cash','Other costs (₹)',2000)+field('margin','Target margin (%)',20,99)+field('orders','Orders per year',6,'',1)+field('fixed','Annual overhead (₹)',0)+'</div><button class="outline" id="reset">Reset assumptions</button></article><article class="box total" id="summary" aria-live="polite"></article></div>'+
'<div class="columns">'+box('How to read the result','<p>Other costs cover travel, power, licences, specialist review and revisions per order. Enter fixed overhead separately. Include time spent on site, calls, animation and corrections.</p><p>Target quote = total order cost including overhead allocation divided by (1 − target margin). A 20% margin on ₹18,000 of cost requires ₹22,500.</p>')+
box('Pricing evidence','<p>The indexed '+link(6)+' listing mentioned ₹20,000 per minute for machine animation. The original page could not be retrieved in the initial review. Its scope and actual sales price are unknown.</p><p>Ask the buyer what the last training update cost. Collect an actual budget decision.</p>')+'</div>'+
folds([['Optional speech estimate','At the published entry rates, 1,500 characters cost ₹3 with Bulbul v4 Flash or ₹4.50 with v3 before GST. Retakes and review are extra. The demo uses a synthetic Marathi narrator from Sound. '+link(31)+' &nbsp; '+link(32)]])
const rupees=x=>(x<0?'−':'')+'₹'+Math.abs(x).toLocaleString('en-IN',{maximumFractionDigits:2})
function update(){
 const [p,h,r,c,m,o,f]=all('#quote input').map(e=>e.valueAsNumber)
 const out=$('#summary')
 if(all('#quote input').some(e=>!Number.isFinite(e.valueAsNumber)||!e.validity.valid)||!Number.isInteger(o)||!Number.isFinite((p+h*r+c+f)*o*100)){
  out.textContent='Fill all fields. Use non-negative amounts, a margin from 0 to 99 and a whole number of orders above zero.';return}
 const cost=h*r+c+f/o,net=p-cost
 out.innerHTML='<span>Target quote per order</span><output>'+rupees(cost/(1-m/100))+'</output><p>Includes founder time and allocated overhead.</p>'+
 [['Founder time',rupees(h*r)],['Total cost per order',rupees(cost)],['After cash costs, before time and overhead',rupees(p-c)],['Surplus per order',rupees(net)],['Margin at quoted price',p?(net/p*100).toFixed(1)+'%':'N/A'],['Annual surplus',rupees(net*o)]].map(([a,b])=>'<div class="row"><span>'+a+'</span><b>'+b+'</b></div>').join('')+'<p>'+(net<0?'The studio absorbs '+rupees(-net)+' per order at this rate.':'Projection only. Actual time and revisions determine the result.')+'</p>'
}
switcher('#presets',terms.map(d=>d[0]),i=>{const [t,p,h,c,desc]=terms[i];$('#price').value=p;$('#hours').value=h;$('#cash').value=c;$('#orders').value=i<2?1:6;$('#preset').textContent=t;$('#scope').textContent=desc;update()},2)
$('#quote').oninput=update
$('#reset').onclick=()=>{$('#fixed').value=0;$('#rate').value=1000;$('#margin').value=20;all('#presets button')[2].click()}
const milestones=['Choose the audience and one real question.','Identify the exact controller, model and retrofits.','Confirm photo, cloud processing and retention permissions.','Record the current SOP, manual revision and page.','Have the machine specialist confirm the panel and sources.','Obtain script and Marathi terminology approval.','Check an annotated photograph against the 3D still.','Review the timed preview and eliminate critical errors.','Record plant safety approval of the exact release privately.','Run an anonymous supervisor-led comprehension check.','Record hours, expenses and a follow-up decision.','Record the separate decision on portfolio rights.']
$('#trial').innerHTML=intro(4,'Run a four-week trial','Use a VMC or CNC station with a reliable reviewer. A press is a fallback if its documentation is better. The schedule is provisional.')+
'<div class="tabs" id="weeks"></div><div id="week" class="call"></div><div class="columns"><article class="box check"><h3>Readiness checklist</h3><p class="hint">Progress stays in this browser. Ticking a box cannot grant approval. Keep actual client records private.</p><b id="done"></b><progress class="progress" value="0" max="'+milestones.length+'"></progress>'+milestones.map((v,i)=>'<label><input type="checkbox" '+(read('mark'+i)==='1'?'checked':'')+'>'+v+'</label>').join('')+'<button id="clear" class="outline">Clear checklist</button></article><div>'+
box('The first message','<div class="tabs" id="message"></div><p id="draft" style="white-space:pre-line"></p><button id="copy" class="outline">Copy message</button>')+
box('20-minute discovery call',rows([['0–5 min','What changed? What do new operators repeatedly ask?'],['5–10 min','Show the sample. Would an annotated photo be enough?'],['10–15 min','Who owns the procedure, access rights and safety approval?'],['15–20 min','Agree a budget owner, next decision and date.']]))+'</div></div>'+
folds([['40-second storyboard','0–6 s: establish the approved machine view. 6–14 s: ask for identification before a marker appears. 14–25 s: reveal the verified label. 25–34 s: test recall from a different unmarked angle. 34–40 s: end with the supervisor prompt, revision and scope.'],['How to evaluate it','Invite 6 to 10 volunteers. Ask them to identify a feature on two comparable images before and after viewing. Record errors, hesitation and unfamiliar Marathi words. A possible goal is seven of eight correct on the second image. Investigate every critical misunderstanding. This exercise cannot certify competence.'],['What the studio should measure','Compare hands-on hours, review cycles and cash costs on the first film and the second film using the same model. Ask the buyer for a paid next module. Avoid collecting employee names.']])+
'<p><a href="field-notes.md" download>Download the visit worksheet and scripts ↓</a></p>'
const weeks=[['Talk to three contacts','Show the fictional sample, identify a real problem and name the reviewer.'],['Verify the scene','Collect authorised references. Compare an annotated photo with the first 3D still. If the photo is sufficient, change scope.'],['Produce and review','Record Marathi cues, assemble the preview and log corrections. Release only the reviewed version.'],['Check and pitch','Test comprehension, ask for excerpt permission and approach five medium plants and two OEMs. Seek a paid follow-up.']]
switcher('#weeks',weeks.map((_,i)=>'Week '+(i+1)),i=>$('#week').innerHTML='<h3>'+weeks[i][0]+'</h3><p>'+weeks[i][1]+'</p>')
switcher('#message',['मराठी','English'],i=>{$('#draft').textContent=intros[i];$('#draft').lang=i?'en':'mr'})
$('#copy').onclick=()=>copy($('#draft').textContent)
const checks=all('.check input')
function checkProgress(){const n=checks.filter(e=>e.checked).length;$('.progress').value=n;$('#done').textContent=n+' of '+checks.length+' checks complete'}
checks.forEach((e,i)=>e.onchange=()=>{save('mark'+i,e.checked?'1':'0');checkProgress()})
$('#clear').onclick=()=>{if(checks.some(e=>e.checked)&&confirm('Clear these checks on this device?'))checks.forEach(e=>{e.checked=false;e.onchange()})}
checkProgress()
const assets=[
 ['Factory proposal','PDF, 1 page','factory-pilot.pdf'],['Marathi demo','MP4, 14 seconds, 720p','marathi-demo.mp4'],['Share with a factory','ZIP with proposal and corrected video','factory-kit.zip'],['Marathi subtitles','SRT, UTF-8','marathi.srt'],
 ['Studio proposal','PDF, 10 pages including costs and strategy','studio-proposal.pdf'],['First visit worksheet','Markdown with Marathi and English messages','field-notes.md'],['High-resolution panel','PNG, 1,680 × 790','station.png'],['Editable still scene','Blender 4.5','Station.blend'],['Animated camera','Blender 4.5, 72 frames','Camera.blend'],['Production files','ZIP with both scenes, scripts, overlays and edited narration','production-files.zip']]
$('#files').innerHTML=intro(5,'Downloads and references','The proposal, cost assumptions and production sources are public. Use the factory view to present the pitch and sample on their own.')+
'<a class="primary" href="?show=1">Open factory view ↗</a><div class="cards links">'+assets.map(([a,b,f])=>'<a class="download" href="'+f+'" '+(f.endsWith('.pdf')||f.endsWith('.png')?'target="_blank" rel="noopener"':'download')+'><span>'+a+'<small>'+b+'</small></span><span>'+(f.endsWith('.pdf')||f.endsWith('.png')?'↗':'↓')+'</span></a>').join('')+'</div>'+
'<p class="hint">The production archive omits the frame cache. Render the sequence from Camera.blend before assembling. Review scripts before running them. These files illustrate a fictional panel.</p><h3>Research and software</h3><label>Filter '+titles.length+' references<input id="find" type="search" placeholder="Try Rust, training, CadQuery or Marathi"></label><div class="sources"></div>'
function search(){let term=$('#find').value.trim().toLowerCase();$('.sources').innerHTML=titles.map((a,i)=>(a+' '+urls[i]+(i===25?' Marathi':'' )).toLowerCase().includes(term)?link(i):'').join('')||'<p>No matching references.</p>'}
$('#find').oninput=search;search()
function route(){
 const id=present?'demo':location.hash.slice(1)
 const current=all('main>section').find(e=>e.id===id)||$('#demo')
 if(current!==$('#demo'))video.pause()
 all('main>section').forEach(el=>el.hidden=el!==current)
 all('nav a').forEach(a=>{if(a.hash==='#'+current.id){a.setAttribute('aria-current','page');if(!present)$('nav').scrollLeft=a.offsetLeft-60}else a.removeAttribute('aria-current')})
 window.scrollTo(0,0)
}
window.addEventListener('hashchange',route)
window.addEventListener('load',route);route()

