// Host OpenVideoHarness canvas-film with Skia. Only for trusted local film code.
const fs=require('fs'),path=require('path'),vm=require('vm'),{createCanvas}=require('@napi-rs/canvas')
const cv=createCanvas(1920,1080),folder=process.argv[2],src=path.resolve(folder,'site/src')
cv.style={}
const proto=Object.getPrototypeOf(cv.getContext("2d"));proto.reset??=function(){this.resetTransform();this.globalAlpha=1;this.clearRect(0,0,cv.width,cv.height)}
global.window={devicePixelRatio:Number(process.env.SCALE||1)}
global.document={fonts:[],getElementById:()=>cv,createElement:()=>createCanvas(1,1)}
for(let file of fs.readdirSync(src).filter(x=>x.endsWith('.js')).sort())
 vm.runInThisContext(fs.readFileSync(path.join(src,file),'utf8'),{filename:file})
async function run(){
 const film=window.film
 await film.ready
 let fps=Number(process.argv[5]||30)
 for(let n=+process.argv[3];n<+process.argv[4];n++){
   film.frame(n/fps,{layer:'scene'})
   if(n%300===0)fs.writeFileSync(path.join(folder,'frame'+n+'.jpg'),cv.toBuffer('image/jpeg',92))
   if(!process.stdout.write(cv.data()))await new Promise(resolve=>process.stdout.once('drain',resolve))
 }
}
run().catch(e=>{console.error(e);process.exitCode=1})
