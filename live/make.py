"""สร้างเดโมเสียงจริง: python3 live/make.py <โฟลเดอร์ assets ของ @phosphor-icons/core>  (ใช้หน้าจอจาก ../src)"""
import base64,json,re,subprocess,sys,tempfile,shutil
from pathlib import Path
H=Path(__file__).parent; M=H.parent/"src"
BOT="BOT";SCB="SCB"
NBTC=dict(n="กสทช. ผ่านฐานเศรษฐกิจ",d="เตือนผู้แอบอ้างโทรแจ้งตัดสัญญาณ",u="https://www.thansettakij.com/tech/527922")
POL=dict(n="สำนักงานตำรวจแห่งชาติ ผ่านอินโฟเควสท์",d="เตือนตำรวจปลอมหลอกเหยื่อ",u="https://www.infoquest.co.th/?p=233089")
REP=dict(n="ตำรวจไซเบอร์ ผ่านแนวหน้า",d="3 สิ่งที่ตำรวจจริงไม่ทำ",u="https://www.naewna.com/local/917304")
# ช่วงที่ตัดมา (วินาทีนับจาก 54:42) ต้องตรงกับ demo.mp3
R=[(31.4,59.65),(73.1,87.9),(239.57,254.8),(306.3,315.2)]
def d(t):
    o=0
    for a,b in R:
        if a<=t<=b:return round(o+t-a,2)
        o+=b-a+.25
    raise ValueError(t)
def L(a,b,w,t,m=None,lv=None,h=None,p=None,s=None,ag=None,q=None):
    x=dict(at=d(a),w=w,t=t)
    if ag:x|=dict(ag=[ag],q=q)
    if m:assert m in t;x|=dict(m=m,lv=lv,h=h,p=p,s=s,al=d(b))
    return x
lines=[
L(31.4,0,"s","ผมไม่ได้ด่านะครับ"),
L(34.5,38.6,"s","จะชี้แจงให้รับทราบก่อน ว่าการทำงานของเจ้าหน้าที่จะต้องเป็นขั้นเป็นตอนนะครับ","การทำงานของเจ้าหน้าที่","y","ยังยืนยันไม่ได้ว่าเป็นเจ้าหน้าที่จริง","วางสาย แล้วโทรกลับไปถามหน่วยงานด้วยเบอร์ที่คุณหาเอง",BOT,ag="police",q="เจ้าหน้าที่"),
L(39.3,0,"s","ผมมารับสายให้คุณธนานนท์ ผมเองยังไม่ทราบเลยว่าคุณเป็นผู้เสียหายจริงหรือเปล่า"),
L(43.9,0,"s","หรือว่าคุณธนานนท์ตั้งใจมาก่อกวนนะครับ"),
L(45.8,0,"s","ผมเข้าเวรดึกนะ ผมไม่มีเวลาพักผ่อนเลย"),
L(49.6,0,"u","ต้องขอโทษผู้หมวดด้วยครับ แต่ผมไปเอาเอกสารให้ตอนนี้มันไม่ได้ครับ",ag="police",q="ผู้หมวด"),
L(55.4,0,"s","เข้าใจ คือวันนี้ไม่สะดวกใช่ไหม หรือยังไง"),
L(73.1,0,"s","แสดงว่าคุณธนานนท์ก็ให้ความสำคัญ เกี่ยวกับการที่ถูกนำข้อมูลไปใช้"),
L(78.1,81.6,"s","กลัวว่าจะถูกตัดในส่วนของหมายเลขที่มีการใช้งาน ถูกต้องไหมครับ","ถูกตัดในส่วนของหมายเลข","r","กสทช. ไม่โทรมาแจ้งตัดสัญญาณ","มุกขู่ตัดเบอร์ภายใน 2 ชั่วโมง เป็นมุกที่ กสทช. เคยออกมาเตือน",NBTC,ag="nbtc",q="ถูกตัดหมายเลข"),
L(82.7,87.8,"s","แล้วทำไมคุณธนานนท์ถึงไม่ดำเนินการในส่วนตรงนี้ให้แล้วเสร็จครับ","ทำไมคุณธนานนท์ถึงไม่ดำเนินการ","y","ปลายสายกำลังกดดันคุณ","มิจฉาชีพมักเร่งและกดดัน คุณหยุดคิดก่อนได้",SCB),
L(239.6,243.0,"s","เราพอจะมีบุคคลที่สามารถถ่ายเอกสารตรงนี้มาได้ไหม คุณธนานนท์","ถ่ายเอกสารตรงนี้มา","r","หน่วยงานรัฐไม่ดำเนินคดีทางโทรศัพท์","อย่าถ่ายบัตรหรือเอกสารส่วนตัวส่งให้คนที่โทรมา",POL),
L(243.1,0,"u","ไม่ได้จริง ๆ ครับ ไม่มีใครอยู่ เพราะเขาเวิร์กฟรอมโฮมกันวันนี้"),
L(249.6,0,"s","ไกลไหมครับ สำนักงานที่เราเอาเอกสาร"),
L(252.3,0,"u","ก็น่าจะเกินสองชั่วโมงแล้วล่ะครับ"),
L(306.4,0,"s","แล้วตัวคุณธนานนท์จะทำยังไงครับ จะดำเนินการด้วยตัวเองไหม"),
L(312.9,314.3,"s","ก็ต้องเดินทางกลับมาที่ประเทศไทยนะครับ","ต้องเดินทางกลับมาที่ประเทศไทย","y","แจ้งความคดีออนไลน์ผ่านเว็บหรือโทร 1441 ได้","ใช้เว็บ thaipoliceonline.go.th หรือไปสถานีตำรวจเองก็ได้",REP)]
js=json.dumps(lines,ensure_ascii=False);js=js.replace('"s": "BOT"','"s": BOT').replace('"s": "SCB"','"s": SCB')
t=(M/"index.html").read_text()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
i=t.index(" scam:{no:");j=t.index(" clinic:{no:")
t=t[:i]+" scam:{no:'021 345 6789',date:'20 ธันวาคม 69',time:'วันนี้ 10:24',len:68,lines:"+js+"},\n"+t[j:]
r("const text=l=>","const who=l=>l.w?`<small class=\"who\">${l.w==='s'?'ปลายสาย':'คุณ'}</small>`:'';\nconst text=l=>who(l)+(");r("`<mark class=\"${l.lv}\">${l.m}</mark>`):l.t;","`<mark class=\"${l.lv}\">${l.m}</mark>`):l.t);")
r('data-l="${i}">${l.t}</p>`','data-l="${i}">${text(l)}</p>`')
r("slice(0,idx+1)","slice(0,ai+1)",3)
r("clearTimeout(nextT);clearInterval(tick);closeSheet();","clearTimeout(nextT);clearInterval(tick);A.pause();closeSheet();")
r("let cur='',","const A=new Audio('data:audio/mpeg;base64,/*AUDIO*/');A.preload='auto';let ai=-1,cardAt=0;\nlet cur='',")
r("let tt;function toast","""/* เสียงจริง: ข้อความและคำเตือนเดินตามเวลาในไฟล์เสียง (ประกาศซ้ำเพื่อแทนของเดิม) */
function push(){const l=CALLS.scam.lines[++idx],p=document.createElement('p');p.className=l.w;p.innerHTML=text(l);$('#live').append(p);while($('#live').children.length>6)$('#live').firstChild.remove()}
function warn(i){const l=CALLS.scam.lines[ai=i];cardAt=A.currentTime;$('#alert').innerHTML=fact(l,true);$('#say').textContent=LV[l.lv][1]+' '+l.h;$('#alert .x').onclick=()=>$('#alert').innerHTML='';badges()}
function startCall(upto=-1){
  show('call');idx=ai=-1;$('#live').innerHTML='';$('#alert').innerHTML='';$('#clock').textContent='00:00';badges();const L=CALLS.scam.lines;
  if(upto>=0){while(idx<upto)push();$('#clock').textContent=mm(L[upto].al);warn(upto);return}
  A.currentTime=0;A.play().catch(()=>{show('incoming');toast('กดรับสายเพื่อเริ่มเสียง')});
  tick=setInterval(()=>{const t=A.currentTime;$('#clock').textContent=mm(t);
    while(idx<L.length-1&&L[idx+1].at<=t)push();
    for(let i=ai+1;i<=idx;i++)if(L[i].lv&&L[i].al<=t)warn(i);
    if($('#alert').firstChild&&!A.ended&&t-cardAt>7)$('#alert').innerHTML='';
    if(A.ended){clearInterval(tick);nextT=setTimeout(hangup,5000)}},60);
}
function line(){const n=CALLS.scam.lines[idx+1];if(!A.ended)A.currentTime=n?n.at:A.duration-.1}
function playUI(){const on=!A.paused&&!A.ended;$('#play').innerHTML=ico(on?'pause-fill':'play-fill');$('#play').setAttribute('aria-label',on?'หยุดเสียง':'เล่นเสียง')}
function playDetail(){if(!A.paused)return A.pause();clearInterval(tick);const s=+$('#seek').value;A.currentTime=s>=67?0:s;A.play();let was=-1;
  tick=setInterval(()=>{if(A.paused)return clearInterval(tick);const i=CALLS.scam.lines.findLastIndex(l=>l.at<=A.currentTime);seek(A.currentTime,i!==was);was=i},120)}
let tt;function toast""")
r("if(e.code==='KeyP'){paused=!paused;clearTimeout(nextT);if(!paused)nextT=setTimeout(line,600)}","if(e.code==='KeyP'&&!A.ended)A.paused?A.play():A.pause();")
r("$('#seek').oninput=e=>seek(+e.target.value);","$('#seek').oninput=e=>{if(call==='scam')A.currentTime=+e.target.value;seek(+e.target.value)};\n$('#play').onclick=playDetail;for(const e of ['play','pause','ended'])A.addEventListener(e,playUI);playUI();")
r("seek(c.lines[b.dataset.l].at,false)}","const s=c.lines[b.dataset.l].at;if(k==='scam')A.currentTime=s;seek(s,false)}")
r("seek(at,false);$('#talk').scrollTop=0;","seek(at,false);$('#play').hidden=k!=='scam';$('#talk').scrollTop=0;")
r('<div class="play"><input','<div class="play"><button id="play"></button><input')
r("<em>ต้นแบบ ข้อมูลสมมติ</em>","<em>${s.closest('#call,#detail')&&cur!=='x'?'เดโม เสียงจากคลิป':'ต้นแบบ ข้อมูลสมมติ'}</em>")
r("alert:()=>startCall(4),alert2:()=>startCall(6),found:()=>{startCall(7);found()}","alert:()=>startCall(8),alert2:()=>startCall(10),found:()=>{startCall(15);found()}")
r("openDetail('scam',26);toggle(4);seek(26)","openDetail('scam',34);toggle(8);seek(34)")
r("`<p data-l=\"${i}\">${text(l)}</p>`).join('');","`<p data-l=\"${i}\">${text(l)}</p>`).join('')+(k==='scam'?'<small class=\"who\" style=\"padding:16px 0\">เสียงตัดต่อจากวิดีโอ ผมคุยกับแก๊งค์คอลเซ็นเตอร์สดๆ บนยูทูบ ใช้เพื่อการศึกษา เบอร์และจำนวนคนบล็อกเป็นข้อมูลสมมติ</small>':'');")
r("</style>",""".who{display:block;font-size:13px;font-weight:500;color:var(--muted);line-height:1.4}
.live p{font-size:21px}.live p.u,.talk p:has(.who){font-weight:400}
#play{width:48px;height:48px;border-radius:50%;background:var(--ink);color:#fff;display:grid;place-items:center;margin:0 auto 4px}#play[hidden]{display:none}#play svg{width:22px;height:22px}
</style>""")
with tempfile.TemporaryDirectory() as w:
    w=Path(w);(w/"src").mkdir();(w/"src/index.html").write_text(t);shutil.copy(M/"build.py",w/"src");subprocess.run([sys.executable,w/"src/build.py",sys.argv[1]],check=True)
    (H/"index.html").write_text((w/"index.html").read_text().replace("/*AUDIO*/",base64.b64encode((H/"demo.mp3").read_bytes()).decode()))
print([ (l["at"],l.get("al")) for l in lines],(H/"index.html").stat().st_size//1024,"KB")
