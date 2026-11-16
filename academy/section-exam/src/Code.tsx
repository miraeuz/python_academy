import React,{useEffect,useState} from 'react'
import {createHighlighterCore} from 'shiki/core'
import {createJavaScriptRegexEngine} from 'shiki/engine/javascript'
import python from '@shikijs/langs/python'
import light from '@shikijs/themes/light-plus'
import dark from '@shikijs/themes/dark-plus'
const ready=createHighlighterCore({langs:[python],themes:[light,dark],engine:createJavaScriptRegexEngine()})
export function Code({source,night,locked}:{source:string,night:boolean,locked:boolean}){const [html,set]=useState('');useEffect(()=>{let active=true;set('');ready.then(h=>{if(active)set(h.codeToHtml(source,{lang:'python',theme:night?'dark-plus':'light-plus'}))}).catch(()=>{});return()=>{active=false}},[source,night]);return <div aria-label="Python kodi" onCopy={e=>locked&&e.preventDefault()}>{html?<div dangerouslySetInnerHTML={{__html:html}}/>:<pre>{source}</pre>}</div>}
