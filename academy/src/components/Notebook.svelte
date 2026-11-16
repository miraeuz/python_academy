<script lang="ts">
import { allTopics } from '../lib/course';
import { app, save } from '../lib/store.svelte';
import { openTopic } from '../lib/nav.svelte';
let query=$state('');
const notes=$derived(allTopics.filter(t=>app.saved.notes[t.id]?.trim()&&`${t.title} ${app.saved.notes[t.id]}`.toLocaleLowerCase().includes(query.toLocaleLowerCase())));
function update(id:string,value:string){app.saved.notes[id]=value;save();}
</script>
<div class="insight-page"><header><p class="overline">MIRAE ACADEMY · SHAXSIY BILIM</p><h1>Qaydlarim</h1><p>Darslarda yozgan fikrlaringiz shu yerda. Qaydlar shu qurilmada saqlanadi va zaxira nusxaga kiradi.</p></header><label class="note-search">Qaydlardan qidirish<input type="search" bind:value={query} placeholder="Mavzu yoki eslatma…" /></label><div class="notebook-grid">{#each notes as t}<article class="insight-card"><div class="note-heading"><h2>{t.id} · {t.title}</h2><button class="btn-ghost sm" onclick={()=>openTopic(t.id)}>Dars →</button></div><textarea aria-label={`${t.title} qaydi`} value={app.saved.notes[t.id]} oninput={e=>update(t.id,e.currentTarget.value)} rows="7" maxlength="200000"></textarea></article>{:else}<section class="insight-card"><h2>{query?'Qayd topilmadi':'Birinchi fikringizni yozib qoʻying'}</h2><p>Dars sahifasidagi qayd maydoniga qoida, xato yoki yechim gʻoyasini yozing.</p><button class="btn-primary" onclick={()=>openTopic(allTopics[0].id)}>Darsni ochish →</button></section>{/each}</div></div>
