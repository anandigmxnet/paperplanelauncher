const fs=require('fs');const html=fs.readFileSync(process.argv[2],'utf8');
const js=html.split('<script>')[1].split('</script>')[0];
const stub=()=>new Proxy(function(){}, {get:(t,k)=>k==='style'?{}:stub(), set:()=>true, apply:()=>stub()});
global.document={getElementById:()=>stub(),createElementNS:()=>stub()};
global.performance={now:()=>0};global.requestAnimationFrame=()=>{};
eval(js+`
let rel=null;for(let d=0;d<=18.5;d+=0.25){if(!toothHitsFoot(d,1)){rel=d;break;}}
console.log('release angle',rel);
console.log('lift at travel 0',liftNeededFor(0),'at 8',liftNeededFor(8),'at 12',liftNeededFor(12),'at 30',liftNeededFor(30),'at 172',liftNeededFor(172));
state.mode='firing';let t=0;while(state.mode!=='locked'&&t<5){step(0.016);t+=0.016;}
console.log('after fire: travel',state.sledTravel,'mode',state.mode,'t',t.toFixed(2));
state.mode='reloading';t=0;let maxLift=0;while(state.mode!=='locked'&&t<10){step(0.016);maxLift=Math.max(maxLift,state.searDeg);t+=0.016;}
console.log('after reload: travel',state.sledTravel,'sear',state.searDeg,'max lift',maxLift,'held',isHeldByTooth());
`);
