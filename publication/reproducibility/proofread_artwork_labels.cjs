const fs = require('fs');
const path = require('path');
const sharp = require('C:/Users/ayush/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/sharp');
const root=path.resolve(__dirname,'../outputs/GPR55_Publication_Package_Proofread');
(async()=>{
 const edits=[
  {file:'figures/Figure_14_PCA_projected_free_energy',width:5600,height:4000,replacements:[['Principal component sampling and projected free energy','Principal component sampling and projected energy']]},
  {file:'Graphical_Abstract',width:3984,height:1593,replacements:[['trajectory based reprioritization','trajectory based reprioritisation'],['Endpoint estimates','MM/GBSA (kcal/mol)']]}
 ];
 for(const job of edits){
  const svg=path.join(root,job.file+'.svg');let s=fs.readFileSync(svg,'utf8');
  for(const [a,b] of job.replacements){if(!s.includes(a)&&!s.includes(b))throw Error('Missing artwork label: '+a);s=s.replaceAll(a,b);}
  s=s.replaceAll('DejaVu Sans','Arial');
  fs.writeFileSync(svg,s,'utf8');
  const raster=sharp(Buffer.from(s),{limitInputPixels:false}).resize(job.width,job.height,{fit:'fill'}).flatten({background:'white'});
  await raster.clone().withMetadata({density:400}).png().toFile(path.join(root,job.file+'.png'));
  if(job.file.startsWith('figures/'))await raster.clone().withMetadata({density:400}).tiff({compression:'lzw'}).toFile(path.join(root,job.file+'.tif'));
 }
 console.log('Proofread Figure 14 title and graphical-abstract spelling/units; existing vector plots preserved.');
})().catch(e=>{console.error(e);process.exit(1);});

