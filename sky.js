// Original astronomy graphics. Projected 3D points and procedural shaded spheres.
Object.assign(FILM,{lang:'en',timeline:false,duration:LENGTH,grain:0,fadeOut:.32})
const CHAPTERS=[], COVERS=[]
let udSeed=832
const rndUD=()=> (udSeed=udSeed*16807%2147483647)/2147483647
const udStars=Array.from({length:2100},()=>[rndUD(),rndUD(),rndUD(),rndUD()])
const udDust=Array.from({length:9800},(_,i)=>{
 const r=Math.pow(rndUD(),1.3),a=r*6+i%3*2.094+(.5-rndUD())*(1.3-r*.6)
 return [r*Math.cos(a),r*Math.sin(a),(rndUD()-.5)*(.14-r*.1),r]
})
function udArt(t,s,p,i){
 const c=X,m=p.mode,pi=Math.PI,cos=Math.cos,sin=Math.sin,blue='#8ad9fa',gold='#f6c278',white='#e8f2f9'
 function disk(x,y,r,k){c.beginPath();c.arc(x,y,r,0,2*pi);c.fillStyle=k;c.fill()}
 function glow(x,y,r,k){let g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,k);g.addColorStop(1,k.slice(0,7)+'00');c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r)}
 function line(x,y,a,b,col,w=2){c.strokeStyle=col;c.lineWidth=w;c.beginPath();c.moveTo(x,y);c.lineTo(a,b);c.stroke()}
 function label(str,x,y,size,col=white,f='sans-serif'){c.fillStyle=col;c.font='500 '+size+'px '+f;c.fillText(str,x,y)}
 c.fillStyle='#030914';c.fillRect(0,0,W,H)
 glow(1260,480,1090,'#12345699')
 c.fillStyle='#caeeff'
 for(let [a,b,d,l] of udStars){let q=d*d*3+.7;c.globalAlpha=.14+l*.7;c.fillRect((a*1920+t*(.6+6*d))%1920,b*1080,q,q)}
 c.globalAlpha=1
 let x=1290+(p.focus-.5)*600+cos(t*.14)*66,y=485+sin(t*.17)*36,R=305+65*s.u
 function planet(k,x,y,r){
  let sun=['sun','red','pulse'].includes(k)
  if(k==='pulse')r*=.82+.12*sin(t*2.1)
  glow(x,y,r*1.7,sun?'#ff8139ec':'#65ceff77')
  let g=c.createRadialGradient(x-r*.42,y-r*.44,r*.07,x,y,r)
  let hues={moon:['#fff5db','#928c83'],mars:['#ffca92','#a93820'],jupiter:['#ffe3bd','#986b58'],red:['#ffb05a','#dc3613'],sun:['#fff7cb','#ff9c28'],pulse:['#ffffff','#fdb75b']}
  let [a,b]=hues[k]||['#b6faf2','#216ba5']
  g.addColorStop(0,a);g.addColorStop(.64,b);g.addColorStop(1,sun?'#f55016':'#041325');disk(x,y,r,g)
  c.save();c.beginPath();c.arc(x,y,r,0,2*pi);c.clip();c.translate(x,y);c.rotate(-.23)
  if(k==='jupiter'){
   for(let j=-40;j<=40;j++){let yy=r*j/40;line(-r,yy,r,yy+4*sin(t*.5+j),'#'+(j%3?'fbb38044':'411b2366'),r*.022)}
   c.fillStyle='#a74e39';c.beginPath();c.ellipse(r*.34*cos(.23*t),r*.29,.21*r,.078*r,0,0,2*pi);c.fill()
  }else{
   for(let [a,b,d,h] of udStars.slice(0,r>210?1050:160)){
    let theta=a*2*pi+t*.055,lat=Math.asin(2*b-1)
    if(cos(theta)<0)continue
    let u=r*sin(theta)*cos(lat),v=r*sin(lat),q=r*(.009+d*d*.043)
    if(k==='moon'){disk(u,v,q,'#18142136');disk(u+q*.21,v+q*.32,q*.72,'#efdebf2b')}
    else disk(u,v,q*(1+h),h>.5?'#fff7ca19':'#72231118')
   }
  }
  if(!sun){let shade=c.createLinearGradient(-r,-r*.35,r,r*.35);shade.addColorStop(0,'#00051000');shade.addColorStop(.5,'#03091530');shade.addColorStop(.75,'#030914e8');shade.addColorStop(1,'#02040a');disk(0,0,r,shade)}
  c.restore()
 }
 if(['spiral','core','galaxy','stars'].includes(m)){
   c.save();c.translate(x,y);c.rotate(-.38)
   let tilt=m==='spiral'?.37:m==='core'?.18:.67+.15*sin(.16*t),sc=(m==='stars'?2100:675)*(1+.3*s.u)
   c.scale(1,tilt);glow(0,0,sc*.86,'#549adc66');glow(0,0,sc*.49,'#ff9c5c99');c.scale(1,1/tilt)
   let ca=cos(t*.063),sa=sin(t*.063)
   for(let j=0;j<udDust.length;j++){
    let [a,b,z,r]=udDust[j],u=a*ca-b*sa,v=a*sa+b*ca,q=sc/(1+.27*v),size=1+(j%7)*.48
    if(j%12===0)c.fillStyle=j%24?'#acdafa9b':'#fff6deae'
    c.fillRect(u*q,(tilt*v+z)*q,size,size)
   }
   glow(0,0,136,'#ffd39bfc');glow(0,0,56,'#ffffefff');c.restore()
 }else if(['orbit','solar'].includes(m)){
  planet('sun',x,y,76)
  for(let j=1;j<6;j++){let r=j*101,a=t*.27/Math.pow(j,.7)+j*2;c.beginPath();c.ellipse(x,y,r,r*.6,0,0,2*pi);c.strokeStyle='#87ceeb66';c.lineWidth=1.5;c.stroke();planet(['','moon','mars','earth','mars','jupiter'][j],x+r*cos(a),y+.6*r*sin(a),j===5?42:18)}
 }else if(['beam','wave','pair','parallax'].includes(m)){
  let base=x-405,end=x+375
  if(m==='parallax'){
   for(let q of [-1,1]){let xx=x+q*264;line(xx,782,x,360,blue);line(x,360,x-q*144,130,'#9acaff70');planet('earth',xx,782,55)}
   glow(x,360,110,gold+'cc');disk(x,360,13,white);disk(x+144*cos(t*.52),130,7,gold)
  }else{
   line(base,y,end,y,'#84cbe788')
   if(m==='wave'){for(let j=0;j<760;j+=3){let wave=u=>y+95*sin((u-t*92)*.045/(1+s.u));line(base+j,wave(j),base+j+3,wave(j+3),i>30?'#ff8666':blue,4)}}
   planet(m==='pair'?'earth':'sun',base,y,112);planet(m==='pair'?'moon':'earth',end,y,67)
   let xx=base+(end-base)*(.5-.5*cos(t*1.15));glow(xx,y,52,'#fce191ff');disk(xx,y,7,white)
  }
 }else if(m==='clock'||m==='lens'){
  for(let j=0;j<60;j++){let a=j*pi/30,r=j%5?320:300;line(x+r*sin(a),y-r*cos(a),x+340*sin(a),y-340*cos(a),blue,j%5?2:6)}
  if(m==='clock'){for(let [a,r] of [[t*.105,270],[1.9,172]])line(x,y,x+r*sin(a),y-r*cos(a),white,8);disk(x,y,16,gold)}
  else{for(let j=-4;j<=4;j++){line(x-320,y+j*48,x,y+j*48,blue);line(x,y+j*48,x+225,y,gold)}glow(x+225,y,75,'#fcebcfff')}
 }else planet(m,x,y,R)
 let grad=c.createLinearGradient(0,0,930,0);grad.addColorStop(0,'#020813f5');grad.addColorStop(.64,'#020813bb');grad.addColorStop(1,'#02081300');c.fillStyle=grad;c.fillRect(0,0,930,H)
 label('UNKNOWN  /  DETECTIVE',98,103,27,blue,'monospace')
 label('LIGHT     •     STUDY  '+String(i+1).padStart(2,'0'),98,433,24,gold,'monospace')
 let size=Math.min(84,1250/p.title.length);label(p.title,94,542,size,white,'serif')
 label(p.label,98,612,Math.min(34,1110/p.label.length),blue)
 line(98,670,98+355*s.u,670,gold,4)
 label('ILLUSTRATION   /   NOT TO SCALE',98,993,20,'#9fb5c7','monospace')
 line(96,1022,1824,1022,'#a0bed840');line(96,1022,96+1728*t/LENGTH,1022,blue,3)
}
const SHOTS=DATA.map((p,i)=>({id:'sky'+i,at:p.at,tin:LENGTH>DATA.length*2&&i&&p.act!==DATA[i-1].act?'dim':'cut',see:p.label,draw:(t,s)=>udArt(t,s,p,i)}))
