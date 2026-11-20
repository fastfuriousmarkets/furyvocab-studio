import subprocess
H=open('head.html').read()
CSS='''<style>body{background:%s}
.k{position:absolute;left:60px;top:56px;font:900 30px Nunito;color:#D93A96;letter-spacing:2px}
h1{position:absolute;left:60px;top:96px;font:800 84px Baloo;line-height:1}
.f{position:absolute;left:60px;top:200px;font:900 36px Nunito;background:#fff;border:3px solid #04213F;border-radius:20px;padding:8px 20px}
ul{position:absolute;left:60px;top:310px;list-style:none;width:960px}
li{font:700 46px Nunito;margin-bottom:44px;display:flex;align-items:center}li span{font-size:44px;width:70px}
li b{font-weight:900;color:#D93A96}
.u li{font-size:38px;margin-bottom:14px}.u .h{font:900 40px Nunito;color:#04213F;margin-top:22px}
</style>'''
S=[('#FFF7E6','✅ AFFIRMATIVE (+)','have / has + V3',[('🧹',"I<b>'ve cleaned</b> my room."),('🎨',"You<b>'ve painted</b> the wall."),('🔧',"He<b>'s fixed</b> the sink."),('🪴',"She<b>'s watered</b> the plants."),('🌧️',"It<b>'s stopped</b> raining."),('📦',"We<b>'ve moved</b> house."),('🛋️',"They<b>'ve bought</b> a new sofa.")],'yay'),
('#EEF6FF','❌ NEGATIVE (−)',"haven't / hasn't + V3",[('🛏️',"I <b>haven't made</b> my bed."),('👀',"You <b>haven't seen</b> my new rug."),('💸',"He <b>hasn't paid</b> the rent."),('🧳',"She <b>hasn't unpacked</b> yet."),('☀️',"It <b>hasn't rained</b> this week."),('👋',"We <b>haven't met</b> our neighbors."),('🔥',"They <b>haven't fixed</b> the heater.")],'oops'),
('#F0FFF4','❓ QUESTIONS (?)','Have / Has + subject + V3 ?',[('🏠',"<b>Have</b> you ever <b>lived</b> alone?"),('🔒',"<b>Have</b> you <b>locked</b> the door?"),('🗑️',"<b>Has</b> he <b>taken</b> out the trash?"),('🔑',"<b>Has</b> she <b>found</b> her keys?"),('📬',"<b>Has</b> it <b>arrived</b> yet?"),('🍳',"<b>Have</b> we <b>turned</b> off the oven?"),('🚚',"<b>Have</b> they <b>moved</b> in?")],'think'),
]
for i,(bg,k,f,L,pose) in enumerate(S,1):
    b=f'<div class="k">{k}</div><h1>PRESENT PERFECT</h1><div class="f">{f}</div><ul>'+''.join(f'<li><span>{e}</span><div>{t}</div></li>' for e,t in L)+'</ul>'
    b+=f'<ff-fury pose="{pose}" size="240" style="right:40px;bottom:100px"></ff-fury><div class="site" style="left:60px;bottom:40px">english.fastfuriousmarkets.com</div><div class="brand" style="right:40px;bottom:30px">🦊 FuryVocab</div>'
    open(f'gp{i}.html','w').write(H+CSS%bg+b+'</body></html>')
u='''<div class="k">💡 WHEN TO USE IT</div><h1>PRESENT PERFECT</h1><div class="f">have /hæv/ · has /hæz/ + V3</div><ul class="u">
<li class="h">1. Life experience, no exact time</li><li><span>👉</span><div>I<b>'ve lived</b> in three cities.</div></li>
<li class="h">2. Past action, result now</li><li><span>👉</span><div>I<b>'ve lost</b> my keys, so I can't get in.</div></li>
<li class="h">3. Time that is not finished</li><li><span>👉</span><div>I<b>'ve cleaned</b> twice this week.</div></li>
<li class="h">4. With just / already / yet / ever / never</li><li><span>👉</span><div>She<b>'s just left</b>. I<b>'ve never been</b> there.</div></li>
<li class="h">⚠️ Exact past time? Use past simple</li><li><span>👉</span><div>I cleaned it <b>yesterday</b>. (not "have cleaned")</div></li></ul>
<ff-fury pose="point" size="190" style="right:40px;bottom:110px"></ff-fury><div class="site" style="left:60px;bottom:40px">english.fastfuriousmarkets.com</div><div class="brand" style="right:40px;bottom:30px">🦊 FuryVocab</div>'''
open('gp4.html','w').write(H+CSS%'#FFF0F7'+u+'</body></html>')
