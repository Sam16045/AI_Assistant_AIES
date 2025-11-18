const chat = document.getElementById('chat');
audio.play();
});


imgBtn.addEventListener('click', ()=> imageDialog.showModal());
imgGo?.addEventListener('click', async (e)=>{
e.preventDefault();
const prompt = imgPrompt.value.trim();
const negative = imgNegative.value.trim();
if(!prompt) return;
imageDialog.close();
addMsg('assistant', '🎨 Generating image…');
try{
const r = await fetch('/api/image',{
method:'POST', headers:{'Content-Type':'application/json'},
body: JSON.stringify({prompt, negative})
});
if(!r.ok){
const err = await r.json().catch(()=>({error:'Image error'}));
const last = chat.querySelector('.msg.assistant:last-child .bubble');
last.textContent = err.error || 'Image error';
return;
}
const blob = await r.blob();
const url = URL.createObjectURL(blob);
const html = `<figure><img src="${url}" style="max-width:420px;border-radius:12px;border:1px solid #ffffff22"/><figcaption class="soft">${prompt}</figcaption></figure>`;
const last = chat.querySelector('.msg.assistant:last-child .bubble');
last.innerHTML = html;
}catch(e){
const last = chat.querySelector('.msg.assistant:last-child .bubble');
last.textContent = 'Image generation failed';
}
});


newsBtn.addEventListener('click', ()=> newsDialog.showModal());
newsGo?.addEventListener('click', async (e)=>{
e.preventDefault();
const query = newsQuery.value.trim();
if(!query) return;
newsDialog.close();
addMsg('assistant', `Fetching news on “${query}”…`);
try{
const r = await fetch('/api/news',{
method:'POST', headers:{'Content-Type':'application/json'},
body: JSON.stringify({query, results:5, past:'w'})
});
const data = await r.json();
const items = (data.items||[]).map(x=>`<li>${x}</li>`).join('');
const html = items? `<ul>${items}</ul>` : (data.error || 'No news found');
const last = chat.querySelector('.msg.assistant:last-child .bubble');
last.innerHTML = html;
}catch(e){
const last = chat.querySelector('.msg.assistant:last-child .bubble');
last.textContent = 'News fetch failed';
}
});