#!/usr/bin/env node
// Node.js 18+. Read only by default. Never run page scripts.
'use strict';
const fs=require('node:fs'), path=require('node:path');
const args=process.argv.slice(2);
const usage='node verify.cjs [verify | sync [--apply]] [--dir DIRECTORY]';
function check(condition,reason){if(!condition)throw new Error(reason)}
function run(){
 if(args.includes('--help')){console.log(usage);return}
 const action=args[0]&&!args[0].startsWith('--')?args.shift():'verify';
 const sync=action==='sync';
 check(sync||action==='verify',usage);
 let root=__dirname,write=false;
 while(args.length){
  const a=args.shift();
  if(a==='--dir'&&args[0]&&!args[0].startsWith('--'))root=path.resolve(args.shift());
  else if(sync&&a==='--apply')write=true;
  else throw new Error(usage);
 }
 function read(file){
  const target=path.join(root,file);
  check(fs.lstatSync(target).isFile(),file+' must be a regular file.');
  const source=fs.readFileSync(target,'utf8');
  check(!source.includes('\r'),file+' must use LF.');
  return source;
 }
 const css=read('tokens.css');
 check(css.endsWith('\n')&&!/<\/style/i.test(css),'Check the final newline and style delimiters in tokens.css.');
 const [baseSource,modes='',extra]=css.split('/* Display modes */');
 check(extra===undefined,'Duplicate display mode section.');
 const clean=s=>s.replace(/\/\*[\s\S]*?\*\//g,'');
 const refs=s=>[...s.matchAll(/var\(\s*(--[\w-]+)/g)].map(m=>m[1]);
 const declarations=s=>[...s.matchAll(/(--[\w-]+)\s*:\s*([^;{}]+)/g)].map(m=>[m[1],m[2].trim()]);
 const base=new Map();
 for(const [key,val] of declarations(clean(baseSource))){
  check(!base.has(key),'Duplicate token '+key);
  base.set(key,val);
 }
 check(base.size,'Missing base tokens.');
 function graph(tokens){
  const visiting=new Set(),done=new Set();
  function visit(k){
   check(tokens.has(k),'Unknown token '+k);
   if(done.has(k))return;
   check(!visiting.has(k),'Circular reference to '+k);
   visiting.add(k);
   for(const ref of refs(tokens.get(k)))visit(ref);
   visiting.delete(k);done.add(k);
  }
  for(const k of tokens.keys())visit(k);
 }
 graph(base);
 for(const [,body] of clean(modes).matchAll(/\{([^{}]*)\}/g)){
  const mode=new Map(base),seen=new Set();
  for(const [key,val] of declarations(body)){
   check(base.has(key),'Variant without base token '+key);
   check(!seen.has(key),'Duplicate token in one mode '+key);
   seen.add(key);mode.set(key,val);
  }
  graph(mode);
 }
 const dir=path.join(root,'components'),fragments=new Map();
 if(fs.existsSync(dir)){
  check(fs.lstatSync(dir).isDirectory(),'components must be a local directory.');
  for(const f of fs.readdirSync(dir).filter(n=>n.endsWith('.html'))){
   const key=f.slice(0,-5),raw=read('components/'+f);
   check(/^[a-z][a-z0-9-]*$/.test(key),'Invalid component name '+f);
   check(raw.endsWith('\n')&&/^<[a-z]/.test(raw)&&!/<(?:!doctype|html\b|head\b|body\b|script\b|style\b)|<!--\s*(?:BEGIN|END) COMPONENT:/i.test(raw),'Invalid fragment '+f);
   if(raw.startsWith('<template'))check(raw.startsWith('<template id="c-'+key+'">'),'Incorrect template ID in '+f);
   fragments.set(key,raw);
  }
 }
 const pages=fs.readdirSync(root).filter(n=>n.endsWith('.html')).sort();
 const guides=pages.filter(n=>/^visual-identity-v\d+\.html$/.test(n));
 check(guides.length===1,'Keep one active visual-identity-vN.html guide at the root.');
 const guide=guides[0],drafts=[],errors=[],changes=[],ids=new Map(),links=[];
 let commonStyle,tokenVersion;
 const note=(file,key)=>changes.push(file+' · '+key);
 const tokenBlock=/(<style id="tokens">\n\/\* BEGIN TOKENS (v\d+) \*\/\n)([\s\S]*?)(\/\* END TOKENS \2 \*\/\n<\/style>)/g;
 const block=/(<!-- BEGIN COMPONENT: ([a-z][a-z0-9-]*)( direct)? -->\n)([\s\S]*?)(<!-- END COMPONENT: \2 -->)/g;
 for(const file of [guide,...pages.filter(p=>p!==guide)]){
  const source=read(file),found=new Set();
  const requirePage=(test,msg)=>check(test,file+' · '+msg);
  const tokens=[...source.matchAll(tokenBlock)];
  requirePage(tokens.length===1&&tokens[0].index===source.search(/<style\b/i)&&
   tokens[0].index<source.indexOf('</head>')&&source.indexOf('<head>')>=0&&
   source.indexOf('<head>')<tokens[0].index&&(source.match(/<style id="tokens">/g)||[]).length===1,
   'Expected one token block as the first style in the head.');
  const version=tokens[0][2];
  if(file===guide)tokenVersion=version;
  requirePage(version===tokenVersion,'Token version differs from the guide.');
  requirePage((source.match(/\/\* (?:BEGIN|END) TOKENS v\d+ \*\//g)||[]).length===2,
   'Expected one pair of token markers.');
  const withTokens=source.replace(tokenBlock,(_,open,version,old,close)=>{
   if(old!==css)note(file,'tokens.css');
   return open+css+close;
  });
  const next=withTokens.replace(block,(_,open,key,direct,old,close)=>{
   requirePage(!found.has(key),'Duplicate copy of '+key);
   found.add(key);
   requirePage(fragments.has(key),'Missing source for '+key);
   const raw=fragments.get(key);
   const native=direct||raw.startsWith('<template')||(old.trim()&&!old.trimStart().startsWith('<template'));
   const copy=native?raw:'<template id="c-'+key+'">\n'+raw+'</template>\n';
   if(old!==copy)note(file,'components/'+key+'.html');
   return open+copy+close;
  });
  requirePage((source.match(/<!--\s*(?:BEGIN|END) COMPONENT:/g)||[]).length===2*found.size,
   'Incomplete or overlapping component markers.');
  if(file===guide)for(const key of fragments.keys())if(!found.has(key))errors.push(file+' · Missing demonstration markers for '+key);
  for(const [,key] of next.matchAll(/\bpart\(\s*['"]([\w-]+)['"]/g))if(!found.has(key))errors.push(file+' · Missing local copy of '+key);
  const shared=[...next.matchAll(/<style id="component-styles">([\s\S]*?)<\/style>/g)];
  requirePage(shared.length<=1,'Duplicate shared style block.');
  const common=shared[0]?.[1];
  if(file===guide)commonStyle=common;
  else if(common!==commonStyle)errors.push(file+' · Shared CSS differs from the guide.');
  const styles=[...next.replace(tokenBlock,'').matchAll(/<style\b([^>]*)>([\s\S]*?)<\/style>/g)]
   .filter(m=>!m[1].includes('id="fonts"')).map(m=>clean(m[2])).join('\n');
  const locals=new Set(declarations(styles).map(([k])=>k));
  for(const k of locals)if(base.has(k))errors.push(file+' · Local override of '+k);
  // A var() fallback permits optional local variables.
  for(const [,k,fallback] of styles.matchAll(/var\(\s*(--[\w-]+)\s*([,)])/g)){
   if(fallback!==','&&!base.has(k)&&!locals.has(k)&&!next.includes(k+':'))errors.push(file+' · Undefined reference '+k);
  }
  const literal=styles.match(/#[a-f\d]{3,8}\b|\b(?:rgb|hsl)a?\(|(?<![\w-])\d+(?:px|rem|em|vw|vh|ms)\b/i);
  if(literal)errors.push(file+' · Hard-coded visual value '+literal[0]);
  const html=next.replace(/<(script|style|template)\b[^>]*>[\s\S]*?<\/\1>/gi,'').replace(/<!--[\s\S]*?-->/g,'');
  for(const [,q,style] of html.matchAll(/\sstyle\s*=\s*(["'])(.*?)\1/gi)){
   for(const [k] of declarations(style))if(base.has(k))errors.push(file+' · Inline override of '+k);
  }
  const anchors=new Set();ids.set(file,anchors);
  for(const [,q,id] of html.matchAll(/\sid=(["'])(.*?)\1/g)){
   if(anchors.has(id))errors.push(file+' · Duplicate ID '+id);
   anchors.add(id);
  }
  if(/<script\b[^>]*\bsrc=|<link\b[^>]*rel=["']stylesheet|<iframe\b/i.test(next))errors.push(file+' · External runtime dependency.');
  for(const [,q,href] of html.matchAll(/<a\b[^>]*?\shref=(["'])(.*?)\1/gi))links.push([file,href]);
  if(next!==source)drafts.push({file,source,next});
 }
 for(const [from,href] of links){
  if(/^(?:https?:|mailto:|tel:)/i.test(href))continue;
  const [target,hash]=href.split('#'),page=target.split('?')[0].replace(/^\.\//,'')||from;
  if(!href||href==='#'||!ids.has(page)||(hash&&!ids.get(page).has(decodeURIComponent(hash))))errors.push(from+' · Unresolved destination '+href);
 }
 for(const line of changes)console.log('Difference · '+line);
 for(const line of new Set(errors))console.error('Error · '+line);
 check(!errors.length,'Resolve errors before synchronisation.');
 if(!sync)check(!changes.length,'Copies differ from their sources.');
 if(write){
  for(const {file,source} of drafts)check(read(file)===source,'A file changed during the check. Run the preview again.');
  for(const {file,next} of drafts){
   const dest=path.join(root,file),tmp=dest+'.sync-'+process.pid;
   fs.writeFileSync(tmp,next,{flag:'wx',mode:fs.statSync(dest).mode});
   fs.renameSync(tmp,dest);
  }
 }
 const result=!changes.length?'Consistent':write?'Synchronisation complete':'Preview only';
 console.log(result+' · '+base.size+' tokens · '+fragments.size+' fragments · '+pages.length+' pages · '+changes.length+' differences');
}
try{run()}catch(e){console.error(e.message);process.exitCode=1}
