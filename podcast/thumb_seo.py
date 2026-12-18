import sys, subprocess
from PIL import Image
BG={"1":("#7FD4FF","#BDEBFF"),"2":("#FFD23F","#FFF0A8"),"3":("#FFB36B","#FFE3C2"),"4":("#8EE3A8","#CFF5DA"),"5":("#B9A8FF","#E3DCFF"),"6":("#FF9ED4","#FFD6EE"),"7":("#7FD4FF","#BDEBFF"),"8":("#8EE3A8","#CFF5DA"),"9":("#FFB36B","#FFE3C2"),"10":("#FFD23F","#FFF0A8"),"11":("#B9A8FF","#E3DCFF"),"12":("#8EE3A8","#CFF5DA"),"13":("#FF9ED4","#FFD6EE"),"14":("#7FD4FF","#BDEBFF"),"15":("#FFB36B","#FFE3C2"),"16":("#8EE3A8","#CFF5DA"),"17":("#7FD4FF","#BDEBFF"),"18":("#B9A8FF","#E3DCFF"),"19":("#FFD23F","#FFF0A8"),"20":("#FF9ED4","#FFD6EE"),"21":("#8EE3A8","#CFF5DA"),"22":("#FFB36B","#FFE3C2"),"23":("#7FD4FF","#BDEBFF"),"24":("#FFB36B","#FFE3C2"),"25":("#FFD23F","#FFF0A8"),"26":("#7FD4FF","#BDEBFF"),"27":("#8EE3A8","#CFF5DA"),"28":("#B9A8FF","#E3DCFF"),"29":("#FF9ED4","#FFD6EE"),"30":("#FFB36B","#FFE3C2"),"31":("#FFD23F","#FFF0A8"),"32":("#7FD4FF","#BDEBFF"),"33":("#8EE3A8","#CFF5DA"),"34":("#FF9ED4","#FFD6EE"),"35":("#B9A8FF","#E3DCFF"),"36":("#FF9ED4","#FFD6EE"),"37":("#7FD4FF","#BDEBFF"),"38":("#FF9ED4","#FFD6EE"),"39":("#FFD23F","#FFF0A8"),"40":("#8EE3A8","#CFF5DA"),"41":("#B9A8FF","#E3DCFF"),"42":("#7FD4FF","#BDEBFF"),"43":("#FFB36B","#FFE3C2"),"44":("#FF9ED4","#FFD6EE"),"45":("#7FD4FF","#BDEBFF"),"46":("#8EE3A8","#CFF5DA"),"47":("#B9A8FF","#E3DCFF"),"48":("#8EE3A8","#CFF5DA"),"49":("#7FD4FF","#BDEBFF"),"50":("#FFD23F","#FFF0A8"),"51":("#FF9ED4","#FFD6EE"),"52":("#FFB36B","#FFE3C2"),"53":("#B9A8FF","#E3DCFF"),"54":("#7FD4FF","#BDEBFF"),"55":("#8EE3A8","#CFF5DA"),"56":("#FFD23F","#FFF0A8"),"57":("#7FD4FF","#BDEBFF"),"58":("#FF9ED4","#FFD6EE"),"59":("#FFD23F","#FFF0A8"),"60":("#8EE3A8","#CFF5DA"),"61":("#7FD4FF","#BDEBFF"),"62":("#B9A8FF","#E3DCFF"),"63":("#FF9ED4","#FFD6EE"),"64":("#FFB36B","#FFE3C2"),"65":("#8EE3A8","#CFF5DA"),"66":("#7FD4FF","#BDEBFF"),"67":("#8EE3A8","#CFF5DA"),"68":("#FFD23F","#FFF0A8"),"69":("#FF9ED4","#FFD6EE"),"70":("#B9A8FF","#E3DCFF"),"71":("#7FD4FF","#BDEBFF"),"72":("#FFB36B","#FFE3C2"),"73":("#B9A8FF","#E3DCFF"),"74":("#8EE3A8","#CFF5DA"),"75":("#7FD4FF","#BDEBFF"),"76":("#FFD23F","#FFF0A8"),"77":("#FF9ED4","#FFD6EE"),"78":("#FFB36B","#FFE3C2"),"79":("#7FD4FF","#BDEBFF")}
EPS = {
 "1": ("TRAVEL", "ENGLISH", "✈️", "Airport to hotel 🧳", "Where is gate 12?", "point"),
 "2": ("15 MIN", "A DAY", "⏱️", "The habit that works 🔥", "Just 15 minutes!", "yay"),
 "3": ("ORDER", "COFFEE", "☕", "Like a local ☕", "Can I get a latte?", "speak"),
 "4": ("SMALL", "TALK", "👋", "Never run out of words 💬", "How's it going?", "wave"),
 "5": ("JOB", "INTERVIEW", "💼", "Answers that work ⭐", "Tell me about yourself", "speak"),
 "6": ("SHOPPING", "ENGLISH", "🛍️", "Refund, return, exchange 🧾", "Can I try this on?", "point"),
 "7": ("PHONE", "CALLS", "📱", "Stop panicking on calls 📞", "Hi, this is Fury!", "speak"),
 "8": ("SURVIVE", "THE CITY", "🏙️", "6 stops · speaking game 🎮", "Where's the subway?", "point"),
 "9": ("SHADOW", "WITH ME", "🎧", "3 stories · 3 levels 🗣️", "Repeat after me!", "listen"),
 "10": ("DAILY", "ROUTINE", "⏰", "Talk about your day 🗓️", "My alarm goes off at 7!", "oops"),
 "11": ("HOBBIES", "FOR FUN", "🎸", "What do you do for fun? 🎨", "Count me in!", "yay"),
 "12": ("MY", "HOMETOWN", "🏡", "Describe where you're from 🌏", "It's a must see!", "point"),
 "13": ("SAY", "THANK YOU", "🙏", "Beyond thanks 💗", "You shouldn't have!", "yay"),
 "14": ("MY", "FAMILY", "👪", "Talk about family 🏡", "I take after my mom!", "point"),
 "15": ("LEVEL", "TEST", "🎯", "A1 to C1 in one episode 📝", "What's your level?", "point"),
 "16": ("CAREER", "ENGLISH", "💼", "6 jobs · 6 conversations 🗣️", "What do you do?", "speak"),
 "17": ("DOCTOR", "VISIT", "🩺", "Describe symptoms 🤒", "It comes and goes!", "oops"),
 "18": ("YOUR", "OPINION", "💭", "Agree, disagree, politely 🤝", "What's your take?", "think"),
 "19": ("MOVIE", "TALK", "🎬", "Review and recommend 🍿", "No spoilers!", "yay"),
 "20": ("DESCRIBE", "PEOPLE", "👓", "Looks and personality 👓", "What's she like?", "point"),
 "21": ("MY GOALS", "NEXT YEAR", "🎯", "Plans, resolutions, progress 📈", "I'm going to do it!", "yay"),
 "22": ("30 DAY", "CHALLENGE", "🔥", "5 minutes a day 🎙️", "Done is better than perfect!", "yay"),
 "23": ("WINTER", "SHADOWING", "❄️", "3 stories · 3 levels 🗣️", "Repeat after me!", "listen"),
 "24": ("FOOD I", "LOVE", "😋", "Love it, hate it, taste it 🍜", "I'm crazy about sushi!", "yay"),
 "25": ("KITCHEN", "ENGLISH", "🍳", "Chop, simmer, stir 🔪", "Turn down the heat!", "warn"),
 "26": ("FOOD FROM", "HOME", "🍲", "Describe your dish 🌏", "You have to try it!", "point"),
 "27": ("EATING", "HABITS", "🥡", "Breakfast to midnight snack 🌙", "I'm starving!", "oops"),
 "28": ("BOOK A", "TABLE", "📞", "Restaurant English 🍽️", "Table for two, please!", "speak"),
 "29": ("GUESS", "THE FOOD", "❓", "20 question quiz game 🎮", "Is it a pineapple?", "think"),
 "30": ("BEST MEAL", "OF MY LIFE", "📖", "Tell a story in English 🍜", "To this day…", "listen"),
 "31": ("MY", "HOME", "🏠", "Rooms, furniture, favorites 🛋️", "It's small but cozy!", "wave"),
 "32": ("MEETING", "ENGLISH", "📅", "Update, interrupt, disagree 💬", "Sorry to interrupt!", "point"),
 "33": ("WEATHER", "TALK", "☔", "Seasons and small talk 🌦️", "It's pouring!", "oops"),
 "34": ("SAY", "SORRY", "💐", "Apologize the right way 🙇", "It was my fault.", "speak"),
 "35": ("STUDY", "ENGLISH", "📚", "School, exams, habits 🎓", "I'm stuck!", "think"),
 "36": ("SHOP", "ROLEPLAY", "🎁", "Speak as the customer 🛍️", "I'm just looking!", "yay"),
 "37": ("SHADOW", "WITH ME 3", "🎧", "3 everyday stories 🗣️", "Repeat after me!", "listen"),
 "38": ("HOLIDAY", "ENGLISH", "🎉", "Plans, food, good wishes 💌", "Same to you!", "yay"),
 "39": ("FIRST DAY", "AT WORK", "💼", "Meet the team, ask for help 🤝", "Welcome aboard!", "wave"),
 "40": ("TALK ABOUT", "PETS", "🐾", "Care, habits, the vet 🐶", "She's so playful!", "speak"),
 "41": ("MUSIC", "TALK", "🎵", "Taste, habits, concerts 🎤", "It's so catchy!", "listen"),
 "42": ("SLEEP", "ENGLISH", "😴", "Bedtime, mornings, rest 🌙", "I overslept!", "oops"),
 "43": ("CITY", "SURVIVAL 2", "🗺️", "6 new stops · speaking game 🎮", "Any tickets left?", "point"),
 "44": ("YOUR YEAR", "IN ENGLISH", "📖", "Tell your story, then shadow 🎧", "What a year!", "think"),
 "45": ("BUS AND", "TRAIN", "🚌", "Tickets, platforms, delays 🚉", "Which platform?", "point"),
 "46": ("MONEY", "HABITS", "🐷", "Save, spend, split the bill 💸", "It's my treat!", "yay"),
 "47": ("CUSTOMER", "SERVICE", "🎧", "Work English for real calls 📞", "How can I help?", "speak"),
 "48": ("NATURE", "ENGLISH", "🌲", "Forests, lakes, hiking 🥾", "Is it steep?", "think"),
 "49": ("PHONE", "AND APPS", "📱", "Talk about your phone 🔋", "My battery is dead!", "oops"),
 "50": ("30 DAY", "CHECK IN", "🏁", "6 speaking missions 🎤", "Your turn!", "yay"),
 "51": ("SHADOW", "WITH ME 4", "🎧", "3 short stories to repeat 🗣️", "Say it with me!", "speak"),
 "52": ("OFFICE", "SMALL TALK", "☕", "Chat with colleagues 💬", "Any plans tonight?", "speak"),
 "53": ("ONLINE", "SHOPPING", "🛒", "Order, track, return 📦", "Is shipping free?", "point"),
 "54": ("MY", "WEEKEND", "🛋️", "Plans, stories, Monday chat 🌤️", "We had a blast!", "yay"),
 "55": ("HEALTHY", "HABITS", "🥗", "Move, eat, relax 💪", "Small steps count!", "yay"),
 "56": ("TOUGH", "INTERVIEW Q", "🎯", "Stories, weaknesses, salary 💼", "Tell me about a time…", "think"),
 "57": ("CITY", "SURVIVAL 3", "🗺️", "6 new stops · speaking game 🎮", "Any openings today?", "point"),
 "58": ("SHADOW", "WITH ME 5", "🎧", "3 short stories to repeat 🗣️", "Say it with me!", "listen"),
 "59": ("SHORT", "PRESENTATION", "🎤", "Open, explain, close 📊", "Any questions?", "speak"),
 "60": ("MY", "CHILDHOOD", "🧸", "Home, school, games 🛝", "I used to play!", "think"),
 "61": ("DREAM", "HOLIDAYS", "✈️", "Plan, book, pack 🧳", "I'm going to go!", "yay"),
 "62": ("SOCIAL", "MEDIA", "📱", "Post, follow, stay safe 🔒", "Did you see it?", "point"),
 "63": ("ASK FOR", "HELP", "🙋", "Explain problems at work 🛠️", "Could you help me?", "speak"),
 "64": ("FURY'S", "CAFE", "☕", "Order, pay, chat, complain 🎮", "Can I have a latte?", "yay"),
 "65": ("CAREER", "ENGLISH 2", "💼", "6 new jobs · speaking game 🎤", "What do you do?", "speak"),
 "66": ("PHONE CALLS", "AT WORK", "📞", "Answer, hold, end the call ☎️", "Leo speaking!", "speak"),
 "67": ("MY", "NEIGHBORHOOD", "🏘️", "Places, people, changes 🌳", "It's just around the corner!", "point"),
 "68": ("HOUSE", "CHORES", "🧹", "Who does the dishes? 🍽️", "Give me a hand!", "yay"),
 "69": ("CLOTHES", "TALK", "👗", "Describe, try on, your style 🛍️", "Can I try it on?", "think"),
 "70": ("STUDY", "HABITS", "📚", "Goals, routine, tools 🎯", "15 minutes a day!", "point"),
 "71": ("CITY", "SURVIVAL 4", "🗺️", "6 new stops · speaking game 🎮", "I'm locked out!", "oops"),
 "72": ("SHADOW", "WITH ME 6", "🎧", "3 short stories to repeat 🗣️", "Say it with me!", "listen"),
 "73": ("WORK", "EMAILS", "📧", "Start, ask, follow up, close ✉️", "Just following up!", "point"),
 "74": ("GROCERY", "SHOPPING", "🛒", "List, aisles, amounts, checkout 🥕", "Where can I find the pasta?", "think"),
 "75": ("TECH", "PROBLEMS", "💻", "Describe, fix, call support 🛠️", "My screen froze!", "oops"),
 "76": ("SPORTS", "TALK", "⚽", "Play, go or do? 🏋️", "I go swimming!", "yay"),
 "77": ("MY BEST", "FRIEND", "👫", "How we met, what we do 💛", "We get along!", "speak"),
 "78": ("GUESS", "THE JOB", "💼", "20 jobs · quiz game 🎮", "Who are they?", "think"),
 "79": ("FURY'S", "HOTEL", "🏨", "Check in, ask, complain 🛎️", "I have a reservation!", "yay"),
}
import sys
ONLY = sys.argv[1:] or list(EPS)
EPS = {k: v for k, v in EPS.items() if k in ONLY}
for n,(a,b,prop,sub,bub,pose) in EPS.items():
    h=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Baloo;src:url(file:///home/claude/fv/fonts/baloo-2-latin-800-normal.woff2)}}
@font-face{{font-family:Nunito;src:url(file:///home/claude/fv/fonts/nunito-latin-900-normal.woff2);font-weight:900}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1280px;height:720px;overflow:hidden}}
body{{background:radial-gradient(circle at 78% 60%,#fff 0,rgba(255,255,255,.85) 18%,rgba(255,255,255,0) 42%),repeating-conic-gradient(from 0deg at 78% 60%,{BG[n][0]} 0deg 10deg,{BG[n][1]} 10deg 20deg);font-family:Nunito,'Noto Color Emoji';position:relative}}
.badge{{position:absolute;left:44px;top:36px;background:#FF5CB8;color:#fff;border:4px solid #fff;font-family:Baloo;font-size:40px;padding:4px 26px 0;border-radius:16px;transform:rotate(-2deg)}}
.t1{{position:absolute;left:40px;top:120px;font-family:Baloo;font-size:{min(178, int(700/(0.6*max(len(a),len(b)))))}px;line-height:.86;color:#04213F;paint-order:stroke fill;-webkit-text-stroke:22px #fff;filter:drop-shadow(0 8px 0 #04213F55)}}
.t1 span{{color:#FF5CB8;display:block}}
.sub{{position:absolute;left:48px;top:500px;color:#fff;font-weight:900;font-size:48px;background:#04213F;border:4px solid #fff;padding:8px 26px;border-radius:50px}}
ff-fury{{position:absolute;right:20px;bottom:-20px}}
.prop{{position:absolute;right:540px;top:400px;font-size:140px;filter:drop-shadow(0 10px 10px #0008);transform:rotate(-8deg)}}
.bub{{position:absolute;right:40px;top:40px;background:#fff;color:#04213F;font-weight:900;font-size:44px;padding:16px 28px;border-radius:30px;border:5px solid #04213F;max-width:520px}}
.bub:after{{content:"";position:absolute;left:120px;bottom:-30px;border:16px solid transparent;border-top:20px solid #fff}}
</style><script src="file:///home/claude/fv/fury.js"></script></head><body>
<div class="badge">🎧 ENGLISH PODCAST</div>
<div class="t1">{a}<span>{b}</span></div>
<div class="sub">{sub}</div>
<div class="bub">{bub}</div>
<ff-fury pose="{pose}" size="560"></ff-fury>
</body></html>'''
    open(f"thumbv2_{n}.html","w").write(h)
    subprocess.run(["python3","/tmp/shot.py","1280","720",f"/home/claude/fv/pod/thumbv2_{n}.html",f"/tmp/tv{n}.png"],check=True)
    Image.open(f"/tmp/tv{n}.png").convert("RGB").save(f"FuryVocab_Podcast_Ep{n}_thumbSEO.jpg",quality=92)
ims=[Image.open(f"FuryVocab_Podcast_Ep{n}_thumbSEO.jpg").resize((640,360)) for n in EPS]
c=Image.new("RGB",(640,360*len(ims)));[c.paste(im,(0,i*360)) for i,im in enumerate(ims)];c.save("/tmp/tv_all.jpg")
